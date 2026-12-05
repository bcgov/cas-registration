from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import UUID

from django.db.models import Q
from django.utils import timezone
from registration.models import OperationDesignatedOperatorTimeline
from registration.models.operation import Operation
from registration.models.operator import Operator


@dataclass
class OperationDesignatedOperatorTimelinePlus:
    operation: Operation
    operator: Operator
    start_date: datetime | None
    end_date: datetime | None

    @property
    def has_been_transferred(self) -> bool:
        return (
            self.end_date is not None and self.end_date.date() <= timezone.now().date()
        )


class OperationDesignatedOperatorTimelineService:
    @staticmethod
    def get_reporting_year_end(reporting_year: int) -> datetime:
        """
        Dec 31 (00:00 UTC) of the reporting year: the operator designated at this moment reports for the year.
        Mirrors the erc.report RLS policy, which compares timeline dates to '<reporting_year>-12-31'::date.
        """
        return datetime(reporting_year, 12, 31, tzinfo=UTC)

    @classmethod
    def get_current_timeline(
        cls, operator_id: UUID, operation_id: UUID
    ) -> OperationDesignatedOperatorTimeline | None:
        return OperationDesignatedOperatorTimeline.objects.filter(
            operator_id=operator_id, operation_id=operation_id, end_date__isnull=True
        ).first()

    @classmethod
    def set_timeline_end_date(
        cls,
        timeline: OperationDesignatedOperatorTimeline,
        end_date: datetime,
    ) -> OperationDesignatedOperatorTimeline:
        timeline.end_date = end_date
        timeline.save(update_fields=["end_date"])
        return timeline

    @classmethod
    def get_operation_designated_operator_for_reporting_year(
        cls, operation_id: UUID, reporting_year: int
    ) -> OperationDesignatedOperatorTimelinePlus | None:
        """
        Retrieves the OperationDesignatedOperatorTimeline record for a specific operation and reporting year,
        with an annotated boolean field 'has_been_transferred'.
        """

        try:
            reporting_year_end = cls.get_reporting_year_end(reporting_year)
            timeline = OperationDesignatedOperatorTimeline.objects.get(
                Q(end_date__gte=reporting_year_end) | Q(end_date__isnull=True),
                start_date__lte=reporting_year_end,
                operation_id=operation_id,
            )
        except OperationDesignatedOperatorTimeline.DoesNotExist:
            return None

        return OperationDesignatedOperatorTimelinePlus(
            operation=timeline.operation,
            operator=timeline.operator,
            start_date=timeline.start_date,
            end_date=timeline.end_date,
        )
