from dataclasses import dataclass
from typing import Any, cast
from uuid import UUID

from django.db import transaction
from django.db.models import F, QuerySet
from ninja import Query
from registration.models import Activity, Facility
from registration.service.activity_service import ActivityService
from reporting.models import (
    ReportActivity,
    ReportEmission,
    ReportProduct,
    ReportProductEmissionAllocation,
)
from reporting.models.facility_report import FacilityReport
from reporting.models.report_operation import ReportOperation
from reporting.models.report_raw_activity_data import ReportRawActivityData
from reporting.schema.facility_report import (
    FacilityReportFilterSchema,
    FacilityReportListInSchema,
)
from reporting.service.sync_validation_service import SyncValidationService


@dataclass
class FacilityReportData:
    facility_name: str
    facility_type: str
    facility_activities: list[dict[str, Any]]
    other_activities: list[dict[str, Any]]
    report_version_id: int
    is_completed: bool
    regulated_products: list[int] | None
    facility_bcghgid: str | None = None


class SaveFacilityReportData:
    def __init__(
        self,
        facility_name: str,
        facility_type: str,
        activities: list[int],
        regulated_products: list[int] | None,
        facility_bcghgid: str | None = None,
    ):
        self.facility_name = facility_name
        self.facility_type = facility_type
        self.facility_bcghgid = facility_bcghgid
        self.activities = activities
        self.regulated_products = regulated_products


class FacilityReportService:
    @classmethod
    def _build_facility_report_data(
        cls, facility_report: FacilityReport, report_version_id: int
    ) -> FacilityReportData:
        report_operation = ReportOperation.objects.filter(
            report_version_id=report_version_id
        ).first()

        all_activities = ActivityService.get_all_activities()
        operation_activity_ids = (
            set(report_operation.activities.values_list("id", flat=True))
            if report_operation
            else set()
        )
        operation_activities = [
            activity
            for activity in all_activities
            if activity["id"] in operation_activity_ids
        ]
        other_activities = [
            activity
            for activity in all_activities
            if activity["id"] not in operation_activity_ids
        ]

        return FacilityReportData(
            facility_name=facility_report.facility_name,
            facility_type=facility_report.facility_type,
            facility_activities=operation_activities,
            other_activities=other_activities,
            report_version_id=report_version_id,
            is_completed=facility_report.is_completed,
            regulated_products=list(
                ReportProduct.objects.filter(
                    facility_report_id=facility_report.id
                ).values_list("product_id", flat=True)
            ),
            facility_bcghgid=facility_report.facility_bcghgid,
        )

    @classmethod
    def get_facility_report_by_version_and_id(
        cls, report_version_id: int, facility_id: UUID
    ) -> FacilityReport:
        facility_report = FacilityReport.objects.annotate(
            operation_id=F("report_version__report__operation_id")
        ).get(report_version_id=report_version_id, facility_id=facility_id)

        facility_report.is_sync_allowed = (  # type: ignore[attr-defined]
            SyncValidationService.is_facility_sync_allowed(
                report_version_id, facility_id
            )
        )

        facility_report_data = cls._build_facility_report_data(
            facility_report, report_version_id
        )

        for field_name in ("facility_activities", "other_activities"):
            setattr(
                facility_report, field_name, getattr(facility_report_data, field_name)
            )

        facility_report.reported_activity_ids = list(  # type: ignore[attr-defined]
            cls.get_reported_activities(report_version_id)
            .filter(facility_report_id=facility_report.id)
            .values_list("activity_id", flat=True)
            .distinct()
            .order_by("activity_id")
        )

        return facility_report

    @classmethod
    def get_reported_activities(
        cls, report_version_id: int
    ) -> QuerySet[ReportActivity]:
        """
        Returns ReportActivity records (activities with reported data) for a report version.
        """
        return ReportActivity.objects.filter(report_version_id=report_version_id)

    @classmethod
    def get_facility_report_by_version_id(cls, report_version_id: int) -> UUID | None:
        return (
            FacilityReport.objects.filter(report_version__id=report_version_id)
            .values_list("facility_id", flat=True)
            .first()
        )

    @classmethod
    def get_activity_ids_for_facility(
        cls, version_id: int, facility_id: UUID
    ) -> list[int]:
        facility_report = FacilityReport.objects.get(
            report_version_id=version_id, facility_id=facility_id
        )
        return list(facility_report.activities.values_list("id", flat=True))

    @classmethod
    def add_activities_to_facility_report(
        cls, facility_report: FacilityReport, activities: list[int]
    ) -> None:
        """
        Add activities to a facility report without removing or duplicating existing ones.
        """
        facility_report.activities.add(*Activity.objects.filter(id__in=activities))

    @classmethod
    def set_activities_for_facility_report(
        cls, facility_report: FacilityReport, activities: list[int]
    ) -> bool:
        """
        Sets the facility report's activities and deletes the reported data of removed activities.
        Returns True if reported activity data was deleted.
        """
        facility_report.activities.set(Activity.objects.filter(id__in=activities))
        report_activities_to_prune = ReportActivity.objects.filter(
            facility_report_id=facility_report.id
        ).exclude(activity_id__in=activities)

        if report_activities_to_prune:
            # Emission categories of the removed activities' emissions, identified before the cascade deletes those emissions
            affected_emission_category_ids = set(
                ReportEmission.objects.filter(
                    report_source_type__report_activity__in=report_activities_to_prune
                ).values_list("emission_categories__id", flat=True)
            ) - {None}
            # If activities are removed from a facility_report, then the corresponding report_activity data must be delete-cascaded
            report_activities_to_prune.delete()
            # The totals of the removed emissions' categories change, so only those categories' product allocations must be deleted & re-allocated by the user
            ReportProductEmissionAllocation.objects.filter(
                report_emission_allocation__facility_report_id=facility_report.id,
                emission_category_id__in=affected_emission_category_ids,
            ).delete()
            # If activities are removed from a facility_report, then the corresponding raw activity data must be delete-cascaded
            ReportRawActivityData.objects.filter(
                facility_report_id=facility_report.id
            ).exclude(activity_id__in=activities).delete()
            return True

        return False

    @classmethod
    def prune_report_product_data_for_facility_report(
        cls, facility_report: FacilityReport, regulated_products: list[int]
    ) -> None:
        report_products_to_prune = ReportProduct.objects.filter(
            facility_report_id=facility_report.id
        ).exclude(product_id__in=regulated_products)

        if report_products_to_prune:
            report_product_ids = report_products_to_prune.values_list("id", flat=True)
            # If regulated_products are removed from a report_operation, then the corresponding report_product data must be deleted
            ReportProduct.objects.filter(facility_report_id=facility_report.id).exclude(
                product_id__in=regulated_products
            ).delete()
            # If regulated_products are removed from a report_operation, then the allocation of emissions to those products must be deleted & re-allocated by the user
            ReportProductEmissionAllocation.objects.filter(
                report_emission_allocation__facility_report_id=facility_report.id,
                report_product_id__in=report_product_ids,
            ).delete()

    @classmethod
    @transaction.atomic()
    def save_facility_report(
        cls, report_version_id: int, facility_id: UUID, data: Any
    ) -> FacilityReport:
        """
        Update a facility report and its related activities.

        Args:
            report_version_id (int): The ID of the report version.
            facility_id (int): The ID of the facility.
            data (SaveFacilityReportData): The input data for the facility report.

        Returns:
            FacilityReport: The updated or created FacilityReport instance.
        """

        # Update FacilityReport instance
        facility_report = FacilityReport.objects.get(
            report_version_id=report_version_id, facility_id=facility_id
        )
        facility_report.facility_name = data.facility_name.strip()
        facility_report.facility_type = data.facility_type.strip()
        # Update ManyToMany fields (activities, report_products)
        if hasattr(data, "activities"):
            has_removed_reported_activity_data = cls.set_activities_for_facility_report(
                facility_report=facility_report, activities=data.activities
            )
            # A facility that lost reported activity data may need to re-allocate its emissions, so it is no longer complete
            if has_removed_reported_activity_data:
                facility_report.is_completed = False
        if hasattr(data, "regulated_products"):
            cls.prune_report_product_data_for_facility_report(
                facility_report=facility_report,
                regulated_products=data.regulated_products,
            )

        # Save the updated FacilityReport instance
        facility_report.save()

        return facility_report

    @classmethod
    def get_facility_report_list(
        cls,
        version_id: int,
        sort_field: str | None,
        sort_order: str | None,
        filters: FacilityReportFilterSchema = Query(...),
    ) -> QuerySet[FacilityReport]:
        sort_direction = "-" if sort_order == "desc" else ""
        sort_by = f"{sort_direction}{sort_field}"

        facilities = FacilityReport.objects.filter(report_version_id=version_id)

        queryset = (
            filters.filter(facilities)
            .order_by(sort_by)
            .values(
                "id", "facility_name", "facility_id", "facility_bcghgid", "is_completed"
            )
            .distinct()
        )

        return cast(QuerySet[FacilityReport], queryset)

    @classmethod
    @transaction.atomic
    def save_facility_report_list(
        cls, version_id: int, data: list[FacilityReportListInSchema]
    ) -> None:
        for facility_data in data:
            facility_id = facility_data.facility
            is_completed = facility_data.is_completed

            # Update the facility report
            FacilityReport.objects.filter(
                report_version_id=version_id, facility_id=facility_id
            ).update(is_completed=is_completed)

    @classmethod
    @transaction.atomic()
    def update_facility_report(
        cls, version_id: int, facility_id: UUID
    ) -> FacilityReport:
        facility = Facility.objects.get(id=facility_id)
        facility_report = FacilityReport.objects.get(
            report_version_id=version_id, facility_id=facility_id
        )

        facility_report.facility_name = facility.name
        facility_report.facility_type = facility.type
        facility_report.facility_bcghgid = (
            str(facility.bcghg_id.id) if facility.bcghg_id else None
        )

        facility_report.save()

        return facility_report
