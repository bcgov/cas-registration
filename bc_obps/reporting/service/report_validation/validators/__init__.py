# Example:
# from . import example_validator

from . import (
    mandatory_verification_statement,
    operation_boroid_presence,
    report_attachments_are_scanned,
    # report_activity_json_validation,  # Suspended as part of https://github.com/bcgov/cas-registration/issues/4873
    report_data_by_fuel_type_validator,
    report_emission_allocation_other_excluded_category,
    report_emission_allocation_validator,
    report_fuel_has_amount,
    report_regulated_product_presence,
    reporting_configuration_validator,
    supplementary_report_attachments_confirmation,
    supplementary_report_version_change,
    report_regulated_product_presence,
    report_emission_allocation_over_allocated_to_excluded,
)
from .required_fields import (
    required_fields_report_activity_data,
    required_fields_report_additional_data,
    required_fields_report_electricity_import_data,
    required_fields_report_emission_allocation,
    required_fields_report_new_entrant_information,
    required_fields_report_non_attributable_emissions,
    required_fields_report_operation_information,
    required_fields_report_person_responsible,
    required_fields_report_production_data,
    required_fields_report_review_facilities,
    required_fields_report_review_facility_information,
)

__all__ = [
    # Example:
    # "example_validator",
    "operation_boroid_presence",
    "mandatory_verification_statement",
    "report_attachments_are_scanned",
    "supplementary_report_version_change",
    "supplementary_report_attachments_confirmation",
    # "report_activity_json_validation", # Suspended as part of https://github.com/bcgov/cas-registration/issues/4873
    "report_emission_allocation_validator",
    "report_emission_allocation_other_excluded_category",
    "report_data_by_fuel_type_validator",
    "report_regulated_product_presence",
    "reporting_configuration_validator",
    "report_fuel_has_amount",
    "required_fields_report_operation_information",
    "required_fields_report_person_responsible",
    "required_fields_report_activity_data",
    "required_fields_report_review_facilities",
    "required_fields_report_review_facility_information",
    "required_fields_report_non_attributable_emissions",
    "required_fields_report_production_data",
    "required_fields_report_emission_allocation",
    "required_fields_report_additional_data",
    "required_fields_report_new_entrant_information",
    "required_fields_report_electricity_import_data",
    "report_emission_allocation_over_allocated_to_excluded",
]
