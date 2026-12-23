from dataclasses import dataclass
from typing import Any

from django.db import transaction
from django.db.models import F, Min, Prefetch
from registration.models import Activity, Operation, RegulatedProduct
from registration.models.contact import Contact
from registration.service.data_access_service.facility_service import (
    FacilityDataAccessService,
)
from registration.service.operation_designated_operator_timeline_service import (
    OperationDesignatedOperatorTimelineService,
)
from registration.service.operation_service import OperationService
from reporting.models import (
    FacilityReport,
    ReportActivity,
    ReportNonAttributableEmissions,
    ReportOperationRepresentative,
    ReportVersion,
)
from reporting.models.report import Report
from reporting.models.report_operation import ReportOperation
from reporting.models.report_product import ReportProduct
from reporting.models.report_product_emission_allocation import (
    ReportProductEmissionAllocation,
)
from reporting.models.report_raw_activity_data import ReportRawActivityData
from reporting.service.report_product_service import ReportProductService
from reporting.service.reporting_year_service import ReportingYearService
from reporting.utils import CONTACT_HAS_COMPLETE_ADDRESS
from rls.utils.manager import RlsManager


@dataclass
class ReportVersionData:
    reason_for_change: str


class ReportVersionService:
    @staticmethod
    @transaction.atomic
    def create_report_version(
        report: Report,
        report_type: str = "Annual Report",
        registration_purpose: str | None = None,
    ) -> ReportVersion:
        # Creating draft version
        report_version = ReportVersion.objects.create(
            report=report, report_type=report_type
        )
        # Pre-populating data to the draft version
        operation = report.operation
        operator = report.operator
        effective_registration_purpose = (
            registration_purpose
            or operation.registration_purpose
            or Operation.Purposes.OBPS_REGULATED_OPERATION
        )
        if (
            effective_registration_purpose == Operation.Purposes.OPTED_IN_OPERATION
            and operation.opted_in_operation
        ):
            operation_opted_out_final_reporting_year = (
                operation.opted_in_operation.final_reporting_year_id
            )
        else:
            operation_opted_out_final_reporting_year = None

        report_operation = ReportOperation.objects.create(
            operator_legal_name=operator.legal_name,
            operator_trade_name=operator.trade_name,
            operation_name=operation.name,
            operation_type=operation.type,
            operation_bcghgid=operation.bcghg_id.id if operation.bcghg_id else None,
            bc_obps_regulated_operation_id=(
                operation.bc_obps_regulated_operation.id
                if operation.bc_obps_regulated_operation
                else ""
            ),
            report_version=report_version,
            registration_purpose=effective_registration_purpose,
            operation_opted_out_final_reporting_year=operation_opted_out_final_reporting_year,
            naics_code=operation.naics_code,
        )

        # Special handling for report where the operation has been transferred
        timeline = OperationDesignatedOperatorTimelineService.get_operation_designated_operator_for_reporting_year(
            operation_id=report.operation.id, reporting_year=report.reporting_year_id
        )
        use_transferred_operation_handling = (
            timeline.has_been_transferred if timeline is not None else False
        )

        # All operator contacts are selectable; the operation's assigned representatives are pre-selected
        # (none are pre-selected for transferred operations)
        operation_contact_ids = (
            set()
            if use_transferred_operation_handling
            else set(operation.contacts.values_list("id", flat=True))
        )
        for contact in Contact.objects.filter(
            CONTACT_HAS_COMPLETE_ADDRESS, operator=operator
        ):
            ReportOperationRepresentative.objects.create(
                report_version=report_version,
                representative_name=contact.get_full_name(),
                selected_for_report=contact.id in operation_contact_ids,
            )
        report_operation.activities.add(*list(operation.activities.all()))
        report_operation.regulated_products.add(
            *OperationService.get_valid_operation_regulated_products(
                operation, report.reporting_year.reporting_year
            )
        )

        facilities = FacilityDataAccessService.get_current_facilities_by_operation(
            operation
        )

        for f in facilities:
            facility_report = FacilityReport.objects.create(
                facility=f,
                facility_name=f.name,
                facility_type=f.type,
                facility_bcghgid=f.bcghg_id.id if f.bcghg_id else None,
                report_version=report_version,
                is_completed=False,
            )
            facility_report.activities.add(*list(operation.activities.all()))
            ReportProductService.update_empty_records_for_unregulated_products(
                report_version.id, [facility_report.id]
            )

        return report_version

    @staticmethod
    @transaction.atomic
    def save_report_version(
        report_version_id: int, data: ReportVersionData
    ) -> ReportVersion:
        """
        Updates the given ReportVersion reason_for_change

        Args:
            report_version_id: the ID of the ReportVersion to update
            data:  a ReportVersionData instance carrying the reason

        Returns:
            The updated ReportVersion instance.
        """
        # Load the version
        report_version = ReportVersion.objects.select_for_update().get(
            id=report_version_id
        )

        # Set and save the reason for change
        report_version.reason_for_change = data.reason_for_change
        report_version.save(update_fields=["reason_for_change"])

        return report_version

    @staticmethod
    @transaction.atomic()
    def delete_report_version(report_version_id: int) -> bool:
        """
        Deletes report version with the given report_version_id
        If this was the only version of a past-year report (a draft that was never submitted), the report is also deleted,
        so the operation can be reported on again from the Previous Reporting Years grid.
        Returns True if deletion is successful, False otherwise.
        """
        report_id = (
            ReportVersion.objects.filter(id=report_version_id)
            .values_list("report_id", flat=True)
            .first()
        )
        deleted, _ = ReportVersion.objects.filter(id=report_version_id).delete()
        if (
            report_id is not None
            and not ReportVersion.objects.filter(report_id=report_id).exists()
        ):
            with RlsManager.bypass_rls():
                Report.objects.filter(id=report_id).exclude(
                    reporting_year_id=ReportingYearService.get_current_reporting_year().reporting_year
                ).delete()
        return deleted > 0

    @staticmethod
    @transaction.atomic
    def change_report_version_type(
        report_version_id: int, new_report_type: str
    ) -> ReportVersion:
        report_version = ReportVersion.objects.get(id=report_version_id)
        if report_version.report_type == new_report_type:
            return report_version

        report_version.delete()
        new_report_version = ReportVersionService.create_report_version(
            report_version.report, new_report_type
        )

        return new_report_version

    @staticmethod
    def is_initial_report_version(version_id: int) -> bool:
        """
        Checks if this report version is the initial report version by determining
        whether the given ReportVersion is the earliest version for the report

        Args:
            version_id: The unique identifier of the report version.

        Returns:
            True if the version is the earliest version for the report else returns False.
        """

        is_initial_report_version: bool = (
            ReportVersion.objects.filter(
                id=version_id,
            )
            .annotate(min_report_version=Min("report__report_versions__id"))
            .filter(id=F("min_report_version"))
            .exists()
        )

        # Return whether this is the first report version
        return is_initial_report_version

    @staticmethod
    def fetch_full_report_version(
        version_id: int, prefetch_full_facility_report: bool
    ) -> ReportVersion:
        """
        Fetch a ReportVersion with related data for serialization.

        Args:
            version_id (int): ID of the ReportVersion to fetch.
            prefetch_full_facility_report (bool):
                - True: Fetch full facility_reports data, including activity records.
                - False: Fetch minimal facility_reports data (only facility ID and name).

        Returns:
            ReportVersion: The ReportVersion with selected related objects prefetched.
        """
        # Build prefetches
        prefetches: list[str | Prefetch[Any, Any, Any]] = [
            "report__report_versions",
            "report_electricity_import_data",
            "report_new_entrant",
            "report_compliance_summary",
            Prefetch(
                "facility_reports__reportnonattributableemissions_records",
                queryset=ReportNonAttributableEmissions.objects.select_related(
                    "emission_category"
                ),
            ),
            "facility_reports__reportnonattributableemissions_records__gas_type",
            Prefetch(
                "facility_reports__report_products",
                queryset=ReportProduct.objects.select_related("product"),
            ),
            Prefetch(
                "facility_reports__report_products__reportproductemissionallocation_records",
                queryset=ReportProductEmissionAllocation.objects.select_related(
                    "emission_category"
                ),
            ),
            "report_operation__report_version__report_operation_representatives",
            Prefetch(
                "report_operation__activities",
                queryset=Activity.objects.order_by("weight", "name"),
            ),
            Prefetch(
                "report_operation__regulated_products",
                queryset=RegulatedProduct.objects.order_by("name"),
            ),
            "facility_reports",
            Prefetch(
                "facility_reports__reportactivity_records",
                queryset=ReportActivity.objects.select_related(
                    "activity", "activity_base_schema"
                ),
            ),
            "facility_reports__reportactivity_records__reportsourcetype_records",
            "facility_reports__reportactivity_records__reportsourcetype_records__reportemission_records",
            "facility_reports__reportactivity_records__reportsourcetype_records__reportemission_records__emission_categories",
            "facility_reports__reportemissionallocation_records",
            Prefetch(
                "facility_reports__reportemissionallocation_records__reportproductemissionallocation_records",
                queryset=ReportProductEmissionAllocation.objects.select_related(
                    "emission_category"
                ),
            ),
            Prefetch(
                "facility_reports__reportrawactivitydata_records",
                queryset=ReportRawActivityData.objects.select_related("activity"),
            ),
        ]
        report_version: ReportVersion = (
            ReportVersion.objects.select_related(
                "report",
                "report_operation",
                "report_operation__report_version",
                "report_operation__naics_code",
                "report_verification",
                "report_additional_data",
                "report_person_responsible",
            )
            .prefetch_related(*prefetches)
            .get(id=version_id)
        )
        return report_version
