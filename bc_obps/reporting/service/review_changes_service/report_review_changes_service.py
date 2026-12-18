from typing import Any

from deepdiff import DeepDiff
from deepdiff.helper import NotPresent
from reporting.models import ReportingField

from .diff_helpers import (
    _CHANGE_TYPE_MAP,
    _DIFF_KWARGS,
    detect_renames,
    diff_sections,
    fix_facility_uuid_in_path,
)

FACILITY_REPORTS_PATH_ROOT = "root['facility_reports']"
MAX_DISPLAYED_CHANGED_FACILITY_REPORTS = 20

NOISY_DIFF_KEYS = {
    "report_version",
    "is_supplementary_report",
    "is_latest_submitted",
    "status",
}


def _remove_noisy_diff_keys(value: Any) -> Any:
    if isinstance(value, dict):
        return {
            key: _remove_noisy_diff_keys(child_value)
            for key, child_value in value.items()
            if key not in NOISY_DIFF_KEYS
        }

    if isinstance(value, list):
        return [_remove_noisy_diff_keys(item) for item in value]

    return value


def _get_reporting_field_display_titles() -> dict[str, str]:
    return {
        reporting_field.slug: reporting_field.field_display_title
        or reporting_field.field_name
        for reporting_field in ReportingField.objects.only(
            "slug",
            "field_display_title",
            "field_name",
        )
    }


def _get_field_display_title(
    field_path: str, field_display_titles: dict[str, str]
) -> str | None:
    field_name = field_path.split("['")[-1].removesuffix("']")

    return field_display_titles.get(field_name)


def _normalize_products(products: list[Any]) -> list[tuple[Any, Any]] | None:
    """
    Extracts core business identifiers (product name and allocated quantity) from a list
    of raw product records and returns a predictably sorted, comparable structure.

    Returns:
        - A sorted list of (product_name, allocated_quantity) tuples.
        - None if any individual product item is not a dictionary structure.
    """
    normalized_products = []
    for product in products:
        if not isinstance(product, dict):
            return None
        normalized_products.append(
            (
                product.get("product_name"),
                product.get("allocated_quantity"),
            )
        )
    return sorted(normalized_products, key=lambda x: str(x[0]))


def _is_false_positive_product_change(change: dict[str, Any]) -> bool:
    """
    Determine if a change item is a false positive that should be ignored.
    """
    old_value = change.get("old_value")
    new_value = change.get("new_value")
    if not isinstance(old_value, dict) or not isinstance(new_value, dict):
        return False

    # If there's no product list, return and keep the change
    if "products" not in old_value or "products" not in new_value:
        return False

    old_products = old_value["products"]
    new_products = new_value["products"]

    # Check for equal amount of products
    if len(old_products) != len(new_products):
        return False

    # Check for matching product names and quantities
    old_normalized = _normalize_products(old_products)
    new_normalized = _normalize_products(new_products)

    if old_normalized is None or new_normalized is None:
        return False

    # if all checks pass and products are the same,
    # it's a false positive (supp report created report_product_id with no change)
    return old_normalized == new_normalized


def _is_report_product_id_change(change: dict[str, Any]) -> bool:
    """
    Check if the change is only to a report_product_id, which a supplementary report
    regenerates without any change to the product data
    """
    field = change.get("field", "")
    return isinstance(field, str) and field.endswith("['report_product_id']")


class ReportReviewChangesService:
    @classmethod
    def get_report_version_diff_changes(
        cls, previous: dict, current: dict
    ) -> list[dict[str, Any]]:
        """
        Compare two serialized report versions and return a list of human-readable field changes.
        Each entry has: field, field_display_title, old_value, new_value, change_type.
        """
        previous, current = previous or {}, current or {}

        previous = _remove_noisy_diff_keys(previous)
        current = _remove_noisy_diff_keys(current)

        field_display_titles = _get_reporting_field_display_titles()
        changes: list[dict[str, Any]] = []

        # Facility reports
        prev_facs: dict[str, dict] = previous.get("facility_reports") or {}
        curr_facs: dict[str, dict] = current.get("facility_reports") or {}
        changes.extend(detect_renames(prev_facs, curr_facs))
        changes.extend(
            change
            for change in diff_sections(
                prev_facs, curr_facs, "root['facility_reports']"
            )
            if not _is_false_positive_product_change(change)
        )

        # drop report_product_id-only changes (e.g. allocation totals of every cloned facility)
        changes = [
            change for change in changes if not _is_report_product_id_change(change)
        ]

        for change in changes:
            change["field_display_title"] = _get_field_display_title(
                change["field"], field_display_titles
            )

        # Compliance products
        prod_root = "root['report_compliance_summary']['products']"
        prev_products = {
            p["name"]: p
            for p in (previous.get("report_compliance_summary") or {}).get(
                "products", []
            )
            if p.get("name")
        }
        curr_products = {
            p["name"]: p
            for p in (current.get("report_compliance_summary") or {}).get(
                "products", []
            )
            if p.get("name")
        }

        product_changes = diff_sections(prev_products, curr_products, prod_root)
        for change in product_changes:
            change["field_display_title"] = _get_field_display_title(
                change["field"], field_display_titles
            )

        changes.extend(product_changes)

        # All remaining top-level fields
        diff = DeepDiff(
            previous,
            current,
            exclude_regex_paths=[r".*?facility_reports.*"],
            **_DIFF_KWARGS,
        )
        for diff_key, items in diff.items():
            changes = changes + [
                {
                    "field": fix_facility_uuid_in_path(item.path(), current),
                    "field_display_title": _get_field_display_title(
                        item.path(), field_display_titles
                    ),
                    "old_value": None if isinstance(item.t1, NotPresent) else item.t1,
                    "new_value": None if isinstance(item.t2, NotPresent) else item.t2,
                    "change_type": _CHANGE_TYPE_MAP.get(diff_key, "modified"),
                }
                for item in items
                if not item.path().startswith(prod_root)
            ]

        return changes

    @classmethod
    def get_report_version_diff_summary(
        cls, previous: dict, current: dict
    ) -> dict[str, Any]:
        """
        Diff two serialized report versions and count the facility reports that changed.
        When the count reaches MAX_DISPLAYED_CHANGED_FACILITY_REPORTS, facility report changes
        are left out of "changed" and facility_changes_exceed_limit is True.
        """
        previous, current = previous or {}, current or {}
        changes = cls.get_report_version_diff_changes(previous, current)

        facility_prefixes = [
            f"{FACILITY_REPORTS_PATH_ROOT}['{name}']"
            for name in {
                *(previous.get("facility_reports") or {}),
                *(current.get("facility_reports") or {}),
            }
        ]
        changed_facility_prefixes = {
            prefix
            for change in changes
            for prefix in facility_prefixes
            if change["field"].startswith(prefix)
        }
        changed_facility_count = len(changed_facility_prefixes)
        exceeds_limit = changed_facility_count >= MAX_DISPLAYED_CHANGED_FACILITY_REPORTS

        if exceeds_limit:
            changes = [
                change
                for change in changes
                if not change["field"].startswith(FACILITY_REPORTS_PATH_ROOT)
            ]

        return {
            "changed": changes,
            "changed_facility_count": changed_facility_count,
            "facility_changes_exceed_limit": exceeds_limit,
        }
