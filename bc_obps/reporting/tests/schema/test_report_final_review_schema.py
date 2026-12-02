from unittest.mock import MagicMock, patch

import pytest
from model_bakery import baker
from registration.models import Operation
from reporting.schema.report_final_review import (
    BaseReportVersionSchema,
    FacilityReportSchema,
    FinalReviewVersionSchema,
)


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
