import pytest
from django.test import TestCase
from model_bakery.baker import make_recipe
from reporting.service.report_validation.report_validation_error import (
    ReportValidationError,
    ReportValidationErrorKey,
    Severity,
)
from reporting.service.report_validation.validators import (
    report_emission_allocation_over_allocated_to_excluded,
)


@pytest.mark.django_db
class TestReportEmissionOverAllocatedToExcludedValidator(TestCase):
    """Tests for the report_fuel_has_amount validator"""

    def setUp(self):
        """Set up test infrastructure"""
        self.validator_under_test = (
            report_emission_allocation_over_allocated_to_excluded
        )

        self.facility = make_recipe(
            "registration.tests.utils.facility",
            id="00000000-0000-0000-0000-000000000123",
        )
        self.report_version = make_recipe("reporting.tests.utils.report_version")
        self.facility_report = make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=self.report_version,
            facility_name="Test Facility",
            facility=self.facility,
        )

        self.product_1 = make_recipe(
            "registration.tests.utils.regulated_product",
            is_regulated=True,
            name="test product 1",
        )
        self.product_2 = make_recipe(
            "registration.tests.utils.regulated_product",
            is_regulated=True,
            name="test product 2",
        )

        self.included_cat = make_recipe(
            "reporting.tests.utils.emission_category",
            category_type="basic",
            category_name="Test Included Category",
        )
        self.excluded_cat = make_recipe(
            "reporting.tests.utils.emission_category",
            category_type="fuel_excluded",
            category_name="Test Fuel Excluded Category",
        )

        self.report_product_1 = make_recipe(
            "reporting.tests.utils.report_product",
            id=1,
            product=self.product_1,
            facility_report=self.facility_report,
        )

        self.report_product_2 = make_recipe(
            "reporting.tests.utils.report_product",
            id=2,
            product=self.product_2,
            facility_report=self.facility_report,
        )

        self.basic_allocation_to_product = make_recipe(
            "reporting.tests.utils.report_product_emission_allocation",
            report_version=self.report_version,
            report_product=self.report_product_1,
            emission_category=self.included_cat,
            allocated_quantity=1000,
        )

    def test_throws_error_with_invaid_allocation(self) -> None:

        make_recipe(
            "reporting.tests.utils.report_product_emission_allocation",
            report_version=self.report_version,
            report_product=self.report_product_2,
            emission_category=self.excluded_cat,
            allocated_quantity=1000,
        )

        result = self.validator_under_test.validate(self.report_version)
        error_identifier = "product_excluded_emission_over_allocation_00000000-0000-0000-0000-000000000123_2"

        assert len(result) == 1
        assert isinstance(result[error_identifier], ReportValidationError)
        assert result[error_identifier].severity == Severity.ERROR
        assert (
            result[error_identifier].key
            == ReportValidationErrorKey.PRODUCT_EXCLUDED_EMISSION_OVER_ALLOCATION
        )
        assert (
            result[error_identifier].message
            == """The total excluded emissions allocated to 'test product 2' for facility 'Test Facility' exceeds the total emissions allocated to 'test product 2' in non-excluded categories """
        )

    def test_does_not_throw_error_with_vaid_allocation(self) -> None:

        make_recipe(
            "reporting.tests.utils.report_product_emission_allocation",
            report_version=self.report_version,
            report_product=self.report_product_1,
            emission_category=self.excluded_cat,
            allocated_quantity=1000,
        )

        result = self.validator_under_test.validate(self.report_version)
        assert result == {}
