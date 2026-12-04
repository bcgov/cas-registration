from django.conf import settings
from django.core.cache import cache
from django.core.management import call_command
from django.http import HttpRequest, HttpResponse
from registration.api.router import router
from registration.constants import MISC_TAGS
from rls.utils.manager import RlsManager


# testing endpoint
@router.get(
    "/test-setup",
    tags=MISC_TAGS,
    description="""Sets up the test environment by either truncating data tables or loading fixtures based on the specified workflow.
    This endpoint is only available in the local/CI environments.""",
)
def setup(
    request: HttpRequest,
    workflow: str | None = None,
    truncate_only: bool = False,
    load_only: bool = False,
) -> HttpResponse:
    if settings.CI == "true" or settings.ENVIRONMENT == "local":
        cache.clear()  # clear cache to avoid stale data (specifically for the current_user_middleware.py middleware)
        TEST_SETUP_COMPLETE_MESSAGE = "Test setup complete."
        try:
            with RlsManager.bypass_rls():
                if truncate_only:  # only truncate the tables
                    call_command("truncate_dev_data_tables")
                    return HttpResponse(TEST_SETUP_COMPLETE_MESSAGE, status=200)
                if load_only:  # only load the data
                    call_command("load_fixtures", workflow)
                    return HttpResponse(TEST_SETUP_COMPLETE_MESSAGE, status=200)
                call_command("truncate_dev_data_tables")
                call_command("load_fixtures", workflow)
                call_command("load_reporting_fixtures", workflow)
                call_command("load_compliance_fixtures", workflow)
                return HttpResponse(TEST_SETUP_COMPLETE_MESSAGE, status=200)
        except Exception as e:  # noqa: BLE001 - local/CI-only endpoint: return any setup failure as a 500
            return HttpResponse(f"Test setup failed. Reason:{e}", status=500)
    else:
        return HttpResponse(
            "This endpoint only exists in the local/CI environments.", status=404
        )
