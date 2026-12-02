from model_bakery.baker import make, make_recipe
from registration.tests.utils.helpers import CommonTestSetup, TestUtils
from reporting.models import EmissionCategory, GasType, ReportNonAttributableEmissions
from reporting.tests.utils.report_access_validation import (
    assert_report_version_ownership_is_validated,
)
from rls.utils.manager import RlsManager


class TestReportNonAttributableEndpoints(CommonTestSetup):
    def setup_method(self):
        report_version = make_recipe("reporting.tests.utils.report_version")
        self.facility_report = make_recipe(
            "reporting.tests.utils.facility_report", report_version=report_version
        )
        self.endpoint_under_test = f"/api/reporting/report-version/{self.facility_report.report_version_id}/facilities/{self.facility_report.facility_id}/non-attributable"

        return super().setup_method()

    def test_get_returns_the_right_data(self):
        TestUtils.authorize_current_user_as_operator_user(
            self, operator=self.facility_report.report_version.report.operator
        )
        TestUtils.generate_operation_operator_timeline(
            operator=self.facility_report.report_version.report.operator,
            operations=[self.facility_report.report_version.report.operation],
        )

        emission_category = make(EmissionCategory)
        gas_type = make(GasType)

        record = ReportNonAttributableEmissions(
            facility_report=self.facility_report,
            emission_category=emission_category,
            activity="Activity Type",
            source_type="Source Type",
            report_version=self.facility_report.report_version,
        )
        record.save()
        record.gas_type.set([gas_type])

        response = TestUtils.mock_get_with_auth_role(
            self, "industry_user", self.endpoint_under_test
        )

        assert response.status_code == 200
        assert response.json() == {
            "emissions_exceeded": True,
            "activities": [
                {
                    "id": record.id,
                    "activity": record.activity,
                    "source_type": record.source_type,
                    "emission_category": emission_category.category_name,
                    "gas_type": [gas_type.chemical_formula],
                }
            ],
        }

    def test_post_with_emissions_not_exceeded_ignores_activities(self):
        TestUtils.authorize_current_user_as_operator_user(
            self, operator=self.facility_report.report_version.report.operator
        )
        TestUtils.generate_operation_operator_timeline(
            operator=self.facility_report.report_version.report.operator,
            operations=[self.facility_report.report_version.report.operation],
        )
        payload = {
            "emissions_exceeded": False,
            "activities": [
                {"gas_type": []}
            ],  # incomplete item — should be cleared by schema
        }
        response = TestUtils.mock_post_with_auth_role(
            self, "industry_user", "application/json", payload, self.endpoint_under_test
        )
        assert response.status_code == 201
        assert response.json() == []

    def test_post_with_emissions_exceeded_and_no_activities_returns_400(self):
        TestUtils.authorize_current_user_as_operator_user(
            self, operator=self.facility_report.report_version.report.operator
        )
        TestUtils.generate_operation_operator_timeline(
            operator=self.facility_report.report_version.report.operator,
            operations=[self.facility_report.report_version.report.operation],
        )
        payload = {"emissions_exceeded": True, "activities": []}
        response = TestUtils.mock_post_with_auth_role(
            self, "industry_user", "application/json", payload, self.endpoint_under_test
        )
        assert response.status_code == 400

    def test_post_with_empty_gas_type_returns_422(self):
        TestUtils.authorize_current_user_as_operator_user(
            self, operator=self.facility_report.report_version.report.operator
        )
        TestUtils.generate_operation_operator_timeline(
            operator=self.facility_report.report_version.report.operator,
            operations=[self.facility_report.report_version.report.operation],
        )
        payload = {
            "emissions_exceeded": True,
            "activities": [
                {
                    "activity": "Some Activity",
                    "source_type": "Some Source",
                    "emission_category": "Some Category",
                    "gas_type": [],
                }
            ],
        }
        response = TestUtils.mock_post_with_auth_role(
            self, "industry_user", "application/json", payload, self.endpoint_under_test
        )
        assert response.status_code == 422

    def test_validates_report_version_id(self):
        with RlsManager.bypass_rls():
            assert_report_version_ownership_is_validated(
                "get_report_non_attributable_by_version_id", facility_id="uuid"
            )
        with RlsManager.bypass_rls():
            assert_report_version_ownership_is_validated(
                "save_report", method="post", facility_id="uuid"
            )
