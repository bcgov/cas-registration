from ninja import Schema


class DiffDataSchema(Schema):
    changed: list[dict] | None = None
    changed_facility_count: int
    facility_changes_exceed_limit: bool
