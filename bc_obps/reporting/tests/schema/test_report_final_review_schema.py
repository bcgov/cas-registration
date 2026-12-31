from unittest.mock import MagicMock, patch

import pytest
from model_bakery import baker
from registration.models import Operation
from reporting.schema.report_final_review import (
    BaseReportVersionSchema,
    FacilityReportSchema,
    FinalReviewVersionSchema,
    ReportRawActivityDataSchema,
)
from reporting.service.report_version_service import ReportVersionService


@pytest.mark.django_db
class TestReportFinalReviewSchema:
    def test_report_products_should_only_resolve_regulated_products(self):
        facility_report = baker.make_recipe("reporting.tests.utils.facility_report")
        report_products = [
            baker.make_recipe(
                "reporting.tests.utils.report_product",
                facility_report=facility_report,
                report_version=facility_report.report_version,
                product__is_regulated=True,
                product__name="Regulated Product 1",
            ),
            baker.make_recipe(
                "reporting.tests.utils.report_product",
                facility_report=facility_report,
                report_version=facility_report.report_version,
                product__is_regulated=True,
                product__name="Regulated Product 2",
            ),
            baker.make_recipe(
                "reporting.tests.utils.report_product",
                facility_report=facility_report,
                report_version=facility_report.report_version,
                product__is_regulated=False,
                product__name="Unregulated Product 1",
            ),
        ]

        resolved = FacilityReportSchema.resolve_report_products(facility_report)

        assert resolved == {
            "Regulated Product 1": report_products[0],
            "Regulated Product 2": report_products[1],
        }

    def test_source_types_are_equal_when_only_record_ids_differ(self):
        def json_data(first_id: int) -> dict:
            return {
                "id": first_id,
                "sourceTypes": {
                    "someSourceType": {
                        "id": first_id + 1,
                        "units": [
                            {
                                "id": first_id + 2,
                                "fuels": [{"id": first_id + 3, "amount": 10}],
                            }
                        ],
                    }
                },
            }

        previous, current = (
            baker.make_recipe(
                "reporting.tests.utils.report_raw_activity_data",
                json_data=json_data(first_id),
            )
            for first_id in (1, 100)
        )

        resolved = ReportRawActivityDataSchema.resolve_source_types(current)

        assert resolved == {"someSourceType": {"units": [{"fuels": [{"amount": 10}]}]}}
        assert resolved == ReportRawActivityDataSchema.resolve_source_types(previous)

    def test_final_review_uses_prefetched_facility_report_for_sfo(
        self, django_assert_num_queries
    ):
        report_version = baker.make_recipe("reporting.tests.utils.report_version")
        baker.make_recipe(
            "reporting.tests.utils.report_operation",
            report_version=report_version,
            operation_type=Operation.Types.SFO,
        )
        facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report", report_version=report_version
        )
        fetched = ReportVersionService.fetch_full_report_version(
            report_version.id, prefetch_full_facility_report=False
        )

        with django_assert_num_queries(0):
            resolved = FinalReviewVersionSchema.resolve_facility_reports(fetched)

        assert resolved == {facility_report.facility_name: facility_report}


class TestFinalReviewComplianceSummaryResolver:
    @staticmethod
    def _report_version(purpose):
        report_version = MagicMock()
        report_version.id = 123
        report_version.report_operation.registration_purpose = purpose
        return report_version

    @patch(
        "reporting.schema.report_final_review.ComplianceService.get_calculated_compliance_data"
    )
    def test_final_review_requests_totals_for_the_breakdown(self, mock_get_data):
        report_version = self._report_version(
            Operation.Purposes.OBPS_REGULATED_OPERATION
        )

        result = FinalReviewVersionSchema.resolve_report_compliance_summary(
            report_version
        )

        assert result == mock_get_data.return_value
        mock_get_data.assert_called_once_with(
            123, include_emissions_attributable_for_compliance_totals=True
        )

    @patch(
        "reporting.schema.report_final_review.ComplianceService.get_calculated_compliance_data"
    )
    def test_final_review_excludes_the_breakdown_for_electricity_import(
        self, mock_get_data
    ):
        report_version = self._report_version(
            Operation.Purposes.ELECTRICITY_IMPORT_OPERATION
        )

        assert (
            FinalReviewVersionSchema.resolve_report_compliance_summary(report_version)
            is None
        )
        mock_get_data.assert_not_called()

    @patch(
        "reporting.schema.report_final_review.ComplianceService.get_calculated_compliance_data"
    )
    def test_base_schema_does_not_request_totals(self, mock_get_data):
        report_version = self._report_version(
            Operation.Purposes.OBPS_REGULATED_OPERATION
        )

        BaseReportVersionSchema.resolve_report_compliance_summary(report_version)

        mock_get_data.assert_called_once_with(123)

    def test_final_review_schema_includes_the_breakdown_fields(self):
        fields = FinalReviewVersionSchema.model_fields[
            "report_compliance_summary"
        ].annotation
        assert "ComplianceSummaryDataSchemaOut" in str(fields)
        assert "ComplianceSummaryDataSchemaOut" not in str(
            BaseReportVersionSchema.model_fields["report_compliance_summary"].annotation
        )


@pytest.mark.django_db
class TestAddFuelUnits:
    def test_adds_fuel_unit_to_nested_fuel_types(self):
        from reporting.schema.report_final_review import add_fuel_units

        baker.make("reporting.FuelType", name="Test Fuel A", unit="kilolitres")
        baker.make("reporting.FuelType", name="Test Fuel B", unit="Sm^3")
        json_data = {
            "sourceTypes": {
                "someSourceType": {
                    "units": [
                        {
                            "fuels": [
                                {
                                    "fuelType": {
                                        "fuelName": "Test Fuel A",
                                        "fuelClassification": "Non-biomass",
                                    },
                                    "annualFuelAmount": 10,
                                },
                                {
                                    "fuelType": {
                                        "fuelName": "Test Fuel B",
                                        "fuelClassification": "Biomass",
                                    },
                                    "annualFuelAmount": 20,
                                },
                            ]
                        }
                    ]
                }
            }
        }

        result = add_fuel_units(json_data)

        fuels = result["sourceTypes"]["someSourceType"]["units"][0]["fuels"]
        assert fuels[0]["fuelType"] == {
            "fuelName": "Test Fuel A",
            "fuelClassification": "Non-biomass",
            "fuelUnit": "kilolitres",
        }
        assert fuels[1]["fuelType"]["fuelUnit"] == "Sm^3"
        assert (
            "fuelUnit"
            not in json_data["sourceTypes"]["someSourceType"]["units"][0]["fuels"][0][
                "fuelType"
            ]
        )

    def test_leaves_unknown_or_empty_fuel_types_unchanged(self):
        from reporting.schema.report_final_review import add_fuel_units

        json_data = {
            "fuels": [
                {"fuelType": {"fuelName": "Not A Real Fuel"}},
                {"fuelType": {"fuelName": ""}},
            ]
        }

        assert add_fuel_units(json_data) == json_data

    def test_returns_data_unchanged_when_no_fuels(self):
        from reporting.schema.report_final_review import add_fuel_units

        json_data = {"sourceTypes": {"st": {"emissions": [{"gasType": "CO2"}]}}}

        assert add_fuel_units(json_data) == json_data
