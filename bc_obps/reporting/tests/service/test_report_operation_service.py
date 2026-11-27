import pytest
from model_bakery import baker
from registration.models import Operation
from reporting.models.report_product import ReportProduct
from reporting.service.report_operation_service import ReportOperationService

pytestmark = pytest.mark.django_db


class TestReportOperationService:
    def setup_method(self):
        self.operator = baker.make_recipe("registration.tests.utils.operator")
        self.operation = baker.make_recipe(
            "registration.tests.utils.operation", operator=self.operator
        )
        self.reporting_year = baker.make_recipe(
            "reporting.tests.utils.reporting_year", reporting_year=2029
        )
        self.report_version = baker.make_recipe(
            "reporting.tests.utils.report_version",
            report=baker.make_recipe(
                "reporting.tests.utils.report",
                operation=self.operation,
                reporting_year=self.reporting_year,
            ),
            report_type="Annual Report",
            status="Draft",
        )
        self.report_operation = baker.make_recipe(
            "reporting.tests.utils.report_operation",
            report_version=self.report_version,
            registration_purpose=Operation.Purposes.OBPS_REGULATED_OPERATION,
        )
        self.representative = baker.make_recipe(
            "reporting.tests.utils.report_operation_representative",
            report_version=self.report_version,
            selected_for_report=True,
        )
        self.activity = baker.make_recipe("registration.tests.utils.activity")
        self.regulated_product = baker.make_recipe(
            "registration.tests.utils.regulated_product"
        )
        self.facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report", report_version=self.report_version
        )

    @pytest.mark.parametrize(
        "purpose,expected_flags",
        [
            (
                Operation.Purposes.ELECTRICITY_IMPORT_OPERATION,
                {
                    "show_regulated_products": False,
                    "show_boro_id": False,
                    "show_activities": False,
                },
            ),
            (
                Operation.Purposes.REPORTING_OPERATION,
                {
                    "show_regulated_products": False,
                    "show_boro_id": False,
                    "show_activities": True,
                },
            ),
            (
                Operation.Purposes.POTENTIAL_REPORTING_OPERATION,
                {
                    "show_regulated_products": False,
                    "show_boro_id": True,
                    "show_activities": False,
                },
            ),
            (
                Operation.Purposes.OBPS_REGULATED_OPERATION,
                {
                    "show_regulated_products": True,
                    "show_boro_id": True,
                    "show_activities": True,
                },
            ),
        ],
    )
    def test_show_flags_for_registration_purposes(self, purpose, expected_flags):
        self.report_operation.registration_purpose = purpose
        self.report_operation.save()

        result = ReportOperationService.get_report_operation_data_by_version_id(
            self.report_version.id
        )

        assert (
            result["show_regulated_products"]
            is expected_flags["show_regulated_products"]
        )
        assert result["show_boro_id"] is expected_flags["show_boro_id"]
        assert result["show_activities"] is expected_flags["show_activities"]

    def test_get_report_operation_data_by_version_id(self):
        result = ReportOperationService.get_report_operation_data_by_version_id(
            self.report_version.id
        )
        assert result["report_operation"]["id"] == self.report_operation.id
        assert result["facility_id"] is not None
        assert any(act["id"] == self.activity.id for act in result["all_activities"])
        assert self.regulated_product in list(result["all_regulated_products"])
        assert self.representative in result["all_representatives"]
        assert result["report_type"] == "Annual Report"
        assert result["show_regulated_products"] is True
        assert result["show_boro_id"] is True
        assert result["show_activities"] is True
        assert "is_sync_allowed" in result
        assert isinstance(result["is_sync_allowed"], bool)
        assert result["reported_product_ids"] == []
        assert result["reported_activity_ids"] == []
        assert (
            result["reporting_year"]
            == self.report_version.report.reporting_year.reporting_year
        )

    def test_get_report_operation_data_by_version_id_shows_valid_regulated_products(
        self,
    ):
        valid_product = baker.make_recipe(
            "registration.tests.utils.regulated_product",
        )
        expired_product = baker.make_recipe(
            "registration.tests.utils.regulated_product",
            valid_from=f"{self.reporting_year.reporting_year + 5}-01-01",
        )

        result = ReportOperationService.get_report_operation_data_by_version_id(
            self.report_version.id
        )

        assert valid_product in result["all_regulated_products"]
        assert expired_product not in result["all_regulated_products"]

    def test_get_report_operation_data_by_version_id_returns_reported_product_ids(self):
        unregulated_product = baker.make_recipe(
            "registration.tests.utils.regulated_product", is_regulated=False
        )
        second_facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report", report_version=self.report_version
        )
        # Same regulated product reported in two facility reports is returned once
        for facility_report in [self.facility_report, second_facility_report]:
            baker.make_recipe(
                "reporting.tests.utils.report_product",
                report_version=self.report_version,
                facility_report=facility_report,
                product=self.regulated_product,
            )
        baker.make_recipe(
            "reporting.tests.utils.report_product",
            report_version=self.report_version,
            facility_report=self.facility_report,
            product=unregulated_product,
        )

        result = ReportOperationService.get_report_operation_data_by_version_id(
            self.report_version.id
        )

        assert result["reported_product_ids"] == [self.regulated_product.id]

    def test_get_report_operation_data_by_version_id_returns_reported_activity_ids(
        self,
    ):
        second_activity = baker.make_recipe("registration.tests.utils.activity")
        second_facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report", report_version=self.report_version
        )
        # Same activity reported in two facility reports is returned once
        for facility_report in [self.facility_report, second_facility_report]:
            baker.make_recipe(
                "reporting.tests.utils.report_activity",
                report_version=self.report_version,
                facility_report=facility_report,
                activity=self.activity,
            )
        # Activity reported in another report version is excluded
        other_report_version = baker.make_recipe("reporting.tests.utils.report_version")
        baker.make_recipe(
            "reporting.tests.utils.report_activity",
            report_version=other_report_version,
            facility_report=baker.make_recipe(
                "reporting.tests.utils.facility_report",
                report_version=other_report_version,
            ),
            activity=second_activity,
        )

        result = ReportOperationService.get_report_operation_data_by_version_id(
            self.report_version.id
        )

        assert result["reported_activity_ids"] == [self.activity.id]

    def test_update_report_service(self):
        self.operation.name = "New Operation Name"
        self.operation.registration_purpose = Operation.Purposes.REPORTING_OPERATION
        self.operation.save()

        ReportOperationService.update_report_operation(self.report_version.id)

        self.report_operation.refresh_from_db()
        assert self.report_operation.operation_name == "New Operation Name"
        assert (
            self.report_operation.registration_purpose
            == Operation.Purposes.REPORTING_OPERATION
        )
        assert self.report_operation.naics_code == self.operation.naics_code

    def test_update_report_operation_syncs_representatives_from_all_operator_contacts(
        self,
    ):
        operator = self.report_version.report.operator
        assigned_contact = baker.make_recipe(
            "registration.tests.utils.contact",
            operator=operator,
            first_name="Assigned",
            last_name="Rep",
        )
        unassigned_contact = baker.make_recipe(
            "registration.tests.utils.contact",
            operator=operator,
            first_name="Unassigned",
            last_name="Contact",
        )
        previously_selected_contact = baker.make_recipe(
            "registration.tests.utils.contact",
            operator=operator,
            first_name="Previously",
            last_name="Selected",
        )
        baker.make_recipe(
            "registration.tests.utils.contact",
            operator=baker.make_recipe("registration.tests.utils.operator"),
            first_name="Other",
            last_name="Operator",
        )
        self.operation.contacts.set([assigned_contact])
        baker.make_recipe(
            "reporting.tests.utils.report_operation_representative",
            report_version=self.report_version,
            representative_name=previously_selected_contact.get_full_name(),
            selected_for_report=True,
        )

        ReportOperationService.update_report_operation(self.report_version.id)

        reps = {
            rep.representative_name: rep.selected_for_report
            for rep in self.report_version.report_operation_representatives.all()
        }
        assert reps == {
            assigned_contact.get_full_name(): True,
            unassigned_contact.get_full_name(): False,
            previously_selected_contact.get_full_name(): True,
        }

        # Representatives are returned sorted by name, regardless of creation order
        names = [
            rep.representative_name
            for rep in ReportOperationService.get_report_operation_by_version_id(
                self.report_version.id
            )["report_operation_representatives"]
        ]
        assert names == ["Assigned Rep", "Previously Selected", "Unassigned Contact"]

    def test_update_report_service_creates_empty_report_products_for_unregulated_products(
        self,
    ):
        """Validate that calling the sync method creates empty report products for unregulated products"""
        unregulated_product = baker.make_recipe(
            "registration.tests.utils.regulated_product", is_regulated=False
        )
        self.report_operation.regulated_products.add(unregulated_product)

        assert not ReportProduct.objects.filter(
            report_version=self.report_version, product=unregulated_product
        ).exists()

        ReportOperationService.update_report_operation(self.report_version.id)

        assert ReportProduct.objects.filter(
            report_version=self.report_version, product=unregulated_product
        ).exists()

    def test_get_report_operation_by_version_id(self):
        self.report_operation.naics_code = self.operation.naics_code
        self.report_operation.save()

        result = ReportOperationService.get_report_operation_by_version_id(
            self.report_version.id
        )

        assert result["id"] == self.report_operation.id
        assert result["operation_id"] == self.operation.id
        assert result["operation_report_type"] == self.report_version.report_type
        assert result["operation_report_status"] == self.report_version.status
        assert self.representative in result["report_operation_representatives"]
        assert self.representative.id in result["operation_representative_name"]
        naics = self.operation.naics_code
        assert result["naics_code"] == f"{naics.naics_code} - {naics.naics_description}"
