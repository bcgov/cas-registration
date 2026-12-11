import json
from time import perf_counter
from uuid import UUID

from common.service.error_service.custom_codes_4xx import custom_codes_4xx
from django.db import connection
from django.http import HttpRequest
from django.test.utils import CaptureQueriesContext
from reporting.constants import EMISSIONS_REPORT_TAGS
from reporting.models.facility_report import FacilityReport
from reporting.schema.generic import Message
from reporting.service.report_version_service import ReportVersionService
from reporting.service.review_changes_service.changes_detection import (
    changes_hash,
    compare_report_versions,
)
from reporting.service.review_changes_service.report_review_changes_service import (
    ReportReviewChangesService,
)

from ..models import ReportVersion
from ..schema.report_final_review import ReviewChangesVersionSchema
from .permissions import approved_industry_user_report_version_composite_auth
from .router import router


@router.get(
    "/report-version/{version_id}/show-diff",
    response={200: dict, custom_codes_4xx: Message},
    tags=EMISSIONS_REPORT_TAGS,
    description="Determines if the report should show a diff for the given report version.",
)
def get_report_should_show_diff(
    request: HttpRequest, version_id: int
) -> tuple[int, dict]:
    """
    Determines if the report should show a diff for the given report version.
    """
    current_version = ReportVersion.objects.get(id=version_id)
    previous_version_id = (
        ReportVersion.objects.filter(
            report_id=current_version.report_id, id__lt=current_version.id
        )
        .order_by("-id")
        .values_list("id", flat=True)
        .first()
    )

    if not previous_version_id:
        return 200, {"no": "previous version found"}

    start = perf_counter()
    with CaptureQueriesContext(connection) as ctx:
        changed_facility_reports = compare_report_versions(
            current_version.id, previous_version_id
        )
    end = perf_counter()

    changed_facility_reports["timer"] = f"{end - start:.4f} seconds"
    changed_facility_reports["query_count"] = str(len(ctx.captured_queries))

    return 200, changed_facility_reports


@router.get(
    "/report-version/{version_id}/diff-data",
    response={200: dict, custom_codes_4xx: Message},
    tags=EMISSIONS_REPORT_TAGS,
    description="Fetch serialized data for the given report version and its latest previous version for the same report_id.",
    auth=approved_industry_user_report_version_composite_auth,
)
def get_report_version_diff_data(
    request: HttpRequest, version_id: int
) -> tuple[int, dict]:
    """
    Returns the diff data between the given report version and the latest previous version for the same report_id.
    The compare_version_id parameter is removed; this endpoint only compares with the latest previous version.
    """
    current_version = ReportVersionService.fetch_full_report_version(
        version_id, prefetch_full_facility_report=True
    )

    previous_version_id = (
        ReportVersion.objects.filter(
            report_id=current_version.report_id, id__lt=current_version.id
        )
        .order_by("-id")
        .values_list("id", flat=True)
        .first()
    )

    if not previous_version_id:
        return 200, {
            "message": "No previous report version found for the given report_id."
        }

    previous_version = ReportVersionService.fetch_full_report_version(
        previous_version_id, prefetch_full_facility_report=True
    )
    current_data = ReviewChangesVersionSchema.from_orm(current_version).dict()
    previous_data = ReviewChangesVersionSchema.from_orm(previous_version).dict()

    changed = ReportReviewChangesService.get_report_version_diff_changes(
        previous_data, current_data
    )

    return 200, {"changed": changed}
