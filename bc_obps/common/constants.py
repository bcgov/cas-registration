# API Base
BASE_ENDPOINT = "/api/common/"

# API Tags
TAG_DASHBOARD_TILES = ["Common V1 Dashboard Tiles"]

# Used to exclude audit fields from the schema
AUDIT_FIELDS = [
    "created_at",
    "created_by",
    "updated_at",
    "updated_by",
    "archived_at",
    "archived_by",
]

PERMISSION_CONFIGS_CACHE_KEY = "permission_configs"

# Errors
UNAUTHORIZED_MESSAGE = "Unauthorized."
