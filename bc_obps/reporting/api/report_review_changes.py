from pprint import pprint

from common.exceptions import UserError
from common.service.error_service.custom_codes_4xx import custom_codes_4xx
from django.db import connection
from django.http import HttpRequest
from django.test.utils import CaptureQueriesContext
from reporting.constants import EMISSIONS_REPORT_TAGS
from reporting.schema.generic import Message
from reporting.schema.report_review_changes import DiffDataSchema
from reporting.service.report_version_service import ReportVersionService
from reporting.service.review_changes_service.changes_detection import (
    compare_report_version_facility_hashes,
)
from reporting.service.review_changes_service.report_review_changes_service import (
    MAX_DISPLAYED_CHANGED_FACILITY_REPORTS,
    ReportReviewChangesService,
)

from ..models import ReportVersion
from ..schema.report_final_review import ReviewChangesVersionSchema
from .permissions import approved_industry_user_report_version_composite_auth
from .router import router


@router.get(
    "/report-version/{version_id}/diff-data",
    response={200: DiffDataSchema, custom_codes_4xx: Message},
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
        raise UserError("No previous report version found for the given report_id.")

    changed_facility_count = len(
        compare_report_version_facility_hashes(current_version.id, previous_version_id)
    )

    if changed_facility_count > MAX_DISPLAYED_CHANGED_FACILITY_REPORTS:
        return 200, {
            "changed_facility_count": changed_facility_count,
            "facility_changes_exceed_limit": True,
        }

    previous_version = ReportVersionService.fetch_full_report_version(
        previous_version_id, prefetch_full_facility_report=True
    )

    with CaptureQueriesContext(connection) as ctx:
        current_data = ReviewChangesVersionSchema.from_orm(current_version).dict()
        pprint(ctx.captured_queries, indent=2)
        print("~~~~~~~~ {}", len(ctx.captured_queries))

    previous_data = ReviewChangesVersionSchema.from_orm(previous_version).dict()

    d = ReportReviewChangesService.get_report_version_diff_summary(
        previous_data, current_data
    )

    return 200, d
