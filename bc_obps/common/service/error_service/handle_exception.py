import logging
import os
import traceback
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, ClassVar

from common.constants import UNAUTHORIZED_MESSAGE
from common.exceptions import UnauthorizedError, UserError
from compliance.service.bc_carbon_registry.exceptions import BCCarbonRegistryError
from compliance.service.exceptions import ComplianceInvoiceError
from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist, ValidationError
from django.db.utils import DatabaseError, InternalError, ProgrammingError
from django.http import HttpRequest
from ninja.responses import Response
from registration.utils import generate_useful_error
from reporting.service.exceptions import ReportValidationException
from reporting.service.report_validation.report_validation_error import (
    ReportValidationErrorKey,
    Severity,
)
from sentry_sdk import capture_exception, set_tag, set_user

logger = logging.getLogger(__name__)


@dataclass
class ExceptionResponse:
    message: str | Callable[[Any], str | None] | None
    status: int
    sentry_tag: str | None = None
    payload_builder: Callable[[Any], dict[str, Any]] | None = None
    key: str = "generic_error"


class ExceptionHandler:
    EXCEPTION_MAP: ClassVar[
        dict[tuple[type[BaseException], ...], ExceptionResponse]
    ] = {
        (BCCarbonRegistryError,): ExceptionResponse(
            "The system cannot connect to the external application. Please try again later. If the problem persists, contact GHGRegulator@gov.bc.ca for help.",
            400,
            "bccr_error",
        ),
        (ComplianceInvoiceError,): ExceptionResponse(
            "An unexpected error occurred while generating your compliance invoice. Please try again, or contact support if the problem persists.",
            400,
            "compliance_invoice_error",
        ),
        # `user_error` is listed in the frontend's NON_REPORTABLE_ERROR_KEYS, so these
        # are shown to the user without being reported to Sentry
        (UserError,): ExceptionResponse(lambda exc: str(exc), 400, key="user_error"),
        (ObjectDoesNotExist,): ExceptionResponse("Not Found", 404),
        (ValidationError,): ExceptionResponse(
            lambda exc: generate_useful_error(exc), 422
        ),
        (PermissionError,): ExceptionResponse(
            "Permission denied.",
            403,
            key="permission_denied",
        ),
        (InternalError, ProgrammingError, DatabaseError): ExceptionResponse(
            "Internal Server Error.",
            500,
            "internal_server_error",
            key="internal_server_error",
        ),
        (ReportValidationException,): ExceptionResponse(
            None,
            422,
            payload_builder=lambda exc: {
                "errors": [
                    {
                        "key": (
                            e.key.value
                            if isinstance(e.key, ReportValidationErrorKey)
                            else e.key
                        ),  # This could be the actual error key, supporting static or dynamic keys
                        "error": {  # and then there could be a 'type' field, which would be consumed by the frontend to determine how to display the error
                            "severity": e.severity.value
                            if hasattr(e, "severity")
                            else "error",
                            "message": e.message,
                            **(
                                {
                                    "context": e.context.model_dump(
                                        by_alias=True, exclude_none=True
                                    )
                                }
                                if e.context
                                else {}
                            ),
                        },
                    }
                    for k, e in exc.errors.items()
                ]
            },
        ),
    }

    @staticmethod
    def debug_log_exception() -> None:
        """Log exception traceback in debug mode."""
        if not settings.DEBUG and os.environ.get("PYTEST_VERSION") is None:
            return
        print("-" * 48 + "ERROR START" + "-" * 48)
        print(traceback.format_exc())
        print("-" * 48 + "ERROR END" + "-" * 48)

    @staticmethod
    def set_user_context(request: HttpRequest) -> None:
        """Set user context in Sentry from the request."""
        if not settings.ENABLE_SENTRY:
            return

        # Check if current_user is set by middleware
        if hasattr(request, "current_user") and request.current_user:
            user = request.current_user
            set_user(
                {
                    "id": str(user.user_guid),
                }
            )
        else:
            # Clear user context if no user is available
            set_user(None)

    @staticmethod
    def capture_sentry_exception(
        exc: Any, tag: str | None = None, request: HttpRequest | None = None
    ) -> str | None:
        """Capture exception in Sentry."""
        if not settings.ENABLE_SENTRY:
            return None

        # Set user context if request is available
        if request:
            ExceptionHandler.set_user_context(request)

        if tag:
            set_tag(tag, True)

        event_id = capture_exception(exc)

        return event_id

    @classmethod
    def get_response_body(
        cls, exc: BaseException, response_config: ExceptionResponse
    ) -> dict[str, Any]:
        """Generate response body based on exception and config."""
        if response_config.payload_builder:
            return response_config.payload_builder(exc)

        message = response_config.message
        if callable(message):
            message = message(exc)
        return {"message": message}

    @staticmethod
    def build_error_response_body(
        message: str, key: str = "generic_error"
    ) -> dict[str, Any]:
        return {
            "message": message,
            "errors": [
                {
                    "key": key,
                    "error": {
                        "severity": Severity.ERROR.value,
                        "message": message,
                    },
                }
            ],
        }

    @classmethod
    def handle_mapped_exception(
        cls,
        request: HttpRequest,
        exc: BaseException,
        response_config: ExceptionResponse,
    ) -> Response:
        body = cls.get_response_body(exc, response_config)
        # Handle Sentry for specific cases
        if response_config.sentry_tag:
            event_id = cls.capture_sentry_exception(
                exc, response_config.sentry_tag, request
            )
            if event_id:
                body["message"] += f" Reference ID: {event_id}"
                logger.critical(body["message"], exc_info=exc)

        if response_config.payload_builder:
            return Response(body, status=response_config.status)

        return Response(
            cls.build_error_response_body(
                body["message"],
                key=response_config.key,
            ),
            status=response_config.status,
        )

    @classmethod
    def handle(
        cls, request: HttpRequest, exc: BaseException | type[BaseException]
    ) -> Response:
        """Handle exceptions and return appropriate API response."""
        cls.debug_log_exception()

        # Handle unauthorized access
        if isinstance(exc, UnauthorizedError) or (
            exc.args and exc.args[0] == UNAUTHORIZED_MESSAGE
        ):
            return Response(
                cls.build_error_response_body(UNAUTHORIZED_MESSAGE),
                status=401,
            )

        # Check mapped exceptions
        for exc_types, response_config in cls.EXCEPTION_MAP.items():
            if isinstance(exc, exc_types):
                return cls.handle_mapped_exception(request, exc, response_config)

        # Default: unexpected error
        event_id = cls.capture_sentry_exception(exc, "unexpected_error", request)
        if event_id:
            logger.critical(
                f"Unexpected error. Sentry Reference ID: {event_id}",
                exc_info=exc if isinstance(exc, BaseException) else None,
            )

        message = (
            "An internal server error has occurred. Please contact ghgregulator@gov.bc.ca for help"
            + (f" and include the reference code: {event_id}" if event_id else ".")
        )

        return Response(
            cls.build_error_response_body(message),
            status=500,
        )


def handle_exception(
    request: HttpRequest, exc: BaseException | type[BaseException]
) -> Response:
    """Global exception handler for Django Ninja API."""
    return ExceptionHandler.handle(request, exc)
