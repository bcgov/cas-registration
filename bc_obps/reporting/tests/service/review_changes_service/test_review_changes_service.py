import pytest
from reporting.service.review_changes_service.report_review_changes_service import (
    ReportReviewChangesService,
    _get_field_display_title,
    _is_false_positive_product_change,
    _normalize_products,
)

pytestmark = pytest.mark.django_db

BASE_PATH = "reporting.service.review_changes_service.report_review_changes_service"


@pytest.fixture
def mock_detect_renames(mocker):
    return mocker.patch(
        f"{BASE_PATH}.detect_renames",
        return_value=[],
    )


@pytest.fixture
def mock_diff_sections(mocker):
    return mocker.patch(
        f"{BASE_PATH}.diff_sections",
        return_value=[],
    )


@pytest.fixture
def mock_fix_facility_uuid_in_path(mocker):
    return mocker.patch(
        f"{BASE_PATH}.fix_facility_uuid_in_path",
        side_effect=lambda path, _: path,
    )


@pytest.fixture
def mock_get_reporting_field_titles(mocker):
    return mocker.patch(
        f"{BASE_PATH}._get_reporting_field_display_titles",
        return_value={"total_emissions": "Total Emissions Field"},
    )


class TestGetFieldDisplayTitle:
    def test_parses_nested_bracket_notation_correctly(self):
        titles = {"target_field": "Target Display Name"}
        path = "root['facility_reports']['uuid-123']['target_field']"
        assert _get_field_display_title(path, titles) == "Target Display Name"

    def test_handles_trailing_array_indices_safely(self):
        titles = {"target_field": "Target Display Name"}
        path = "root['facility_reports'][0]"
        assert _get_field_display_title(path, titles) is None


class TestNormalizeProducts:
    def test_normalizes_products_by_name_and_allocated_quantity(self):
        products = [
            {
                "product_name": "Product B",
                "allocated_quantity": 50,
                "report_product_id": 2,
            },
            {
                "product_name": "Product A",
                "allocated_quantity": 100,
                "report_product_id": 1,
            },
        ]
        result = _normalize_products(products)
        assert result == [("Product A", 100), ("Product B", 50)]

    def test_returns_none_for_malformed_product(self):
        products = [
            {"product_name": "Product A", "allocated_quantity": 100},
            "invalid-product",
        ]
        assert _normalize_products(products) is None


class TestIsFalsePositiveProductChange:
    def test_returns_true_when_product_allocations_are_equivalent(self):
        change = {
            "old_value": {
                "products": [
                    {
                        "product_name": "Product A",
                        "allocated_quantity": 100,
                        "report_product_id": 1,
                    }
                ]
            },
            "new_value": {
                "products": [
                    {
                        "product_name": "Product A",
                        "allocated_quantity": 100,
                        "report_product_id": 2,
                    }
                ]
            },
        }
        assert _is_false_positive_product_change(change) is True

    def test_returns_true_when_products_are_same_but_order_changed(self):
        change = {
            "old_value": {
                "products": [
                    {
                        "product_name": "Product A",
                        "allocated_quantity": 100,
                        "report_product_id": 1,
                    },
                    {
                        "product_name": "Product B",
                        "allocated_quantity": 50,
                        "report_product_id": 2,
                    },
                ]
            },
            "new_value": {
                "products": [
                    {
                        "product_name": "Product B",
                        "allocated_quantity": 50,
                        "report_product_id": 22,
                    },
                    {
                        "product_name": "Product A",
                        "allocated_quantity": 100,
                        "report_product_id": 11,
                    },
                ]
            },
        }
        assert _is_false_positive_product_change(change) is True

    def test_returns_false_when_allocated_quantity_changed(self):
        change = {
            "old_value": {
                "products": [{"product_name": "Product A", "allocated_quantity": 100}]
            },
            "new_value": {
                "products": [{"product_name": "Product A", "allocated_quantity": 200}]
            },
        }

        assert _is_false_positive_product_change(change) is False

    def test_returns_false_when_product_name_changed(self):
        change = {
            "old_value": {
                "products": [{"product_name": "Product A", "allocated_quantity": 100}]
            },
            "new_value": {
                "products": [{"product_name": "Product B", "allocated_quantity": 100}]
            },
        }

        assert _is_false_positive_product_change(change) is False

    def test_returns_false_when_old_or_new_value_is_not_dict(self):
        change = {
            "old_value": "bad-value",
            "new_value": {"products": []},
        }

        assert _is_false_positive_product_change(change) is False

    def test_returns_false_when_values_have_no_products(self):
        change = {
            "old_value": {"fuelType": {"fuelName": "Acetylene"}},
            "new_value": {"fuelType": {"fuelName": "E-waste"}},
        }

        assert _is_false_positive_product_change(change) is False


class TestReportReviewChangesService:
    def test_get_report_version_diff_changes_success(
        self,
        mock_get_reporting_field_titles,
        mock_detect_renames,
        mock_diff_sections,
        mock_fix_facility_uuid_in_path,
    ):
        prev = {"total_emissions": 500, "status": "draft"}
        curr = {"total_emissions": 750, "status": "submitted"}

        results = ReportReviewChangesService.get_report_version_diff_changes(prev, curr)

        # "status" is noisy, so it should be skipped; only total_emissions remains
        assert len(results) == 1
        assert results == [
            {
                "field": "root['total_emissions']",
                "field_display_title": "Total Emissions Field",
                "old_value": 500,
                "new_value": 750,
                "change_type": "modified",
            }
        ]
        assert results[0]["old_value"] == 500
        assert results[0]["new_value"] == 750
        assert results[0]["field_display_title"] == "Total Emissions Field"

    def test_get_report_version_diff_changes_ignores_report_product_id_only_change(
        self,
        mock_get_reporting_field_titles,
        mock_detect_renames,
        mock_diff_sections,
        mock_fix_facility_uuid_in_path,
    ):
        prev = {
            "report_compliance_summary": {
                "products": [
                    {
                        "name": "Product A",
                        "allocated_quantity": 100,
                        "report_product_id": 1,
                    }
                ]
            }
        }
        curr = {
            "report_compliance_summary": {
                "products": [
                    {
                        "name": "Product A",
                        "allocated_quantity": 100,
                        "report_product_id": 2,
                    }
                ]
            }
        }

        results = ReportReviewChangesService.get_report_version_diff_changes(prev, curr)

        assert results == []


def _facility_reports(count: int, emissions: int = 100, start: int = 0) -> dict:
    return {
        f"Facility {i}": {
            "facility": f"00000000-0000-0000-0000-{i:012d}",
            "facility_name": f"Facility {i}",
            "total_emissions": emissions,
        }
        for i in range(start, start + count)
    }


class TestReportReviewChangesDiffSummary:
    def test_one_changed_facility_out_of_many_is_displayed(
        self, mock_get_reporting_field_titles
    ):
        prev = {"facility_reports": _facility_reports(25)}
        curr = {"facility_reports": _facility_reports(25)}
        curr["facility_reports"]["Facility 3"]["total_emissions"] = 200

        result = ReportReviewChangesService.get_report_version_diff_summary(prev, curr)

        assert result["facility_changes_exceed_limit"] is False
        assert [c["field"] for c in result["changed"]] == [
            "root['facility_reports']['Facility 3']['total_emissions']"
        ]

    def test_below_limit_displays_facility_changes(
        self, mock_get_reporting_field_titles
    ):
        prev = {"facility_reports": _facility_reports(90)}
        curr = {"facility_reports": _facility_reports(79, emissions=200)}
        curr["facility_reports"].update(_facility_reports(11, start=79))

        result = ReportReviewChangesService.get_report_version_diff_summary(prev, curr)

        assert result["facility_changes_exceed_limit"] is False
        assert len(result["changed"]) == 79

    def test_at_limit_hides_facility_changes_but_keeps_other_changes(
        self, mock_get_reporting_field_titles
    ):
        prev = {"total_emissions": 500, "facility_reports": _facility_reports(80)}
        curr = {
            "total_emissions": 750,
            "facility_reports": _facility_reports(80, emissions=200),
        }

        result = ReportReviewChangesService.get_report_version_diff_summary(prev, curr)

        assert result["facility_changes_exceed_limit"] is True
        assert [c["field"] for c in result["changed"]] == ["root['total_emissions']"]

    def test_cloned_report_product_ids_do_not_count_as_facility_changes(
        self, mock_get_reporting_field_titles
    ):
        def with_allocation_totals(facility_reports: dict, report_product_id: int):
            for facility_report in facility_reports.values():
                facility_report["report_emission_allocation"] = {
                    "report_product_emission_allocation_totals": [
                        {
                            "report_product_id": report_product_id,
                            "product_name": "Product A",
                            "allocated_quantity": 100,
                        }
                    ]
                }
            return facility_reports

        # a supplementary report clones every facility with new report_product_ids
        prev = {"facility_reports": with_allocation_totals(_facility_reports(25), 1)}
        curr = {"facility_reports": with_allocation_totals(_facility_reports(25), 2)}
        curr["facility_reports"]["Facility 3"]["total_emissions"] = 200

        result = ReportReviewChangesService.get_report_version_diff_summary(prev, curr)

        assert result["facility_changes_exceed_limit"] is False
        assert [c["field"] for c in result["changed"]] == [
            "root['facility_reports']['Facility 3']['total_emissions']"
        ]

    def test_deepdiff_only_runs_on_changed_facilities(
        self, mocker, mock_get_reporting_field_titles
    ):
        prev = {"facility_reports": _facility_reports(25)}
        curr = {"facility_reports": _facility_reports(25)}
        for report_product_id, version in enumerate((prev, curr)):
            for facility_report in version["facility_reports"].values():
                facility_report["products"] = [{"report_product_id": report_product_id}]
        curr["facility_reports"]["Facility 3"]["total_emissions"] = 200
        spy = mocker.patch(
            "reporting.service.review_changes_service.diff_helpers.DeepDiff",
            return_value={},
        )

        ReportReviewChangesService.get_report_version_diff_summary(prev, curr)

        spy.assert_called_once()
        assert spy.call_args.args[1]["facility_name"] == "Facility 3"

    @pytest.mark.parametrize(
        "other_changed_facilities, exceeds_limit", [(76, False), (77, True)]
    )
    def test_added_removed_and_renamed_facilities_each_count_once(
        self, mock_get_reporting_field_titles, other_changed_facilities, exceeds_limit
    ):
        prev = {"facility_reports": _facility_reports(3)}
        curr = {"facility_reports": _facility_reports(3)}
        prev["facility_reports"].update(
            _facility_reports(other_changed_facilities, start=10)
        )
        curr["facility_reports"].update(
            _facility_reports(other_changed_facilities, emissions=200, start=10)
        )
        # removed
        del curr["facility_reports"]["Facility 0"]
        # added
        curr["facility_reports"].update(_facility_reports(1, start=5))
        # renamed, with an additional change on the same facility
        renamed = curr["facility_reports"].pop("Facility 1")
        curr["facility_reports"]["Renamed Facility"] = {
            **renamed,
            "facility_name": "Renamed Facility",
            "total_emissions": 300,
        }

        result = ReportReviewChangesService.get_report_version_diff_summary(prev, curr)

        assert result["facility_changes_exceed_limit"] is exceeds_limit

    def test_facility_names_sharing_a_prefix_are_counted_separately(
        self, mock_get_reporting_field_titles
    ):
        prev = {
            "facility_reports": {
                "Plant": {"facility_name": "Plant", "total_emissions": 1},
                "Plant B": {"facility_name": "Plant B", "total_emissions": 1},
                **_facility_reports(78),
            }
        }
        curr = {
            "facility_reports": {
                "Plant": {"facility_name": "Plant", "total_emissions": 1},
                "Plant B": {"facility_name": "Plant B", "total_emissions": 2},
                **_facility_reports(78, emissions=200),
            }
        }

        result = ReportReviewChangesService.get_report_version_diff_summary(prev, curr)

        assert result["facility_changes_exceed_limit"] is False
        assert len(result["changed"]) == 79

    def test_no_previous_facility_reports(self, mock_get_reporting_field_titles):
        result = ReportReviewChangesService.get_report_version_diff_summary({}, {})

        assert result == {
            "changed": [],
            "facility_changes_exceed_limit": False,
        }
