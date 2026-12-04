from decimal import Decimal
from typing import cast

from compliance.dataclass import AdjustmentStrategy, InvoiceAdjustment
from compliance.models import (
    ComplianceObligation,
    ComplianceReport,
    ComplianceReportVersion,
)
from compliance.models.compliance_report_version_manual_handling import (
    ComplianceReportVersionManualHandling,
)
from compliance.models.elicensing_adjustment import ElicensingAdjustment
from compliance.models.elicensing_invoice import ElicensingInvoice
from compliance.models.elicensing_line_item import ElicensingLineItem
from compliance.service.compliance_adjustment_service import ComplianceAdjustmentService
from compliance.service.compliance_charge_rate_service import (
    ComplianceChargeRateService,
)
from compliance.service.earned_credits_service import ComplianceEarnedCreditsService
from compliance.service.elicensing.elicensing_data_refresh_service import (
    ElicensingDataRefreshService,
)
from compliance.service.penalty_calculation_service import PenaltyCalculationService
from compliance.service.supplementary_version_service.constants import (
    EMISS,
    MONEY,
    ZERO_DECIMAL,
)
from compliance.service.supplementary_version_service.helpers import (
    get_previous_compliance_version_by_report_and_summary,
)
from django.db import transaction
from django.db.models import Case, IntegerField, Prefetch, QuerySet, Sum, Value, When
from django.db.models.functions import Coalesce
from reporting.models import ReportComplianceSummary


# Concrete strategy for decreased obligations
class DecreasedObligationHandler:
    @staticmethod
    def can_handle(
        new_summary: ReportComplianceSummary, previous_summary: ReportComplianceSummary
    ) -> bool:
        # Return True if excess emissions decreased from previous version
        return (
            previous_summary.excess_emissions > ZERO_DECIMAL
            and new_summary.excess_emissions < previous_summary.excess_emissions
        )

    @staticmethod
    def handle(
        compliance_report: ComplianceReport,
        new_summary: ReportComplianceSummary,
        previous_summary: ReportComplianceSummary,
        version_count: int,
    ) -> ComplianceReportVersion | None:
        """
        Main entry point for a DECREASED obligation scenario.

        High-level flow:
        1. Compute the delta in tCO2e from previous CRV.
        2. Look up the applicable charge rate (dollars per tCO2e).
        3. Create a new *supplementary* ComplianceReportVersion linked to the prior version.
        4. Find the newest unpaid 'anchor' CRV (closest prior CRV that has an unpaid, non-void invoice).
        5. Collect unpaid invoices, non void newest→oldest from that anchor.
        6. Build an `AdjustmentStrategy` that describes how dollars and tonnes will be allocated.
        7. Defer all actual DB side effects to `transaction.on_commit` to ensure consistency.

        Returns:
            The newly created supplementary ComplianceReportVersion
        """
        # Compute delta in tCO2e
        excess_emission_delta = (
            new_summary.excess_emissions - previous_summary.excess_emissions
        )

        # Charge rate for the applicable reporting year (used for $ conversions)
        charge_rate = ComplianceChargeRateService.get_rate_for_year(
            new_summary.report_version.report.reporting_year
        )

        # Previous CRV in this chain used to link our new supplementary version
        previous_compliance_version = (
            get_previous_compliance_version_by_report_and_summary(
                compliance_report, previous_summary
            )
        )

        # Create the NEW supplementary CRV, carry the delta and linkage
        compliance_report_version = ComplianceReportVersion.objects.create(
            compliance_report=compliance_report,
            report_compliance_summary=new_summary,
            status=ComplianceReportVersion.ComplianceStatus.NO_OBLIGATION_OR_EARNED_CREDITS,
            excess_emissions_delta_from_previous=excess_emission_delta,
            is_supplementary=True,
            previous_version=previous_compliance_version,
        )

        # 1) Find the correct baseline ("anchor")
        #    This walks the CRV→previous_version chain and returns the nearest prior CRV that still has a non-void, unpaid invoice.
        #    sets the comparison baseline (the "anchor_prev_excess") so we don't over/under-refund by comparing against the wrong version.
        #    gates the flow: no anchor ⇒ no unpaid invoices to apply a refund to
        anchor = DecreasedObligationHandler._find_newest_unpaid_anchor_along_chain(
            previous_compliance_version
        )

        # 2) Collect newest-first unpaid invoices from the anchor backwards.
        #    NOTE: Each invoice is refreshed before inclusion to ensure up-to-date outstanding balances.
        invoices = (
            DecreasedObligationHandler._collect_unpaid_obligations_for_crv_chain_newest_first(
                anchor
            )
            if anchor
            else []
        )

        # 3) Build a normalized strategy dict
        # The strategy object returned by the determination functions is the single contract used _process_adjustment_after_commit
        # invoices: list of InvoiceAdjustment entries, each with `version_id`, `applied`, `net_outstanding_after`, `mark_fully_met`, `should_void_invoice`.
        # manual_handling_context: the manual-handling context to record, or None.
        # earned_credits_tonnes: earned credits to create on the NEW CRV
        # should_create_earned_credits: whether to create an earned-credits record

        if invoices:
            # anchor_prev_excess comes from the newest unpaid CRV (first in the list)
            anchor_prev_excess = invoices[0]["prev_excess_emissions"]
        else:
            # no invoices: compare against the previous_summary's excess as the baseline
            anchor_prev_excess = previous_summary.excess_emissions

        fallback_prev_id = getattr(previous_compliance_version, "id", None)
        anchor_id_for_strategy = getattr(anchor, "id", None) or fallback_prev_id

        strategy: AdjustmentStrategy = (
            DecreasedObligationHandler._build_adjustment_strategy(
                new_excess_emissions=new_summary.excess_emissions,
                anchor_prev_excess=anchor_prev_excess,
                charge_rate=charge_rate,
                invoices=invoices,  # 0/1/many
                credited_emissions=new_summary.credited_emissions,
                anchor_crv_id=anchor_id_for_strategy,
            )
        )

        # 4) Defer all side effects until after the DB transaction commits, guaranteeing consistency.
        # All changes that touch invoices, create adjustments, update CRV fields are performed inside `_process_adjustment_after_commit`
        transaction.on_commit(
            lambda: DecreasedObligationHandler._process_adjustment_after_commit(
                compliance_report_version_id=compliance_report_version.id,
                strategy=strategy,
            )
        )

        return compliance_report_version

    # ---------------------------------
    # Posting/side-effects
    # ---------------------------------

    @staticmethod
    def _process_adjustment_after_commit(
        compliance_report_version_id: int,
        strategy: AdjustmentStrategy,
    ) -> None:
        """
        Execute the "strategy" produced in handle():

        For each invoice in strategy.invoices:
          - Post a signed negative adjustment (reduces outstanding), dated to the fee's date so the
            reduction applies from the start of the fee's accrual window (works for regular and
            supplementary obligations, and eLicensing accepts it since it is never dated before the fee).
          - If net outstanding hits zero, mark that previous CRV as FULLY_MET and reset an ACCRUING
            penalty status when nothing was paid after the deadline.
          - If fully met AND no prior CASH payments, void the invoice.

        Then act on the single outcome of the strategy already decided for the new supplementary CRV:
        record manual handling (with the strategy's context) or create earned credits.
        """
        for invoice in strategy.invoices:
            applied = invoice.applied
            if applied != ZERO_DECIMAL:
                reason = (
                    ElicensingAdjustment.Reason.SUPPLEMENTARY_REPORT_ADJUSTMENT_TO_VOID_INVOICE
                    if invoice.should_void_invoice
                    else ElicensingAdjustment.Reason.SUPPLEMENTARY_REPORT_ADJUSTMENT
                )
                ComplianceAdjustmentService.create_adjustment_for_target_version(
                    target_compliance_report_version_id=invoice.version_id,
                    adjustment_total=applied,
                    supplementary_compliance_report_version_id=compliance_report_version_id,
                    reason=reason,
                    date_adjustment_to_fee_date=True,
                )

            if invoice.mark_fully_met:
                DecreasedObligationHandler._mark_previous_version_fully_met(
                    invoice.version_id
                )
                DecreasedObligationHandler._reset_accruing_penalty_status(
                    invoice.version_id
                )
            if invoice.should_void_invoice:
                DecreasedObligationHandler._void_unpaid_invoices(invoice.version_id)

        # Act on the single outcome decided by the strategy builder.
        if strategy.manual_handling_context:
            DecreasedObligationHandler._record_manual_handling(
                compliance_report_version_id, context=strategy.manual_handling_context
            )
        elif (
            strategy.should_create_earned_credits
            and strategy.earned_credits_tonnes > ZERO_DECIMAL
        ):
            DecreasedObligationHandler._create_earned_credits(
                compliance_report_version_id,
                strategy.earned_credits_tonnes,
            )

    @staticmethod
    def _adjust_refund_to_invoices(
        invoices: list[dict], refund_pool: Decimal
    ) -> tuple[list[InvoiceAdjustment], Decimal]:
        """
        Adjusts the refund pool to the invoices.

        Returns:
            A tuple of:
            - A list of invoice adjustments
            - The remaining refund pool
        """
        per_invoice: list[InvoiceAdjustment] = []

        for inv in invoices:
            outstanding = (inv["outstanding"] or ZERO_DECIMAL).quantize(MONEY)
            prev_payments = (inv["paid"] or ZERO_DECIMAL).quantize(MONEY)

            # If nothing left to allocate, carry current state forward
            if refund_pool <= ZERO_DECIMAL:
                per_invoice.append(
                    InvoiceAdjustment(
                        version_id=inv["version_id"],
                        applied=ZERO_DECIMAL,
                        net_outstanding_after=outstanding,
                        mark_fully_met=(outstanding == ZERO_DECIMAL),
                        should_void_invoice=False,
                    )
                )
                continue

            # Apply as much as possible to this invoice's outstanding
            apply_abs = min(refund_pool, outstanding).quantize(MONEY)
            net_outstanding_after = (outstanding - apply_abs).quantize(MONEY)
            mark_fully_met = net_outstanding_after == ZERO_DECIMAL

            # Void only if fully met and no prior cash payments
            should_void = mark_fully_met and prev_payments == ZERO_DECIMAL

            per_invoice.append(
                InvoiceAdjustment(
                    version_id=inv["version_id"],
                    applied=-apply_abs,  # negative reduces outstanding
                    net_outstanding_after=net_outstanding_after,
                    mark_fully_met=mark_fully_met,
                    should_void_invoice=should_void,
                )
            )

            # Reduce the shared pool for next (older) invoice
            refund_pool = (refund_pool - apply_abs).quantize(MONEY)
        return per_invoice, refund_pool

    # -------------------------------
    # Version strategy
    # -------------------------------
    @staticmethod
    def _build_adjustment_strategy(
        new_excess_emissions: Decimal,
        anchor_prev_excess: Decimal,
        charge_rate: Decimal,
        invoices: list[dict],
        credited_emissions: Decimal | None = None,
        anchor_crv_id: int | None = None,
    ) -> AdjustmentStrategy:
        """
        Determine how to allocate a decreased-obligation refund across zero, one, or multiple invoices.

         Behavior:
        - Works for any number of unpaid invoices (0/1/many), newest → oldest.
        - Calculates total refund since the anchor CRV:
            refund_pool = max(-(new_excess_emissions - anchor_prev_excess) * charge_rate, 0)
        - Deducts any supplementary adjustments already applied since the anchor.
        - For each invoice:
            * Apply refund up to its outstanding balance.
            * Mark FULLY_MET if outstanding becomes zero.
            * VOID invoice only if FULLY_MET and no prior cash payments.

        Returns:
            AdjustmentStrategy: containing invoice adjustments
            Flag for the manual-handling rule:
                • If the obligation ends up fully paid (no outstanding invoices), AND
                • The refund pool represents real cash (not just prior adjustments), then flag manual handling
            Flag for create earned credits if no payments on invoice and credited emissions exist
        """

        rate = (charge_rate or ZERO_DECIMAL).quantize(Decimal("0.00"))
        excess_new = (new_excess_emissions or ZERO_DECIMAL).quantize(EMISS)
        anchor_prev = (anchor_prev_excess or ZERO_DECIMAL).quantize(EMISS)
        # Over-correction in tonnes (excess emissions went below zero)
        over_corrected_tonnes = (credited_emissions or ZERO_DECIMAL).quantize(EMISS)

        # Negative delta means "refund owed"; convert to positive dollars for allocation
        delta_emiss = (excess_new - anchor_prev).quantize(EMISS)
        money_delta = (delta_emiss * rate).quantize(MONEY)
        total_refund_vs_anchor = max(-money_delta, ZERO_DECIMAL).quantize(MONEY)

        refund_pool = DecreasedObligationHandler._get_initial_refund_pool(
            total_refund_vs_anchor, invoices, anchor_crv_id
        )

        invoice_adjustments, refund_pool = (
            DecreasedObligationHandler._adjust_refund_to_invoices(invoices, refund_pool)
        )

        # --- Manual handling decision -------------------------------------------
        # Fully paid if no invoices OR all tracked invoices end at $0.
        fully_paid_obligation = (len(invoice_adjustments) == 0) or all(
            invoice_adjustment.net_outstanding_after == ZERO_DECIMAL
            for invoice_adjustment in invoice_adjustments
        )

        has_cash = DecreasedObligationHandler._determine_if_has_cash(
            fully_paid_obligation,
            refund_pool,
            over_corrected_tonnes,
            invoices,
            anchor_crv_id,
        )

        # --- Earned credits decision -------------------------------------------
        # If the decrease over-corrects past zero AND there were no cash payments,
        # create earned credits for the over-corrected tonnes.

        should_create_earned_credits = False
        earned_credits_tonnes = ZERO_DECIMAL

        if (
            fully_paid_obligation
            and (not has_cash)
            and over_corrected_tonnes > ZERO_DECIMAL
        ):
            should_create_earned_credits = True
            earned_credits_tonnes = over_corrected_tonnes

        # --- Manual handling decision -------------------------------------------
        # Three situations require manual handling, differing only by the context:
        #   - a refundable cash pool,
        #   - a decrease that voided an invoice with compliance units applied to it, or
        #   - a decrease that pushed applied credits over the cap
        # An over-correction into earned credits takes precedence over the compliance units cases.
        manual_handling_context: str | None = None
        if has_cash:
            manual_handling_context = ComplianceReportVersionManualHandling.Context.OBLIGATION_REFUND_POOL_CASH
        elif (
            not should_create_earned_credits
            and DecreasedObligationHandler._has_compliance_units_on_voided_invoice(
                invoice_adjustments
            )
        ):
            manual_handling_context = ComplianceReportVersionManualHandling.Context.COMPLIANCE_UNITS_APPLIED_TO_VOIDED_INVOICE
        elif (
            not should_create_earned_credits
            and DecreasedObligationHandler._has_credit_usage_over_cap(
                invoice_adjustments
            )
        ):
            manual_handling_context = ComplianceReportVersionManualHandling.Context.CREDITS_OVER_ALLOWED_PERCENTAGE

        return AdjustmentStrategy(
            invoices=invoice_adjustments,
            manual_handling_context=manual_handling_context,
            should_create_earned_credits=should_create_earned_credits,
            earned_credits_tonnes=earned_credits_tonnes,
        )

    # ------------------------------------------------------------
    #  Collecting helpers
    # ------------------------------------------------------------

    @staticmethod
    def _determine_if_has_cash(
        fully_paid_obligation: bool,
        refund_pool: Decimal,
        over_corrected_tonnes: Decimal,
        invoices: list[dict],
        anchor_crv_id: int | None,
    ) -> bool:
        if not (
            fully_paid_obligation
            and (refund_pool > ZERO_DECIMAL or over_corrected_tonnes > ZERO_DECIMAL)
        ):
            return False

        # Prefer using precomputed per-invoice 'paid' when available.
        has_cash = any(
            (inv.get("paid") or ZERO_DECIMAL) > ZERO_DECIMAL for inv in invoices
        )
        # TODO; There's the case where a supplementary report is decreasing before voiding

        # Fallback when there are NO invoices but we have an anchor_crv_id
        if not has_cash and not invoices and anchor_crv_id:
            prior_invoices = ElicensingInvoice.objects.filter(
                compliance_obligation__compliance_report_version_id=anchor_crv_id
            ).prefetch_related(
                Prefetch(
                    "elicensing_line_items",
                    queryset=ElicensingLineItem.objects.filter(
                        line_item_type=ElicensingLineItem.LineItemType.FEE
                    ).prefetch_related("elicensing_payments"),
                )
            )

            # Edge case check if supp CRV is created and anchor_crv_id is still attached to original obligation
            if not prior_invoices:
                prior_invoices = (
                    DecreasedObligationHandler._find_newest_non_void_prior_invoices(
                        anchor_crv_id, prior_invoices
                    )
                )

            cash_total = ZERO_DECIMAL
            for _inv in prior_invoices:
                cash_total += DecreasedObligationHandler._sum_invoice_cash_payments(
                    _inv
                )
            has_cash = cash_total > ZERO_DECIMAL

        return has_cash

    @staticmethod
    def _find_newest_unpaid_anchor_along_chain(
        start: ComplianceReportVersion | None,
    ) -> ComplianceReportVersion | None:
        """
        Find the nearest previous ComplianceReportVersion that has a non-void invoice
        with outstanding balance > 0.

        Returns:
            The "anchor" CRV (nearest unpaid) or None if no such CRV exists.
        """
        if not start:
            return None

        # Build the backward chain of CRV ids (start -> oldest), preserving order
        chain_ids: list[int] = []
        seen: set[int] = set()
        cur: ComplianceReportVersion | None = start
        while cur is not None and cur.id not in seen:
            seen.add(cur.id)
            chain_ids.append(cur.id)
            cur = cast(
                ComplianceReportVersion | None,
                getattr(cur, "previous_version", None),
            )

        if not chain_ids:
            return None

        # Rank by the position in the chain (0 = newest/start)
        rank_case = Case(
            *[
                When(compliance_report_version_id=crv_id, then=Value(idx))
                for idx, crv_id in enumerate(chain_ids)
            ],
            default=Value(len(chain_ids)),  # anything not in chain goes to the end
            output_field=IntegerField(),
        )

        # Filtering: only obligations in the chain with a non-void invoice and outstanding > 0
        candidates: QuerySet[ComplianceObligation] = (
            ComplianceObligation.objects.select_related("elicensing_invoice")
            .filter(
                compliance_report_version_id__in=chain_ids,
                elicensing_invoice__isnull=False,
                elicensing_invoice__is_void=False,
                elicensing_invoice__outstanding_balance__gt=ZERO_DECIMAL,
            )
            .annotate(_rank=rank_case)
            .order_by("_rank")  # preserve chain order, newest first
        )
        first = candidates.first()
        if not first:
            return None

        # Refresh the *top* candidate(s) only, in order
        for obligation in candidates:
            crv_id = obligation.compliance_report_version_id
            wrap = ElicensingDataRefreshService.refresh_data_wrapper_by_compliance_report_version_id(
                crv_id, True
            )
            inv = getattr(wrap, "invoice", None)
            if inv and not getattr(inv, "is_void", False):
                outstanding = (
                    getattr(inv, "outstanding_balance", ZERO_DECIMAL) or ZERO_DECIMAL
                )
                if outstanding > ZERO_DECIMAL:
                    # Return the CRV itself (mirrors your original behavior)
                    return ComplianceReportVersion.objects.get(id=crv_id)

        return None

    @staticmethod
    def _get_initial_refund_pool(
        total_refund_vs_anchor: Decimal,
        invoices: list[dict],
        anchor_crv_id: int | None,
    ) -> Decimal:
        """
        Determine the initial refund pool for the given invoices.

        Returns:
            The initial refund pool
        """
        # Subtract supplementary credits already applied across these invoices since the anchor
        invoice_ids = [i["invoice_id"] for i in invoices if "invoice_id" in i]
        anchor_for_adjustment_window = (
            invoices[0]["version_id"] if invoices else anchor_crv_id
        )

        already_applied = (
            DecreasedObligationHandler._sum_already_applied_supplementary_adjustments_since_anchor(
                anchor_for_adjustment_window,
                invoice_ids,  # use the local window id
            )
            if (anchor_for_adjustment_window and invoice_ids)
            else ZERO_DECIMAL
        )
        return max(total_refund_vs_anchor - already_applied, ZERO_DECIMAL).quantize(
            MONEY
        )

    @staticmethod
    def _fetch_prior_invoices(crv_id: int) -> QuerySet[ElicensingInvoice]:
        """
        Fetch all invoices linked to obligations on the given CRV id.
        """
        return ElicensingInvoice.objects.filter(
            compliance_obligation__compliance_report_version_id=crv_id
        ).prefetch_related(
            Prefetch(
                "elicensing_line_items",
                queryset=ElicensingLineItem.objects.filter(
                    line_item_type=ElicensingLineItem.LineItemType.FEE
                ).prefetch_related("elicensing_payments"),
            )
        )

    @staticmethod
    def _all_invoices_void(invoices: QuerySet[ElicensingInvoice]) -> bool:
        return all(inv.is_void for inv in invoices)

    @staticmethod
    def _find_newest_non_void_prior_invoices(
        anchor_crv_id: int,
        prior_invoices: QuerySet[ElicensingInvoice],
    ) -> QuerySet[ElicensingInvoice]:
        """
        Find most recent non-void invoices linked to obligations on the given CRV id,
        if it is void it will go to the previous in the CRV chain.
        """

        pointer_crv_id: int | None = anchor_crv_id

        while not prior_invoices and pointer_crv_id:
            pointer_crv_id = ComplianceReportVersion.objects.get(
                id=pointer_crv_id
            ).previous_version_id
            if pointer_crv_id:
                prior_invoices = DecreasedObligationHandler._fetch_prior_invoices(
                    pointer_crv_id
                )
                # can't find any more prior invoices, break out of loop
                if not prior_invoices:
                    break

                # check if invoices we're looking at are all void, if so go back another link
                if DecreasedObligationHandler._all_invoices_void(prior_invoices):
                    prior_invoices = ElicensingInvoice.objects.none()

        return prior_invoices

    @staticmethod
    def _collect_unpaid_obligations_for_crv_chain_newest_first(
        anchor: ComplianceReportVersion,
    ) -> list[dict]:
        """
        Walk back through previous_version pointers (newest → oldest).
        Collect only CRVs with non-void invoices and outstanding > 0.

        DB filtering improvements:
        - Build the CRV chain once (Python) to preserve the custom newest→oldest order.
        - Filter to obligations with a non-void invoice and outstanding > 0 in the DB.
        - Order results by the chain order via a CASE annotation.
        - Bulk-load related CRV, summary, and invoice to avoid per-row queries.
        - Refresh only the filtered candidates (often just a few).
        """
        results: list[dict] = []
        if not anchor:
            return results

        # 1) Build the chain (anchor → oldest) and preserve order
        chain_ids: list[int] = []
        seen: set[int] = set()
        cur: ComplianceReportVersion | None = anchor
        while cur and cur.id not in seen:
            seen.add(cur.id)
            chain_ids.append(cur.id)
            cur = getattr(cur, "previous_version", None)

        if not chain_ids:
            return results

        # 2) Rank by position in the chain (0 = newest)
        rank_case = Case(
            *[
                When(compliance_report_version_id=crv_id, then=Value(idx))
                for idx, crv_id in enumerate(chain_ids)
            ],
            default=Value(len(chain_ids)),
            output_field=IntegerField(),
        )

        # 3) Bulk select related invoice and CRV + summary
        candidates = (
            ComplianceObligation.objects.select_related(
                "elicensing_invoice",
                "compliance_report_version",
                "compliance_report_version__report_compliance_summary",
            )
            .filter(
                compliance_report_version_id__in=chain_ids,
                elicensing_invoice__isnull=False,
                elicensing_invoice__is_void=False,
                elicensing_invoice__outstanding_balance__gt=ZERO_DECIMAL,
            )
            .annotate(_rank=rank_case)
            .order_by("_rank")  # newest → oldest per chain order
        )

        # 4) Iterate only filtered candidates
        for obligation in candidates:
            crv = obligation.compliance_report_version
            wrap = ElicensingDataRefreshService.refresh_data_wrapper_by_compliance_report_version_id(
                crv.id, True
            )
            inv_refreshed = getattr(wrap, "invoice", None)
            if not inv_refreshed or getattr(inv_refreshed, "is_void", False):
                continue

            outstanding = (
                getattr(inv_refreshed, "outstanding_balance", ZERO_DECIMAL)
                or ZERO_DECIMAL
            ).quantize(MONEY)
            if outstanding <= ZERO_DECIMAL:
                continue

            # Use preloaded summary for prev_excess
            summary = getattr(crv, "report_compliance_summary", None)
            prev_excess = (
                getattr(summary, "excess_emissions", ZERO_DECIMAL) or ZERO_DECIMAL
            ).quantize(EMISS)

            # Sum payments
            paid: Decimal = DecreasedObligationHandler._sum_invoice_cash_payments(
                inv_refreshed
            )

            results.append(
                {
                    "version_id": crv.id,
                    "invoice_id": inv_refreshed.id,
                    "outstanding": outstanding,
                    "paid": paid,
                    "prev_excess_emissions": prev_excess,
                }
            )

        return results

    @staticmethod
    def _sum_already_applied_supplementary_adjustments_since_anchor(
        anchor_crv_id: int,
        invoice_ids: list[int],
    ) -> Decimal:
        """
        Sum the signed amounts of SUPPLEMENTARY adjustments applied to FEE line items
        on the given invoices WHERE the supplementary CRV id >= anchor id.

        Returned as a POSITIVE dollar amount to be subtracted from the refund pool.
        """
        if not invoice_ids:
            return ZERO_DECIMAL

        total_signed: Decimal = (
            ElicensingAdjustment.objects.filter(
                elicensing_line_item__elicensing_invoice_id__in=invoice_ids,
                elicensing_line_item__line_item_type=ElicensingLineItem.LineItemType.FEE,
                supplementary_compliance_report_version__id__gte=anchor_crv_id,
            )
            .exclude(reason=ElicensingAdjustment.Reason.COMPLIANCE_UNITS_APPLIED)
            .aggregate(total=Coalesce(Sum("amount"), ZERO_DECIMAL))
            .get("total", ZERO_DECIMAL)
        )

        if total_signed > ZERO_DECIMAL:
            raise ValueError(
                f"Unexpected positive supplementary adjustment total {total_signed} for invoices {invoice_ids} since anchor CRV {anchor_crv_id}"
            )

        already_applied = (-total_signed).quantize(MONEY)
        return already_applied

    @staticmethod
    def _sum_invoice_cash_payments(invoice: ElicensingInvoice) -> Decimal:
        """
        Sum CASH payments applied to FEE line items for a given invoice.

        Used only for the "voiding" rule:
          - We void only if the invoice becomes fully met AND there were no CASH payments.
        """
        fee_line_items: QuerySet[ElicensingLineItem] = (
            invoice.elicensing_line_items.filter(
                line_item_type=ElicensingLineItem.LineItemType.FEE
            ).prefetch_related(Prefetch("elicensing_payments"))
        )
        total = ZERO_DECIMAL
        for line_item in fee_line_items:
            for p in line_item.elicensing_payments.all():
                if p.amount is not None:
                    total += p.amount
        return (total or ZERO_DECIMAL).quantize(MONEY)

    # -------------------------------
    # Side-effect helpers
    # -------------------------------

    @staticmethod
    def _void_unpaid_invoices(previous_version_id: int) -> None:
        """
        Mark all NON-VOID invoices tied to the given previous CRV as void.

        Only called when:
          - The invoice is fully met by adjustments AND
          - There were no CASH payments (keeps accounting clean).
        """
        ElicensingInvoice.objects.filter(
            compliance_obligation__compliance_report_version_id=previous_version_id,
            is_void=False,
        ).update(is_void=True)

    @staticmethod
    def _reset_accruing_penalty_status(previous_version_id: int) -> None:
        """
        Reset an ACCRUING penalty status back to NONE once a decrease brings the obligation's fee balance to $0,
        as long as nothing was still owed after the deadline.

        The decrease adjustment is back-dated to the fee date, so the last transaction (payment or adjustment)
        only falls after the effective deadline when a real payment came in late. In that case a penalty
        genuinely accrued for those days and the status is left alone. The obligation is no longer
        OBLIGATION_NOT_MET, so the overnight handlers never revisit it and the status would otherwise
        stay ACCRUING forever
        """
        obligation = (
            ComplianceObligation.objects.select_related(
                "elicensing_invoice",
                "compliance_report_version__compliance_report__compliance_period",
            )
            .filter(
                compliance_report_version_id=previous_version_id,
                penalty_status=ComplianceObligation.PenaltyStatus.ACCRUING,
            )
            .exclude(compliance_penalties__isnull=False)
            .first()
        )
        if not obligation:
            return

        last_transaction_date = (
            PenaltyCalculationService.determine_last_transaction_date(obligation)
        )
        effective_deadline = PenaltyCalculationService.get_penalty_accrual_context(
            obligation
        ).effective_deadline
        if (
            last_transaction_date is not None
            and last_transaction_date > effective_deadline
        ):
            return

        obligation.penalty_status = ComplianceObligation.PenaltyStatus.NONE
        obligation.save(update_fields=["penalty_status"])

    @staticmethod
    def _mark_previous_version_fully_met(previous_version_id: int) -> None:
        """
        Set the previous CRV's status to OBLIGATION_FULLY_MET or OBLIGATION_MET_INTEREST_NOT_PAID if FAA
        interest is still outstanding, once its invoice's fee balance reaches $0.

        Reads the invoice fresh from the DB: by this point `create_adjustment_for_target_version` has
        already posted the fee adjustment and force-refreshed the invoice's balances from eLicensing.
        """
        invoice = ElicensingInvoice.objects.get(
            compliance_obligation__compliance_report_version_id=previous_version_id
        )
        # invoice_interest_balance should never be None here; fail loudly
        interest_not_paid = invoice.invoice_interest_balance > ZERO_DECIMAL  # type: ignore[operator]
        status = (
            ComplianceReportVersion.ComplianceStatus.OBLIGATION_MET_INTEREST_NOT_PAID
            if interest_not_paid
            else ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )
        ComplianceReportVersion.objects.filter(id=previous_version_id).update(
            status=status
        )

    @staticmethod
    def _record_manual_handling(
        compliance_report_version_id: int,
        context: str = ComplianceReportVersionManualHandling.Context.OBLIGATION_REFUND_POOL_CASH,
    ) -> None:
        """
        Create a related ComplianceReportVersionManualHandling record and set the
        CRV status to REQUIRES_MANUAL_HANDLING.
        """
        crv = ComplianceReportVersion.objects.get(id=compliance_report_version_id)

        # Create manual-handling record for this supplementary report
        ComplianceReportVersionManualHandling.objects.create(
            compliance_report_version=crv,
            handling_type=ComplianceReportVersionManualHandling.HandlingType.OBLIGATION,
            context=context,
        )

        crv.status = ComplianceReportVersion.ComplianceStatus.REQUIRES_MANUAL_HANDLING
        crv.save(update_fields=["status"])

    @staticmethod
    def _has_compliance_units_on_voided_invoice(
        invoice_adjustments: list[InvoiceAdjustment],
    ) -> bool:
        """
        Return True if the decrease voids an invoice that already has compliance units applied to it
        The void cancels the obligation the units were applied against, so the units need manual handling
        """
        voided_version_ids = [
            invoice_adjustment.version_id
            for invoice_adjustment in invoice_adjustments
            if invoice_adjustment.should_void_invoice
        ]
        if not voided_version_ids:
            return False

        return ElicensingAdjustment.objects.filter(
            elicensing_line_item__elicensing_invoice__compliance_obligation__compliance_report_version_id__in=voided_version_ids,
            reason=ElicensingAdjustment.Reason.COMPLIANCE_UNITS_APPLIED,
        ).exists()

    @staticmethod
    def _has_credit_usage_over_cap(
        invoice_adjustments: list[InvoiceAdjustment],
    ) -> bool:
        """
        Return True if the decrease pushes the compliance units already applied to any target obligation
        over the allowed cap (the decrease shrinks the cap). The invoice_adjustments decrease amount is passed as
        the pending supplementary adjustment, so the cap reflects the decrease before it is posted
        """
        from compliance.service.bc_carbon_registry.apply_compliance_units_service import (
            ApplyComplianceUnitsService,
        )

        return any(
            ApplyComplianceUnitsService.is_credit_usage_over_cap(
                invoice_adjustment.version_id,
                pending_supplementary_adjustment=(
                    ZERO_DECIMAL
                    if invoice_adjustment.should_void_invoice
                    else invoice_adjustment.applied
                ),
            )
            for invoice_adjustment in invoice_adjustments
        )

    @staticmethod
    def _create_earned_credits(
        compliance_report_version_id: int, tonnes: Decimal
    ) -> None:
        """
        Create an earned-credits record on the NEW CRV and set status accordingly.
        """
        crv = ComplianceReportVersion.objects.get(id=compliance_report_version_id)
        ComplianceEarnedCreditsService.create_earned_credits_record(
            compliance_report_version=crv,
            amount=int(tonnes),
        )
        crv.status = ComplianceReportVersion.ComplianceStatus.EARNED_CREDITS
        crv.save()
