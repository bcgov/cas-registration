from common.constants import UNAUTHORIZED_MESSAGE


class UserError(Exception):
    """
    Base class for user-related errors.
    These errors are typically used when we want to provide feedback to the user
    """


class InternalSystemError(Exception):
    """
    Base class for obps system-related errors.
    These errors are typically used for unexpected conditions that indicate a problem in either
    unforeseen manipulation of the system, or a bug in the code.
    """


class UnauthorizedError(Exception):
    """
    Raised when the current user is not allowed to access a resource.
    The global exception handler turns it into a 401 response.
    """

    def __init__(self, message: str = UNAUTHORIZED_MESSAGE) -> None:
        super().__init__(message)
