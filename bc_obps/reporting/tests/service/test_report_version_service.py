from unittest.mock import patch

import pytest
from common.tests.utils.model_inspection import get_cascading_models
from django.test import TestCase
from model_bakery import baker
from registration.models import Operation
from reporting.models.report import Report
from reporting.models.report_product import ReportProduct
from reporting.models.report_version import ReportVersion
from reporting.models.reporting_year import ReportingYear
from reporting.service.report_version_service import ReportVersionService

pytestmark = pytest.mark.django_db


class TestReportVersionService(TestCase):
    def setUp(self):
        self.report_version_1 = baker.make_recipe(
            "reporting.tests.utils.report_version",
            status=ReportVersion.ReportVersionStatus.Submitted,
            is_latest_submitted=True,
        )
        self.report_version_2 = baker.make_recipe(
            "reporting.tests.utils.report_version",
            report=self.report_version_1.report,  # Ensure it belongs to the same report
            status=ReportVersion.ReportVersionStatus.Draft,
        )

    def test_create_report_version(self):
        # This functionality is tested as part of the report_service
        pass

    def test_create_report_version_creates_empty_records_for_unregulated_products(self):
        report = baker.make_recipe(
            "reporting.tests.utils.report",
            operation__registration_purpose="OBPS Regulated Operation",
            operation__type="Linear Facilities Operation",
            reporting_year_id=2024,
        )
        facilities = baker.make_recipe(
            "registration.tests.utils.facility",
            operation=report.operation,
            designated_operations__end_date=None,
            designated_operations__operation=report.operation,
            _quantity=3,
        )
        unregulated_products = baker.make_recipe(
            "registration.tests.utils.regulated_product",
            is_regulated=False,
            _quantity=3,
        )
        report.operation.regulated_products.add(*unregulated_products)

        ReportVersionService.create_report_version(report)

        for f in facilities:
            for p in unregulated_products:
                assert ReportProduct.objects.filter(
                    facility_report__facility=f, product=p
                ).exists()

    def test_delete_report_version(self):
        report = baker.make_recipe(
            "reporting.tests.utils.report", reporting_year_id=2024
        )
        report_version = ReportVersionService.create_report_version(report)

        assert ReportVersion.objects.filter(id=report_version.id).count() == 1
        ReportVersionService.delete_report_version(report_version.id)
        assert ReportVersion.objects.filter(id=report_version.id).count() == 0

    @patch(
        "reporting.service.reporting_year_service.ReportingYearService.get_current_reporting_year"
    )
    def test_delete_report_version_deletes_past_report_when_no_versions_remain(
        self, mock_get_current_reporting_year
    ):
        mock_get_current_reporting_year.return_value = ReportingYear(
            reporting_year=2025
        )
        report = baker.make_recipe(
            "reporting.tests.utils.report", reporting_year_id=2024
        )
        report_version = ReportVersionService.create_report_version(report)

        ReportVersionService.delete_report_version(report_version.id)

        assert not Report.objects.filter(id=report.id).exists()

    @patch(
        "reporting.service.reporting_year_service.ReportingYearService.get_current_reporting_year"
    )
    def test_delete_report_version_keeps_current_year_report_when_no_versions_remain(
        self, mock_get_current_reporting_year
    ):
        mock_get_current_reporting_year.return_value = ReportingYear(
            reporting_year=2024
        )
        report = baker.make_recipe(
            "reporting.tests.utils.report", reporting_year_id=2024
        )
        report_version = ReportVersionService.create_report_version(report)

        ReportVersionService.delete_report_version(report_version.id)

        assert Report.objects.filter(id=report.id).exists()

    @patch(
        "reporting.service.reporting_year_service.ReportingYearService.get_current_reporting_year"
    )
    def test_delete_report_version_keeps_past_report_when_supplementary_draft_is_deleted(
        self, mock_get_current_reporting_year
    ):
        report = self.report_version_1.report
        mock_get_current_reporting_year.return_value = ReportingYear(
            reporting_year=report.reporting_year_id + 1
        )

        ReportVersionService.delete_report_version(self.report_version_2.id)

        assert Report.objects.filter(id=report.id).exists()
        assert ReportVersion.objects.filter(id=self.report_version_1.id).exists()

    def test_change_report_version_type_deletes_the_old_version_and_creates_a_new_one(
        self,
    ):
        report = baker.make_recipe(
            "reporting.tests.utils.report", reporting_year_id=2024
        )
        report_version = ReportVersionService.create_report_version(
            report, "Annual Report"
        )

        return_value = ReportVersionService.change_report_version_type(
            report_version_id=report_version.id, new_report_type="Simple Report"
        )

        assert ReportVersion.objects.filter(id=report_version.id).count() == 0
        assert ReportVersion.objects.filter(id=return_value.id).count() == 1
        assert return_value.report_type == "Simple Report"

    def test_change_report_version_type_to_the_same_does_nothing(self):
        report = baker.make_recipe(
            "reporting.tests.utils.report", reporting_year_id=2024
        )
        report_version = ReportVersionService.create_report_version(
            report, "Annual Report"
        )

        return_value = ReportVersionService.change_report_version_type(
            report_version_id=report_version.id, new_report_type="Annual Report"
        )

        assert ReportVersion.objects.filter(id=report_version.id).count() == 1
        assert return_value == report_version

    def test_report_version_cascading_models(self):
        cascading_models_names = {
            m.__name__ for m in get_cascading_models(ReportVersion)
        }

        assert cascading_models_names == {
            "FacilityReport",
            "ReportActivity",
            "ReportAttachment",
            "ReportAttachmentConfirmation",
            "ReportEmission",
            "ReportFuel",
            "ReportMethodology",
            "ReportNewEntrant",
            "ReportNewEntrantEmission",
            "ReportNewEntrantProduction",
            "ReportNonAttributableEmissions",
            "ReportOperation",
            "ReportPersonResponsible",
            "ReportProduct",
            "ReportProductEmissionAllocation",
            "ReportRawActivityData",
            "ReportSignOff",
            "ReportSourceType",
            "ReportUnit",
            "ReportOperationRepresentative",
            "ReportAdditionalData",
            "ReportVerification",
            "ReportEmissionAllocation",
            "ReportElectricityImportData",
            "ComplianceReportVersion",
            "ComplianceObligation",
            "ReportComplianceSummary",
            "ReportComplianceSummaryProduct",
            "ComplianceEarnedCredit",
            "CompliancePenalty",
            "CompliancePenaltyAccrual",
            "ElicensingAdjustment",
            "ComplianceReportVersionManualHandling",
        }

    def test_is_initial_report_version_returns_true_for_first_version(self):
        """
        Test that is_initial_report_version returns True for the version with the lowest ID.
        """
        result = ReportVersionService.is_initial_report_version(
            self.report_version_1.id
        )
        self.assertTrue(
            result, "Expected the first report version to be considered initial."
        )

    def test_is_initial_report_version_returns_false_for_non_initial_version(self):
        """
        Test that is_initial_report_version returns False for a version that is not the first created.
        """
        result = ReportVersionService.is_initial_report_version(
            self.report_version_2.id
        )
        self.assertFalse(
            result, "Expected the second report version to not be considered initial."
        )

    def test_fetch_full_report_version(self):
        report_version = baker.make_recipe("reporting.tests.utils.report_version")
        baker.make_recipe(
            "reporting.tests.utils.report_operation",
            report_version=report_version,
            operation_type=Operation.Types.SFO,
        )
        result = ReportVersionService.fetch_full_report_version(
            report_version.id, prefetch_full_facility_report=False
        )
        self.assertEqual(result.id, report_version.id)
