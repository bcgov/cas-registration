from typing import Literal
from uuid import UUID

from common.api.utils import get_current_user_guid
from common.service.error_service.custom_codes_4xx import custom_codes_4xx
from django.http import HttpRequest
from ninja.types import DictStrAny
from registration.api.router import router
from registration.constants import USER_TAGS
from registration.models import AppRole
from registration.schema import Message, UserAppRoleOut
from registration.service.data_access_service.user_service import UserDataAccessService


@router.get(
    "/user/user-app-role",
    response={200: UserAppRoleOut, custom_codes_4xx: Message},
    tags=USER_TAGS,
    description="""Retrieves the application role of the current user.
    The endpoint uses the user's GUID to look up and return their associated application role.""",
)
def get_user_role(
    request: HttpRequest,
) -> tuple[Literal[200], AppRole | DictStrAny]:
    """
    Retrieves the application role of the current user by looking up their GUID.
    Returns the user's app role if the user exists in our database,
    otherwise returns a dictionary with role_name set to None.
    This approach avoids errors for new or unknown users and delegates handling to the frontend.
    """
    if request.current_user is not None:  # type: ignore[attr-defined]
        user_guid: UUID = get_current_user_guid(request)
        return 200, UserDataAccessService.get_app_role(user_guid)
    return 200, {"role_name": None}
