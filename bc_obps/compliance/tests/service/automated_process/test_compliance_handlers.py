from datetime import datetime, timedelta
from decimal import Decimal
from unittest.mock import patch

import pytest
from common.lib import pgtrigger
from compliance.models import (
    ComplianceObligation,
    CompliancePenalty,
    ComplianceReportVersion,
)
from compliance.service.automated_process.compliance_handlers import (
    ComplianceHandlerManager,
    InterestPaidHandler,
    MaxPenaltyHandler,
    ObligationPaidHandler,
    PenaltyAccruingHandler,
    PenaltyPaidHandler,
)
from compliance.service.penalty_calculation_service import CalculatedPenaltyData
from compliance.tests.utils.compliance_test_helper import ComplianceTestHelper
from django.utils import timezone
from model_bakery import baker

pytestmark = pytest.mark.django_db


class TestPenaltyPaidHandler:
    def setup_method(self):
        self.compliance_report_version = baker.make_recipe(
            "compliance.tests.utils.compliance_report_version"
        )
        self.obligation = baker.make_recipe(
            "compliance.tests.utils.compliance_obligation",
            compliance_report_version=self.compliance_report_version,
            penalty_status=ComplianceObligation.PenaltyStatus.NOT_PAID,
        )
        self.invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            outstanding_balance=Decimal("0.00"),
        )
        self.penalty = baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            elicensing_invoice=self.invoice,
            compliance_obligation=self.obligation,
        )
        self.handler = PenaltyPaidHandler()

    def test_can_handle_with_penalty_and_paid(self):
        self.penalty.status = CompliancePenalty.Status.NOT_PAID
        self.penalty.save(update_fields=["status"])

        result = self.handler.can_handle(self.invoice)
        assert result is True

    def test_can_not_handle_without_penalty(self):
        self.penalty.delete()
        self.invoice.refresh_from_db()
        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_not_handle_with_penalty_but_not_paid(self):
        self.invoice.outstanding_balance = Decimal("100.00")
        self.invoice.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_not_handle_penalty_already_paid(self):
        self.penalty.status = CompliancePenalty.Status.PAID
        self.penalty.save(update_fields=["status"])

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_not_handle_penalty_without_invoice(self):
        # Penalty exists but has no elicensing invoice
        self.penalty.elicensing_invoice = None
        self.penalty.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    @patch(
        "compliance.service.compliance_obligation_service.ComplianceObligationService.update_penalty_status"
    )
    @patch("compliance.tasks.retryable_send_notice_of_penalty_paid_email")
    def test_handle_updates_penalty_status(
        self, mock_retryable_send_notice_of_penalty_paid_email, mock_update_status
    ):
        self.handler.handle(self.invoice)

        mock_update_status.assert_called_once_with(
            self.obligation.pk, ComplianceObligation.PenaltyStatus.PAID
        )
        mock_retryable_send_notice_of_penalty_paid_email.execute.assert_called_once_with(
            self.obligation.id
        )

    @patch(
        "compliance.service.compliance_obligation_service.ComplianceObligationService.update_penalty_status"
    )
    @patch("compliance.tasks.retryable_send_notice_of_penalty_paid_email")
    def test_handle_skips_if_already_paid(
        self, mock_retryable_send_notice_of_penalty_paid_email, mock_update_status
    ):
        self.obligation.penalty_status = ComplianceObligation.PenaltyStatus.PAID
        self.obligation.save()

        self.handler.handle(self.invoice)

        mock_update_status.assert_not_called()
        mock_retryable_send_notice_of_penalty_paid_email.execute.assert_called_once_with(
            self.obligation.id
        )

    @patch(
        "compliance.service.compliance_obligation_service.ComplianceObligationService.update_penalty_status"
    )
    @patch("compliance.tasks.retryable_send_notice_of_penalty_paid_email")
    def test_handle_does_not_update_status_if_any_penalty_unpaid(
        self, mock_retryable_send_notice_of_penalty_paid_email, mock_update_status
    ):
        other_invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            outstanding_balance=Decimal("100.00"),
        )
        baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            elicensing_invoice=other_invoice,
            compliance_obligation=self.obligation,
        )

        self.handler.handle(self.invoice)

        mock_update_status.assert_not_called()
        mock_retryable_send_notice_of_penalty_paid_email.execute.assert_called_once_with(
            self.obligation.id
        )

    @patch(
        "compliance.service.compliance_obligation_service.ComplianceObligationService.update_penalty_status"
    )
    @patch("compliance.tasks.retryable_send_notice_of_penalty_paid_email")
    def test_handle_updates_status_when_all_penalties_paid_multiple(
        self, mock_retryable_send_notice_of_penalty_paid_email, mock_update_status
    ):
        other_invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            outstanding_balance=Decimal("0.00"),
        )
        baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            elicensing_invoice=other_invoice,
            compliance_obligation=self.obligation,
        )

        self.handler.handle(self.invoice)

        mock_update_status.assert_called_once_with(
            self.obligation.pk, ComplianceObligation.PenaltyStatus.PAID
        )
        mock_retryable_send_notice_of_penalty_paid_email.execute.assert_called_once_with(
            self.obligation.id
        )


class TestPenaltyAccruingHandler:
    def setup_method(self):
        self.compliance_report_version = baker.make_recipe(
            "compliance.tests.utils.compliance_report_version",
            status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
        )
        self.obligation = baker.make_recipe(
            "compliance.tests.utils.compliance_obligation",
            compliance_report_version=self.compliance_report_version,
            penalty_status=ComplianceObligation.PenaltyStatus.NOT_PAID,
        )
        self.invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            compliance_obligation=self.obligation,
            outstanding_balance=Decimal("100.00"),
            due_date=timezone.now().date() - timedelta(days=1),  # Past due
        )
        self.handler = PenaltyAccruingHandler()

    def test_can_handle_obligation_not_met_and_overdue(self):
        result = self.handler.can_handle(self.invoice)
        assert result is True

    def test_can_not_handle_with_existing_penalty(self):
        penalty = baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            compliance_obligation=self.obligation,
        )
        penalty.elicensing_invoice = self.invoice
        penalty.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_not_handle_obligation_met(self):
        self.compliance_report_version.status = (
            ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )
        self.compliance_report_version.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_not_handle_not_overdue(self):
        self.invoice.due_date = timezone.now().date() + timedelta(days=1)
        self.invoice.save()
        compliance_period = (
            self.compliance_report_version.compliance_report.compliance_period
        )
        compliance_period.compliance_deadline = self.invoice.due_date
        compliance_period.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_not_handle_no_outstanding_balance(self):
        self.invoice.outstanding_balance = Decimal("0.00")
        self.invoice.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    @patch(
        "compliance.service.compliance_obligation_service.ComplianceObligationService.update_penalty_status"
    )
    def test_handle_updates_penalty_status(self, mock_update_status):
        self.handler.handle(self.invoice)
        mock_update_status.assert_called_once_with(
            self.obligation.pk, ComplianceObligation.PenaltyStatus.ACCRUING
        )

    @patch(
        "compliance.service.compliance_obligation_service.ComplianceObligationService.update_penalty_status"
    )
    def test_handle_skips_if_already_accruing(self, mock_update_status):
        self.obligation.penalty_status = ComplianceObligation.PenaltyStatus.ACCRUING
        self.obligation.save()

        self.handler.handle(self.invoice)

        mock_update_status.assert_not_called()

    def test_can_not_handle_when_a_penalty_has_maxed_out(self):
        baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            compliance_obligation=self.obligation,
            penalty_type=CompliancePenalty.PenaltyType.AUTOMATIC_OVERDUE,
            elicensing_invoice=baker.make_recipe(
                "compliance.tests.utils.elicensing_invoice"
            ),
        )

        assert self.handler.can_handle(self.invoice) is False


class TestObligationPaidHandler:
    def setup_method(self):
        self.compliance_report_version = baker.make_recipe(
            "compliance.tests.utils.compliance_report_version",
            status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
        )
        self.obligation = baker.make_recipe(
            "compliance.tests.utils.compliance_obligation",
            compliance_report_version=self.compliance_report_version,
        )
        self.invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            compliance_obligation=self.obligation,
            outstanding_balance=Decimal("0.00"),
            invoice_fee_balance=Decimal("0.00"),
            due_date=timezone.now().date() - timedelta(days=1),  # Past due
        )
        compliance_period = (
            self.compliance_report_version.compliance_report.compliance_period
        )
        compliance_period.compliance_deadline = self.invoice.due_date
        compliance_period.save()
        self.line_item = baker.make_recipe(
            "compliance.tests.utils.elicensing_line_item",
            elicensing_invoice=self.invoice,
        )
        self.payment = baker.make_recipe(
            "compliance.tests.utils.elicensing_payment",
            elicensing_line_item=self.line_item,
            received_date=self.invoice.due_date + timedelta(days=1),
        )
        with pgtrigger.ignore(
            "compliance.ComplianceObligation:set_updated_audit_columns"
        ):
            self.obligation.elicensing_invoice = self.invoice
            self.obligation.created_at = timezone.now()
            self.obligation.save()
        self.handler = ObligationPaidHandler()

    def test_can_handle_obligation_not_met_and_paid(self):
        result = self.handler.can_handle(self.invoice)
        assert result is True

    def test_can_not_handle_obligation_already_met(self):
        self.compliance_report_version.status = (
            ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )
        self.compliance_report_version.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_not_handle_with_fee_balance_outstanding(self):
        self.invoice.invoice_fee_balance = Decimal("100.00")
        self.invoice.outstanding_balance = Decimal("100.00")
        self.invoice.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_handle_when_only_faa_interest_is_outstanding(self):
        # The fee (tCO2e obligation) is fully paid but FAA interest is still owing.
        # Unpaid interest must not block the obligation from being considered met
        self.invoice.invoice_fee_balance = Decimal("0.00")
        self.invoice.invoice_interest_balance = Decimal("50.00")
        self.invoice.outstanding_balance = Decimal("50.00")
        self.invoice.save()

        result = self.handler.can_handle(self.invoice)
        assert result is True

    def test_can_not_handle_with_penalty_invoice(self):
        baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            compliance_obligation=self.obligation,
            elicensing_invoice=self.invoice,
        )

        result = self.handler.can_handle(self.invoice)
        assert result is False

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_handle_updates_compliance_status_and_creates_penalty_when_overdue(
        self,
        mock_retryable_notice_of_obligation_met_email,
        mock_create_penalty,
    ):
        self.handler.handle(self.invoice)
        compliance_deadline = self.compliance_report_version.compliance_report.compliance_period.compliance_deadline

        self.compliance_report_version.refresh_from_db()
        assert (
            self.compliance_report_version.status
            == ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )
        mock_create_penalty.execute.assert_called_once_with(
            obligation_id=self.obligation.id,
            penalty_type=CompliancePenalty.PenaltyType.AUTOMATIC_OVERDUE,
            effective_deadline=compliance_deadline,
        )
        mock_retryable_notice_of_obligation_met_email.execute.assert_called_once_with(
            self.obligation.id
        )

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_handle_sets_interest_not_paid_status_when_faa_interest_outstanding(
        self,
        mock_retryable_notice_of_obligation_met_email,
        mock_create_penalty,
    ):
        # Fee is paid but FAA interest remains outstanding
        self.invoice.invoice_interest_balance = Decimal("50.00")
        self.invoice.outstanding_balance = Decimal("50.00")
        self.invoice.save()

        self.handler.handle(self.invoice)

        self.compliance_report_version.refresh_from_db()
        assert (
            self.compliance_report_version.status
            == ComplianceReportVersion.ComplianceStatus.OBLIGATION_MET_INTEREST_NOT_PAID
        )
        mock_retryable_notice_of_obligation_met_email.execute.assert_called_once_with(
            self.obligation.id
        )
        mock_create_penalty.execute.assert_called_once()

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_handle_updates_compliance_status_but_does_not_create_penalty_when_not_overdue(
        self,
        mock_retryable_notice_of_obligation_met_email,
        mock_create_penalty,
    ):
        self.invoice.due_date = timezone.now().date() + timedelta(days=1)
        self.invoice.save()
        compliance_period = (
            self.compliance_report_version.compliance_report.compliance_period
        )
        compliance_period.compliance_deadline = self.invoice.due_date
        compliance_period.save()

        self.handler.handle(self.invoice)

        self.compliance_report_version.refresh_from_db()
        assert (
            self.compliance_report_version.status
            == ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )
        mock_create_penalty.execute.assert_not_called()
        mock_retryable_notice_of_obligation_met_email.execute.assert_called_once_with(
            self.obligation.id
        )

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_handle_creates_late_submission_penalty_when_supplementary_obligation_created_past_deadline(
        self,
        mock_retryable_notice_of_obligation_met_email,
        mock_create_penalty,
    ):
        self.compliance_report_version.is_supplementary = True
        with pgtrigger.ignore(
            "compliance.ComplianceObligation:set_updated_audit_columns"
        ):
            compliance_deadline = self.obligation.compliance_report_version.compliance_report.compliance_period.compliance_deadline

            deadline_datetime = timezone.make_aware(
                datetime(
                    compliance_deadline.year,
                    compliance_deadline.month,
                    compliance_deadline.day,
                )
            )
            self.compliance_report_version.is_supplementary = True
            self.obligation.created_at = deadline_datetime + timedelta(days=5)
            self.invoice.due_date = (deadline_datetime + timedelta(days=30)).date()
            self.compliance_report_version.save()
            self.obligation.save()
            self.invoice.save()

        self.handler.handle(self.invoice)

        mock_create_penalty.execute.assert_called_once_with(
            obligation_id=self.obligation.id,
            penalty_type=CompliancePenalty.PenaltyType.LATE_SUBMISSION,
            effective_deadline=compliance_deadline,
        )
        mock_retryable_notice_of_obligation_met_email.execute.assert_called_once_with(
            self.obligation.id
        )

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_handle_does_not_create_late_submission_penalty_when_initial_obligation_created_past_deadline(
        self,
        mock_retryable_notice_of_obligation_met_email,
        mock_create_penalty,
    ):
        self.compliance_report_version.is_supplementary = False
        with pgtrigger.ignore(
            "compliance.ComplianceObligation:set_updated_audit_columns"
        ):
            deadline_date = self.obligation.compliance_report_version.compliance_report.compliance_period.compliance_deadline
            deadline_datetime = timezone.make_aware(
                datetime(deadline_date.year, deadline_date.month, deadline_date.day)
            )
            self.obligation.created_at = deadline_datetime + timedelta(days=5)
            self.obligation.save()

        self.handler.handle(self.invoice)

        mock_create_penalty.execute.assert_called_once_with(
            obligation_id=self.obligation.id,
            penalty_type=CompliancePenalty.PenaltyType.AUTOMATIC_OVERDUE,
            effective_deadline=deadline_date,
        )
        mock_retryable_notice_of_obligation_met_email.execute.assert_called_once_with(
            self.obligation.id
        )

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_handle_does_not_create_late_submission_penalty_when_supplementary_obligation_created_before_deadline(
        self,
        mock_retryable_notice_of_obligation_met_email,
        mock_create_penalty,
    ):
        self.compliance_report_version.is_supplementary = True
        with pgtrigger.ignore(
            "compliance.ComplianceObligation:set_updated_audit_columns"
        ):
            deadline_date = self.obligation.compliance_report_version.compliance_report.compliance_period.compliance_deadline
            deadline_datetime = timezone.make_aware(
                datetime(deadline_date.year, deadline_date.month, deadline_date.day)
            )
            self.obligation.created_at = deadline_datetime - timedelta(days=5)
            self.obligation.save()

        self.handler.handle(self.invoice)

        mock_create_penalty.execute.assert_called_once_with(
            obligation_id=self.obligation.id,
            penalty_type=CompliancePenalty.PenaltyType.AUTOMATIC_OVERDUE,
            effective_deadline=deadline_date,
        )
        mock_retryable_notice_of_obligation_met_email.execute.assert_called_once_with(
            self.obligation.id
        )

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_handle_updates_compliance_status_but_does_not_create_penalty_when_payment_received_on_time(
        self,
        mock_retryable_notice_of_obligation_met_email,
        mock_create_penalty,
    ):
        # This tests when the due date has passed, but the payment was received on time, just not processed until after the invoice due date
        self.payment.received_date = self.invoice.due_date - timedelta(days=1)
        self.payment.save()

        self.handler.handle(self.invoice)

        self.compliance_report_version.refresh_from_db()
        assert (
            self.compliance_report_version.status
            == ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )
        mock_create_penalty.execute.assert_not_called()
        mock_retryable_notice_of_obligation_met_email.execute.assert_called_once_with(
            self.obligation.id
        )

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_handle_resets_accruing_penalty_status_when_paid_on_deadline_date(
        self,
        mock_retryable_notice_of_obligation_met_email,
        mock_create_penalty,
    ):
        # The obligation was set to ACCRUING because the payment was not processed until after the deadline
        self.obligation.penalty_status = ComplianceObligation.PenaltyStatus.ACCRUING
        self.obligation.save()
        self.payment.received_date = self.invoice.due_date
        self.payment.save()

        self.handler.handle(self.invoice)

        self.obligation.refresh_from_db()
        assert self.obligation.penalty_status == ComplianceObligation.PenaltyStatus.NONE
        mock_create_penalty.execute.assert_not_called()

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_handle_does_not_create_a_second_penalty_when_one_already_maxed_out(
        self,
        mock_retryable_notice_of_obligation_met_email,
        mock_create_penalty,
    ):
        baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            compliance_obligation=self.obligation,
            penalty_type=CompliancePenalty.PenaltyType.AUTOMATIC_OVERDUE,
            elicensing_invoice=baker.make_recipe(
                "compliance.tests.utils.elicensing_invoice"
            ),
        )

        self.handler.handle(self.invoice)

        self.compliance_report_version.refresh_from_db()
        assert (
            self.compliance_report_version.status
            == ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )
        mock_create_penalty.execute.assert_not_called()


class TestInterestPaidHandler:
    def setup_method(self):
        self.compliance_report_version = baker.make_recipe(
            "compliance.tests.utils.compliance_report_version",
            status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_MET_INTEREST_NOT_PAID,
        )
        self.obligation = baker.make_recipe(
            "compliance.tests.utils.compliance_obligation",
            compliance_report_version=self.compliance_report_version,
        )
        self.invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            compliance_obligation=self.obligation,
            outstanding_balance=Decimal("0.00"),
            invoice_fee_balance=Decimal("0.00"),
            invoice_interest_balance=Decimal("0.00"),
        )
        with pgtrigger.ignore(
            "compliance.ComplianceObligation:set_updated_audit_columns"
        ):
            self.obligation.elicensing_invoice = self.invoice
            self.obligation.save()
        self.handler = InterestPaidHandler()

    def test_can_handle_when_interest_not_paid_status_and_interest_now_zero(self):
        result = self.handler.can_handle(self.invoice)
        assert result is True

    def test_can_not_handle_when_interest_still_outstanding(self):
        self.invoice.invoice_interest_balance = Decimal("25.00")
        self.invoice.outstanding_balance = Decimal("25.00")
        self.invoice.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_not_handle_when_status_is_not_interest_not_paid(self):
        self.compliance_report_version.status = (
            ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )
        self.compliance_report_version.save()

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_can_not_handle_with_penalty_invoice(self):
        baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            compliance_obligation=self.obligation,
            elicensing_invoice=self.invoice,
        )

        result = self.handler.can_handle(self.invoice)
        assert result is False

    def test_handle_updates_status_to_fully_met(self):
        self.handler.handle(self.invoice)

        self.compliance_report_version.refresh_from_db()
        assert (
            self.compliance_report_version.status
            == ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )


class TestComplianceHandlerManager:
    def setup_method(self):
        self.manager = ComplianceHandlerManager()
        self.compliance_report_version = baker.make_recipe(
            "compliance.tests.utils.compliance_report_version",
            status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
        )
        self.obligation = baker.make_recipe(
            "compliance.tests.utils.compliance_obligation",
            compliance_report_version=self.compliance_report_version,
            penalty_status=ComplianceObligation.PenaltyStatus.NOT_PAID,
        )

        with pgtrigger.ignore(
            "compliance.ComplianceObligation:set_updated_audit_columns"
        ):
            self.obligation.created_at = timezone.now()
            self.obligation.save()

    def _spy_on(self, handler_type):
        handler = next(h for h in self.manager.handlers if isinstance(h, handler_type))
        return patch.object(handler, "handle", wraps=handler.handle)

    def test_initialization(self):
        assert len(self.manager.handlers) == 5
        assert any(isinstance(h, PenaltyPaidHandler) for h in self.manager.handlers)
        assert any(isinstance(h, PenaltyAccruingHandler) for h in self.manager.handlers)
        assert any(isinstance(h, MaxPenaltyHandler) for h in self.manager.handlers)
        assert any(isinstance(h, ObligationPaidHandler) for h in self.manager.handlers)
        assert any(isinstance(h, InterestPaidHandler) for h in self.manager.handlers)

    def test_process_compliance_updates_no_handlers_match(self):
        invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            compliance_obligation=self.obligation,
            outstanding_balance=Decimal("100.00"),
            due_date=timezone.now().date() + timedelta(days=1),  # Not overdue
        )

        compliance_period = invoice.compliance_obligation.compliance_report_version.compliance_report.compliance_period
        compliance_period.compliance_deadline = invoice.due_date
        compliance_period.save()
        # Mock the handle methods of all handlers
        with (
            patch.object(
                self.manager.handlers[0], "handle"
            ) as mock_penalty_paid_handle,
            patch.object(
                self.manager.handlers[1], "handle"
            ) as mock_penalty_accruing_handle,
            patch.object(
                self.manager.handlers[2], "handle"
            ) as mock_obligation_paid_handle,
        ):
            self.manager.process_compliance_updates(invoice)

            # Verify that none of the handlers' handle methods were called
            mock_penalty_paid_handle.assert_not_called()
            mock_penalty_accruing_handle.assert_not_called()
            mock_obligation_paid_handle.assert_not_called()

    @patch(
        "compliance.service.compliance_obligation_service.ComplianceObligationService.update_penalty_status"
    )
    def test_process_compliance_updates_penalty_accruing_handler_matches(
        self, mock_update_status
    ):
        invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            compliance_obligation=self.obligation,
            outstanding_balance=Decimal("100.00"),
            due_date=timezone.now().date() - timedelta(days=1),  # Overdue
        )

        # Spy on all handlers to verify which ones are called
        with (
            patch.object(
                self.manager.handlers[0],
                "handle",
                wraps=self.manager.handlers[0].handle,
            ) as spy_penalty_paid,
            patch.object(
                self.manager.handlers[1],
                "handle",
                wraps=self.manager.handlers[1].handle,
            ) as spy_penalty_accruing,
            patch.object(
                self.manager.handlers[2],
                "handle",
                wraps=self.manager.handlers[2].handle,
            ) as spy_obligation_paid,
        ):
            self.manager.process_compliance_updates(invoice)

            # Verify only PenaltyAccruingHandler's handle method was called
            spy_penalty_paid.assert_not_called()
            spy_penalty_accruing.assert_called_once_with(invoice)
            spy_obligation_paid.assert_not_called()

        # Verify the service was called as expected
        mock_update_status.assert_called_once_with(
            self.obligation.pk, ComplianceObligation.PenaltyStatus.ACCRUING
        )

    @patch("compliance.tasks.retryable_create_penalty")
    def test_process_compliance_updates_obligation_paid_handler_matches(
        self, mock_create_penalty
    ):
        invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            compliance_obligation=self.obligation,
            outstanding_balance=Decimal("0.00"),
            invoice_fee_balance=Decimal("0.00"),
            due_date=timezone.now().date() - timedelta(days=1),  # Overdue
        )
        compliance_period = invoice.compliance_obligation.compliance_report_version.compliance_report.compliance_period
        compliance_period.compliance_deadline = invoice.due_date
        compliance_period.save()
        line_item = baker.make_recipe(
            "compliance.tests.utils.elicensing_line_item", elicensing_invoice=invoice
        )
        baker.make_recipe(
            "compliance.tests.utils.elicensing_payment",
            elicensing_line_item=line_item,
            received_date=invoice.due_date + timedelta(days=1),
        )

        # Spy on all handlers to verify which ones are called
        with (
            self._spy_on(PenaltyPaidHandler) as spy_penalty_paid,
            self._spy_on(PenaltyAccruingHandler) as spy_penalty_accruing,
            self._spy_on(MaxPenaltyHandler) as spy_max_penalty,
            self._spy_on(ObligationPaidHandler) as spy_obligation_paid,
        ):
            self.manager.process_compliance_updates(invoice)

            # Verify only ObligationPaidHandler's handle method was called
            spy_penalty_paid.assert_not_called()
            spy_penalty_accruing.assert_not_called()
            spy_max_penalty.assert_not_called()
            spy_obligation_paid.assert_called_once_with(invoice)

        # Verify compliance status was updated
        self.compliance_report_version.refresh_from_db()
        assert (
            self.compliance_report_version.status
            == ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )

        # Verify penalty creation service was called
        mock_create_penalty.execute.assert_called_once_with(
            obligation_id=self.obligation.id,
            penalty_type=CompliancePenalty.PenaltyType.AUTOMATIC_OVERDUE,
            effective_deadline=compliance_period.compliance_deadline,
        )

    @patch("compliance.tasks.retryable_create_penalty")
    @patch("compliance.tasks.retryable_notice_of_obligation_met_email")
    def test_process_compliance_updates_interest_paid_handler_matches(
        self, mock_retryable_notice_of_obligation_met_email, mock_create_penalty
    ):
        self.compliance_report_version.status = (
            ComplianceReportVersion.ComplianceStatus.OBLIGATION_MET_INTEREST_NOT_PAID
        )
        self.compliance_report_version.save()

        invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            compliance_obligation=self.obligation,
            outstanding_balance=Decimal("0.00"),
            invoice_fee_balance=Decimal("0.00"),
            invoice_interest_balance=Decimal("0.00"),
        )

        # Spy on all handlers to verify which one is called
        with (
            self._spy_on(PenaltyPaidHandler) as spy_penalty_paid,
            self._spy_on(PenaltyAccruingHandler) as spy_penalty_accruing,
            self._spy_on(MaxPenaltyHandler) as spy_max_penalty,
            self._spy_on(ObligationPaidHandler) as spy_obligation_paid,
            self._spy_on(InterestPaidHandler) as spy_interest_paid,
        ):
            self.manager.process_compliance_updates(invoice)

            spy_penalty_paid.assert_not_called()
            spy_penalty_accruing.assert_not_called()
            spy_max_penalty.assert_not_called()
            spy_obligation_paid.assert_not_called()
            spy_interest_paid.assert_called_once_with(invoice)

        # Verify no obligation-met side effects re-fire on the interest-paid transition
        mock_retryable_notice_of_obligation_met_email.execute.assert_not_called()
        mock_create_penalty.execute.assert_not_called()

        self.compliance_report_version.refresh_from_db()
        assert (
            self.compliance_report_version.status
            == ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )


class TestMaxPenaltyHandler:
    def setup_method(self):
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        self.compliance_report_version = test_data.compliance_report_version
        self.obligation = test_data.compliance_obligation
        self.invoice = test_data.invoice

        # The deadline has to be far enough in the past for a penalty to have had time to max out
        self.compliance_period = (
            self.compliance_report_version.compliance_report.compliance_period
        )
        self.compliance_period.compliance_deadline = timezone.now().date() - timedelta(
            days=400
        )
        self.compliance_period.save()
        self.invoice.due_date = self.compliance_period.compliance_deadline
        self.invoice.save()

        with pgtrigger.ignore(
            "compliance.ComplianceObligation:set_updated_audit_columns"
        ):
            self.obligation.penalty_status = ComplianceObligation.PenaltyStatus.ACCRUING
            self.obligation.fee_amount_dollars = Decimal("1000.00")
            self.obligation.created_at = timezone.now() - timedelta(days=400)
            self.obligation.save()

        self.cap_date = timezone.now().date() - timedelta(days=30)
        self.handler = MaxPenaltyHandler()

    def _capped_penalty_data(self, cap_reached_date):
        return CalculatedPenaltyData(
            penalty_type=CompliancePenalty.PenaltyType.AUTOMATIC_OVERDUE,
            penalty_charge_rate=Decimal("0.38"),
            days_late=366,
            accumulated_penalty=Decimal("1500.00"),
            accumulated_compounding=Decimal("1500.00"),
            total_penalty=Decimal("3000.00"),
            faa_interest=Decimal("0.00"),
            total_amount=Decimal("3000.00"),
            daily_accumulated_list=[],
            cap_reached_date=cap_reached_date,
        )

    @patch(
        "compliance.service.penalty_calculation_service.PenaltyCalculationService.calculate_penalty"
    )
    def test_can_handle_when_penalty_has_maxed_out(self, mock_calculate):
        mock_calculate.return_value = self._capped_penalty_data(self.cap_date)

        assert self.handler.can_handle(self.invoice) is True

    @patch(
        "compliance.service.penalty_calculation_service.PenaltyCalculationService.calculate_penalty"
    )
    def test_can_not_handle_when_penalty_is_below_the_cap(self, mock_calculate):
        mock_calculate.return_value = self._capped_penalty_data(None)

        assert self.handler.can_handle(self.invoice) is False

    @patch(
        "compliance.service.penalty_calculation_service.PenaltyCalculationService.calculate_penalty"
    )
    def test_can_not_handle_when_penalty_already_exists(self, mock_calculate):
        mock_calculate.return_value = self._capped_penalty_data(self.cap_date)
        baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            compliance_obligation=self.obligation,
            penalty_type=CompliancePenalty.PenaltyType.AUTOMATIC_OVERDUE,
        )

        assert self.handler.can_handle(self.invoice) is False
        mock_calculate.assert_not_called()

    @patch(
        "compliance.service.penalty_calculation_service.PenaltyCalculationService.calculate_penalty"
    )
    def test_can_not_handle_when_obligation_is_met(self, mock_calculate):
        self.compliance_report_version.status = (
            ComplianceReportVersion.ComplianceStatus.OBLIGATION_FULLY_MET
        )
        self.compliance_report_version.save()

        assert self.handler.can_handle(self.invoice) is False
        mock_calculate.assert_not_called()

    @patch(
        "compliance.service.penalty_calculation_service.PenaltyCalculationService.calculate_penalty"
    )
    def test_can_not_handle_when_penalty_is_not_accruing(self, mock_calculate):
        self.obligation.penalty_status = ComplianceObligation.PenaltyStatus.NONE
        self.obligation.save()
        self.invoice.refresh_from_db()

        assert self.handler.can_handle(self.invoice) is False
        mock_calculate.assert_not_called()

    @patch(
        "compliance.service.penalty_calculation_service.PenaltyCalculationService.calculate_penalty"
    )
    def test_can_not_handle_when_fee_balance_is_paid(self, mock_calculate):
        self.invoice.invoice_fee_balance = Decimal("0.00")
        self.invoice.save()

        assert self.handler.can_handle(self.invoice) is False
        mock_calculate.assert_not_called()

    @patch(
        "compliance.service.penalty_calculation_service.PenaltyCalculationService.calculate_penalty"
    )
    def test_can_not_handle_before_the_deadline(self, mock_calculate):
        self.compliance_period.compliance_deadline = timezone.now().date() + timedelta(
            days=1
        )
        self.compliance_period.save()

        assert self.handler.can_handle(self.invoice) is False
        mock_calculate.assert_not_called()

    def test_can_not_handle_penalty_invoice(self):
        penalty_invoice = baker.make_recipe(
            "compliance.tests.utils.elicensing_invoice",
            outstanding_balance=Decimal("3000.00"),
        )
        baker.make_recipe(
            "compliance.tests.utils.compliance_penalty",
            compliance_obligation=self.obligation,
            elicensing_invoice=penalty_invoice,
        )

        assert self.handler.can_handle(penalty_invoice) is False

    @patch("compliance.tasks.retryable_create_penalty")
    @patch(
        "compliance.service.penalty_calculation_service.PenaltyCalculationService.calculate_penalty"
    )
    def test_handle_creates_penalty_accruing_up_to_the_cap_date(
        self, mock_calculate, mock_create_penalty
    ):
        mock_calculate.return_value = self._capped_penalty_data(self.cap_date)

        self.handler.can_handle(self.invoice)
        self.handler.handle(self.invoice)

        mock_create_penalty.execute.assert_called_once_with(
            obligation_id=self.obligation.id,
            penalty_type=CompliancePenalty.PenaltyType.AUTOMATIC_OVERDUE,
            effective_deadline=self.compliance_period.compliance_deadline,
            final_accrual_date=self.cap_date,
        )


def test_max_penalty_handler_is_registered_after_the_accruing_handler():
    """
    PenaltyAccruingHandler is what moves an obligation into the ACCRUING state that MaxPenaltyHandler
    acts on, so it has to run first
    """
    handlers = [type(handler) for handler in ComplianceHandlerManager().handlers]

    assert MaxPenaltyHandler in handlers
    assert handlers.index(MaxPenaltyHandler) > handlers.index(PenaltyAccruingHandler)
