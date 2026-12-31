from registration.models.operation import Operation
from reporting.models.facility_report import FacilityReport
from reporting.models.report_emission_allocation import ReportEmissionAllocation
from reporting.models.report_version import ReportVersion
from reporting.service.report_emission_allocation_service import (
    ReportEmissionAllocationService,
)
from reporting.service.report_validation.report_validation_error import (
    ErrorContext,
    ReportValidationError,
    ReportValidationErrorKey,
    Severity,
)
from reporting.service.report_validation.report_validation_tags import ValidationTags

TAGS = [ValidationTags.REPORT_VALIDATION, ValidationTags.ON_SUBMIT]


def validate(report_version: ReportVersion) -> dict[str, ReportValidationError]:
    """
    Validates emission allocation data for all facility reports associated with a given report version.

    For each facility report, checks that the sum of allocated emission quantities for each product category
    matches the reported emission total, unless the allocation methodology is "Not applicable".
    Returns a dictionary of errors keyed by facility and emission category if mismatches are found.

    This validation only applies to regulated operations.

    Args:
        report_version (ReportVersion): The report version to validate.

    Returns:
        dict[str, ReportValidationError]: A dictionary of validation errors, keyed by facility and category.
    """
    errors: dict[str, ReportValidationError] = {}

    # Only validate for regulated operations
    if report_version.report_operation.registration_purpose not in [
        Operation.Purposes.OBPS_REGULATED_OPERATION,
        Operation.Purposes.OPTED_IN_OPERATION,
        Operation.Purposes.NEW_ENTRANT_OPERATION,
    ]:
        return errors

    facility_reports = FacilityReport.objects.filter(report_version=report_version)

    for fr in facility_reports:
        emission_data = ReportEmissionAllocationService.get_emission_allocation_data(
            report_version.id, fr.facility_id
        )
        if (
            emission_data.allocation_methodology
            != ReportEmissionAllocation.AllocationMethodologyChoices.NOT_APPLICABLE
        ):
            for category in emission_data.report_product_emission_allocations:
                total_allocated = sum(
                    product.allocated_quantity for product in category.products
                )
                if total_allocated != category.emission_total:
                    errors[
                        f"allocation_mismatch_facility_{fr.facility_id}_category_{category.emission_category_id}"
                    ] = ReportValidationError(
                        Severity.ERROR,
                        f"Emissions reported for {fr.facility_name} in '{category.emission_category_name}' category do not match emissions allocated on the Allocation of Emissions page.",
                        key=ReportValidationErrorKey.ALLOCATION_MISMATCH,
                        context=ErrorContext(
                            report_version_id=report_version.id,
                            facility_id=fr.facility_id,
                            facility_name=fr.facility_name,
                            emission_category_id=category.emission_category_id,
                            emission_category_name=category.emission_category_name,
                        ),
                    )
    return errors
