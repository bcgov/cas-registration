from unittest.mock import MagicMock, patch

from model_bakery import baker
from registration.models import Operation
from registration.tests.utils.helpers import CommonTestSetup, TestUtils
from registration.utils import custom_reverse_lazy
from reporting.service.report_operation_service import ReportOperationService


class TestReportOperationDataApi(CommonTestSetup):
    def setup_method(self):
        self.report_version = baker.make_recipe("reporting.tests.utils.report_version")
        self.operation = baker.make_recipe("registration.tests.utils.operation")
        self.facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report", report_version=self.report_version
        )

        self.report_operation = {
            "operator_legal_name": "ABC Corp",
            "operator_trade_name": "ABC",
            "operation_name": "Sample Operation",
            "registration_purpose": self.operation.registration_purpose,
            "operation_representative_name": [1, 2],
            "operation_type": self.operation.type,
            "operation_bcghgid": "BC123456",
            "bc_obps_regulated_operation_id": "OBPS-789",
            "activities": [1, 2],
            "regulated_products": [1, 3],
            "report_operation_representatives": [
                {
                    "id": 1,
                    "representative_name": "Bill Blue",
                    "selected_for_report": True,
                },
                {
                    "id": 2,
                    "representative_name": "Bob Brown",
                    "selected_for_report": True,
                },
            ],
            "operation_report_type": "Interim",
            "operation_report_status": "Submitted",
            "operation_id": self.operation.id,
        }
        self.facility_report = {
            "facility_id": self.facility_report.facility_id,
            "operation_type": self.operation.type,
        }
        self.activities = [
            {
                "id": 1,
                "name": "Activity 1",
                "applicable_to": "TypeA",
                "regulated_name": "Regulated Activity 1",
            }
        ]
        self.products = [
            {
                "id": 1,
                "name": "Product A",
                "is_regulated": True,
                "unit": "TypeA",
                "valid_from": "2020-01-01",
                "valid_to": "2099-12-31",
            }
        ]
        self.reporting_year = MagicMock()
        self.reporting_year.reporting_year = 2024

        super().setup_method()
        TestUtils.authorize_current_user_as_operator_user(
            self, operator=self.report_version.report.operator
        )
        TestUtils.generate_operation_operator_timeline(
            operator=self.report_version.report.operator,
            operations=[self.report_version.report.operation],
        )

    @patch.object(ReportOperationService, "get_report_operation_data_by_version_id")
    def test_returns_report_operation_data(self, mock_get_report_operation_data):
        mock_get_report_operation_data.return_value = {
            "report_operation": self.report_operation,
            "facility_id": self.facility_report["facility_id"],
            "all_activities": self.activities,
            "all_regulated_products": self.products,
            "all_representatives": self.report_operation[
                "report_operation_representatives"
            ],
            "report_type": self.report_operation["operation_report_type"],
            "show_regulated_products": True,
            "show_boro_id": True,
            "show_activities": True,
            "reporting_year": self.reporting_year.reporting_year,
            "is_sync_allowed": True,
            "reported_product_ids": [1],
            "reported_activity_ids": [2],
        }
        expected_purpose = self.report_operation["registration_purpose"]

        response = TestUtils.mock_get_with_auth_role(
            self,
            "industry_user",
            custom_reverse_lazy(
                "get_report_operation_data",
                kwargs={"version_id": self.report_version.id},
            ),
        )

        assert response.status_code == 200
        response_json = response.json()
        assert (
            response_json["report_operation"]["operation_name"]
            == self.report_operation["operation_name"]
        )
        assert response_json["all_activities"] == self.activities
        assert response_json["all_regulated_products"] == self.products
        assert (
            response_json["report_type"]
            == self.report_operation["operation_report_type"]
        )
        assert response_json["reporting_year"] == self.reporting_year.reporting_year
        assert response_json["reported_product_ids"] == [1]
        assert response_json["reported_activity_ids"] == [2]

        assert response_json["show_regulated_products"] == (
            expected_purpose
            not in [
                Operation.Purposes.ELECTRICITY_IMPORT_OPERATION,
                Operation.Purposes.REPORTING_OPERATION,
                Operation.Purposes.POTENTIAL_REPORTING_OPERATION,
            ]
        )
        assert response_json["show_boro_id"] == (
            expected_purpose
            not in [
                Operation.Purposes.REPORTING_OPERATION,
                Operation.Purposes.ELECTRICITY_IMPORT_OPERATION,
            ]
        )
        assert response_json["show_activities"] == (
            expected_purpose
            not in [
                Operation.Purposes.ELECTRICITY_IMPORT_OPERATION,
                Operation.Purposes.POTENTIAL_REPORTING_OPERATION,
            ]
        )

        assert (
            response_json["all_representatives"]
            == self.report_operation["report_operation_representatives"]
        )

    @patch(
        "reporting.service.report_facilities_service.ReportFacilitiesService.get_all_facilities_for_review"
    )
    @patch(
        "reporting.service.sync_validation_service.SyncValidationService.is_sync_allowed"
    )
    @patch(
        "reporting.service.report_operation_service.ReportOperationService.update_report_operation"
    )
    def test_patch_report_operation_updates_successfully(
        self,
        mock_update: MagicMock,
        mock_is_sync_allowed: MagicMock,
        mock_get_all_facilities: MagicMock,
    ):
        """Test that PATCH endpoint successfully updates when sync is allowed"""
        mock_is_sync_allowed.return_value = True

        report_version = baker.make_recipe("reporting.tests.utils.report_version")
        baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )

        mock_update.return_value = {
            "report_operation": self.report_operation,
            "facility_id": self.facility_report["facility_id"],
            "all_activities": self.activities,
            "all_regulated_products": self.products,
            "all_representatives": self.report_operation[
                "report_operation_representatives"
            ],
            "report_type": self.report_operation["operation_report_type"],
            "show_regulated_products": True,
            "show_boro_id": True,
            "show_activities": True,
            "reporting_year": self.reporting_year.reporting_year,
            "is_sync_allowed": True,
            "reported_product_ids": [],
            "reported_activity_ids": [],
        }

        TestUtils.authorize_current_user_as_operator_user(
            self, operator=report_version.report.operator
        )
        TestUtils.generate_operation_operator_timeline(
            operator=report_version.report.operator,
            operations=[report_version.report.operation],
        )
        response = TestUtils.mock_patch_with_auth_role(
            self,
            "industry_user",
            self.content_type,
            {},
            custom_reverse_lazy(
                "get_update_report",
                kwargs={"version_id": report_version.id},
            ),
        )

        assert response.status_code == 200
        mock_is_sync_allowed.assert_called_once_with(report_version.id)
        mock_update.assert_called_once_with(report_version.id)

    # POST report-operation
    def test_authorized_users_can_post_updates_to_report_version(self):
        report_version = baker.make_recipe(
            "reporting.tests.utils.report_version", report_type="Simple Report"
        )
        baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )

        TestUtils.authorize_current_user_as_operator_user(
            self, operator=report_version.report.operator
        )
        TestUtils.generate_operation_operator_timeline(
            operator=report_version.report.operator,
            operations=[report_version.report.operation],
        )

        endpoint_under_test = (
            f"/api/reporting/report-version/{report_version.id}/report-operation"
        )
        data = {
            "operator_legal_name": "new legal name",
            "operator_trade_name": "new trade name",
            "operation_name": "new operation name",
            "operation_type": Operation.Types.LFO,
            "operation_bcghgid": "new operation bcghgid",
            "bc_obps_regulated_operation_id": "new bc obps regulated operation id",
            "activities": [],
            "regulated_products": [],
            "operation_report_type": "Annual Report",
            "operation_representative_name": [1, 2],
            "registration_purpose": "OBPS Regulated Operation",
        }
        assert (
            report_version.report_operation.operator_legal_name
            != data["operator_legal_name"]
        )
        assert (
            report_version.report_operation.operator_trade_name
            != data["operator_trade_name"]
        )
        assert report_version.report_operation.operation_name != data["operation_name"]
        assert (
            report_version.report_operation.operation_bcghgid
            != data["operation_bcghgid"]
        )
        assert (
            report_version.report_operation.bc_obps_regulated_operation_id
            != data["bc_obps_regulated_operation_id"]
        )
        assert report_version.report_type != data["operation_report_type"]

        response = TestUtils.mock_post_with_auth_role(
            self, "industry_user", self.content_type, data, endpoint_under_test
        )

        assert response.status_code == 201
        response_json = response.json()
        assert response_json["operator_legal_name"] == data["operator_legal_name"]
        assert response_json["operator_trade_name"] == data["operator_trade_name"]
        assert response_json["operation_name"] == data["operation_name"]
        assert response_json["operation_bcghgid"] == data["operation_bcghgid"]
        assert (
            response_json["bc_obps_regulated_operation_id"]
            == data["bc_obps_regulated_operation_id"]
        )

    @patch(
        "reporting.service.sync_validation_service.SyncValidationService.is_sync_allowed"
    )
    @patch(
        "reporting.service.report_operation_service.ReportOperationService.update_report_operation"
    )
    def test_patch_report_operation_returns_403_when_sync_not_allowed(
        self, mock_update: MagicMock, mock_is_sync_allowed: MagicMock
    ):
        """Test that PATCH endpoint returns 403 when sync is not allowed"""
        report_version = baker.make_recipe("reporting.tests.utils.report_version")
        baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )

        mock_is_sync_allowed.return_value = False

        TestUtils.authorize_current_user_as_operator_user(
            self, operator=report_version.report.operator
        )
        TestUtils.generate_operation_operator_timeline(
            operator=report_version.report.operator,
            operations=[report_version.report.operation],
        )

        response = TestUtils.mock_patch_with_auth_role(
            self,
            "industry_user",
            self.content_type,
            {},
            custom_reverse_lazy(
                "get_update_report",
                kwargs={"version_id": report_version.id},
            ),
        )

        assert response.status_code == 403
        assert "Sync is not allowed" in response.json()["message"]
        mock_is_sync_allowed.assert_called_once_with(report_version.id)
        mock_update.assert_not_called()
