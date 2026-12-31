from ninja import Schema


class DiffDataSchema(Schema):
    changed: list[dict] | None = None
    facility_changes_exceed_limit: bool
