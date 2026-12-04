from ninja import Schema

"""
Generic schema for standard typed payload
"""


class ReportingResponseSchema[TPayload: Schema](Schema):
    payload: TPayload


"""
Generic schemas for paginated typed payload
"""


class Paginated[TPayload: Schema](Schema):
    items: list[TPayload]
    count: int


class PaginatedReportingResponseSchema[TPayload: Schema](Schema):
    payload: Paginated[TPayload]
