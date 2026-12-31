from typing import Any

from django.db.models import QuerySet
from ninja import ModelSchema
from pydantic import ConfigDict
from registration.models import Operation
from reporting.models import (
    EmissionCategory,
    FacilityReport,
    ReportActivity,
    ReportAdditionalData,
    ReportComplianceSummary,
    ReportComplianceSummaryProduct,
    ReportElectricityImportData,
    ReportEmissionAllocation,
    ReportNewEntrant,
    ReportNewEntrantEmission,
    ReportNewEntrantProduction,
    ReportNonAttributableEmissions,
    ReportOperation,
    ReportPersonResponsible,
    ReportProduct,
    ReportProductEmissionAllocation,
    ReportRawActivityData,
    ReportVersion,
)
from reporting.schema.compliance_data import (
    ComplianceDataSchemaOut,
    ComplianceSummaryDataSchemaOut,
)
from reporting.schema.emission_category import EmissionSummarySchemaOut
from reporting.schema.report_emission_allocation import (
    ReportEmissionAllocationSchemaOut,
)
from reporting.service.compliance_service import ComplianceService
from reporting.service.compliance_service.compliance_service import ComplianceData
from reporting.service.data_access_service.cached_data_access_service import (
    ReportingFieldDataAccessService,
    SourceTypeDataAccessService,
)
from reporting.service.data_access_service.fuel_service import FuelTypeDataAccessService
from reporting.service.emission_category_service import EmissionCategoryService
from reporting.service.report_emission_allocation_service import (
    ReportEmissionAllocationData,
    ReportEmissionAllocationService,
)


def _is_electricity_import(obj: ReportVersion) -> bool:
    return (
        obj.report_operation.registration_purpose
        == Operation.Purposes.ELECTRICITY_IMPORT_OPERATION
    )


def _is_reporting_only(obj: ReportVersion) -> bool:
    return (
        obj.report_operation.registration_purpose
        == Operation.Purposes.REPORTING_OPERATION
    )


class EmissionCategorySchema(ModelSchema):
    class Meta:
        model = EmissionCategory
        fields = ["category_name", "category_type"]


class ReportProductSchema(ModelSchema):
    name: str
    unit: str

    @staticmethod
    def resolve_name(obj: ReportProduct) -> str | None:
        return obj.product.name if obj.product.name else None

    @staticmethod
    def resolve_unit(obj: ReportProduct) -> str | None:
        return obj.product.unit if obj.product.unit else None

    class Meta:
        model = ReportProduct
        fields = ["product"]


class ReportProductEmissionAllocationSchema(ModelSchema):
    report_product: ReportProductSchema
    emission_category: EmissionCategorySchema
    products: dict[str, ReportProductSchema] = {}

    @staticmethod
    def resolve_products(
        obj: ReportProductEmissionAllocation,
    ) -> ReportProduct | None:
        product = getattr(obj, "product", None)
        return product

    class Meta:
        model = ReportProductEmissionAllocation
        fields = ["report_product", "emission_category", "allocated_quantity"]


class ReportComplianceSummarySchema(ModelSchema):
    class Meta:
        model = ReportComplianceSummary
        fields = "__all__"


class ReportEmissionAllocationSchema(ModelSchema):
    report_product_emission_allocations: dict[
        str, ReportProductEmissionAllocationSchema
    ] = {}
    report_product_emission_allocation_totals: dict[str, ReportProductSchema] = {}

    @staticmethod
    def resolve_report_product_emission_allocations(
        obj: ReportEmissionAllocation,
    ) -> dict[str, ReportProductEmissionAllocation]:
        allocations = obj.reportproductemissionallocation_records.all()
        return {
            allocation.emission_category.category_name: allocation
            for allocation in allocations
        }

    @staticmethod
    def resolve_report_product_emission_allocation_totals(
        obj: ReportEmissionAllocation,
    ) -> dict[str, ReportProduct]:
        totals = getattr(obj, "allocation_totals", [])
        return {
            f"product:{total.product_name}"
            if hasattr(total, "product_name")
            else f"total_{total.id}": total
            for total in totals
        }

    class Meta:
        model = ReportEmissionAllocation
        fields = ["allocation_methodology", "allocation_other_methodology_description"]


def get_reporting_field_display_titles() -> dict[str, str]:
    field_titles: dict[str, str] = {}

    for reporting_field in ReportingFieldDataAccessService.get_all():
        display_title = (
            reporting_field.field_display_title or reporting_field.field_name
        )

        # Main reporting field
        field_titles[reporting_field.slug] = display_title

        # Generated "...FieldUnits" companion field
        field_titles[f"{reporting_field.slug}FieldUnits"] = f"{display_title} Units"

    return field_titles


def add_methodology_display_titles(
    value: Any,
    field_titles: dict[str, str],
) -> Any:
    if isinstance(value, dict):
        updated = {
            key: add_methodology_display_titles(child_value, field_titles)
            for key, child_value in value.items()
        }

        # Detect methodology blocks
        if "methodology" in updated and isinstance(updated["methodology"], str):
            display_titles = {
                key: field_titles[key] for key in updated if key in field_titles
            }

            if display_titles:
                updated["_field_display_titles"] = display_titles

        return updated

    if isinstance(value, list):
        return [add_methodology_display_titles(item, field_titles) for item in value]

    return value


def _collect_fuel_names(value: Any, fuel_names: set[str]) -> None:
    if isinstance(value, dict):
        fuel_type = value.get("fuelType")
        if isinstance(fuel_type, dict) and fuel_type.get("fuelName"):
            fuel_names.add(fuel_type["fuelName"])
        for child_value in value.values():
            _collect_fuel_names(child_value, fuel_names)
    elif isinstance(value, list):
        for item in value:
            _collect_fuel_names(item, fuel_names)


def _apply_fuel_units(value: Any, fuel_units: dict[str, str]) -> Any:
    if isinstance(value, dict):
        updated = {
            key: _apply_fuel_units(child_value, fuel_units)
            for key, child_value in value.items()
        }
        fuel_type = updated.get("fuelType")
        if isinstance(fuel_type, dict):
            fuel_unit = fuel_units.get(fuel_type.get("fuelName", ""))
            if fuel_unit:
                updated["fuelType"] = {**fuel_type, "fuelUnit": fuel_unit}
        return updated

    if isinstance(value, list):
        return [_apply_fuel_units(item, fuel_units) for item in value]

    return value


def get_fuel_units(value: Any) -> dict[str, str]:
    """
    Returns a fuel name -> unit map for every fuel referenced in the given json.
    """
    fuel_names: set[str] = set()
    _collect_fuel_names(value, fuel_names)
    if not fuel_names:
        return {}

    return {
        fuel.name: fuel.unit
        for fuel in FuelTypeDataAccessService.get_fuels()
        if fuel.name in fuel_names
    }


def add_fuel_units(value: Any, fuel_units: dict[str, str] | None = None) -> Any:
    """
    Adds `fuelUnit` to every `fuelType` object in raw activity json using a prebuilt `fuel_units` map
    """
    if fuel_units is None:
        fuel_units = get_fuel_units(value)
    if not fuel_units:
        return value

    return _apply_fuel_units(value, fuel_units)


FUEL_UNITS_ATTR = "_fuel_units"


def remove_record_ids(value: Any) -> Any:
    """
    Removes the database ids stored in raw activity json. They are regenerated every time
    an activity is saved, so they would show up as changes when comparing report versions
    """
    if isinstance(value, dict):
        return {
            key: remove_record_ids(child_value)
            for key, child_value in value.items()
            if key != "id"
        }

    if isinstance(value, list):
        return [remove_record_ids(item) for item in value]

    return value


class ReportRawActivityDataSchema(ModelSchema):
    activity: str
    source_types: dict

    @staticmethod
    def resolve_activity(obj: ReportRawActivityData) -> str | None:
        return obj.activity.name if obj.activity else None

    @staticmethod
    def resolve_source_types(obj: ReportRawActivityData) -> dict:
        json_data = remove_record_ids(obj.json_data)

        field_titles = get_reporting_field_display_titles()

        json_data = add_methodology_display_titles(json_data, field_titles)
        json_data = add_fuel_units(json_data, getattr(obj, FUEL_UNITS_ATTR, None))

        source_type_section = json_data.get("sourceTypes", {})
        source_type_section_keys = set(source_type_section.keys())

        resolved_source_types = {}
        for key, value in source_type_section.items():
            source_type = next(
                (
                    st
                    for st in SourceTypeDataAccessService.get_all()
                    if st.json_key == key
                ),
                None,
            )
            resolved_source_types[source_type.name if source_type else key] = value

        source_type_json_keys = {
            st.json_key
            for st in SourceTypeDataAccessService.get_all()
            if st.json_key in json_data
        }
        _excluded = (
            {"sourceTypes", "activity", "activityId"}
            | source_type_json_keys
            | source_type_section_keys
        )
        other_data = {k: v for k, v in json_data.items() if k not in _excluded}
        return {**resolved_source_types, **other_data}

    class Meta:
        model = ReportRawActivityData
        fields = ["activity"]


class ReportOperationSchema(ModelSchema):
    activities: str
    regulated_products: str
    representatives: str
    report_type: str
    naics_code: str | None = None

    @staticmethod
    def resolve_representatives(obj: ReportOperation) -> str:
        return "; ".join(
            rep.representative_name
            for rep in obj.report_version.report_operation_representatives.all()
            if rep.selected_for_report
        )

    @staticmethod
    def resolve_activities(obj: ReportOperation) -> str:
        return "; ".join(activity.name for activity in obj.activities.all())

    @staticmethod
    def resolve_regulated_products(obj: ReportOperation) -> str:
        return "; ".join(product.name for product in obj.regulated_products.all())

    @staticmethod
    def resolve_report_type(obj: ReportOperation) -> str:
        return obj.report_version.report_type if obj.report_version else ""

    @staticmethod
    def resolve_naics_code(obj: ReportOperation) -> str | None:
        naics = obj.naics_code
        return f"{naics.naics_code} - {naics.naics_description}" if naics else None

    class Meta:
        model = ReportOperation
        fields = [
            "operator_legal_name",
            "operator_trade_name",
            "operation_name",
            "operation_type",
            "operation_bcghgid",
            "bc_obps_regulated_operation_id",
            "registration_purpose",
        ]


class ReportProductionDataSchema(ModelSchema):
    product: str
    unit: str

    @staticmethod
    def resolve_product(obj: ReportProduct) -> str | None:
        return obj.product.name if obj.product else None

    @staticmethod
    def resolve_unit(obj: ReportProduct) -> str | None:
        return obj.product.unit if obj.product else None

    class Meta:
        model = ReportProduct
        fields = [
            "annual_production",
            "product",
            "annual_production",
            "production_data_jan_mar",
            "production_data_apr_dec",
            "production_methodology",
            "production_methodology_description",
            "storage_quantity_start_of_period",
            "storage_quantity_end_of_period",
            "quantity_sold_during_period",
            "quantity_throughput_during_period",
        ]


class ReportActivitySchema(ModelSchema):
    class Meta:
        model = ReportActivity
        fields = [
            "json_data",
            "activity",
            "activity_base_schema",
            "report_version",
            "facility_report",
        ]


class ReportNonAttributableEmissionSchema(ModelSchema):
    gas_type: str
    emission_category: str

    @staticmethod
    def resolve_gas_type(obj: ReportNonAttributableEmissions) -> str:
        return ", ".join(gt.chemical_formula for gt in obj.gas_type.all())

    @staticmethod
    def resolve_emission_category(obj: ReportNonAttributableEmissions) -> str | None:
        return obj.emission_category.category_name if obj.emission_category else None

    class Meta:
        model = ReportNonAttributableEmissions
        fields = ["gas_type", "emission_category", "activity", "source_type"]


class FacilityReportSchema(ModelSchema):
    activity_data: dict[str, ReportRawActivityDataSchema] = {}
    report_products: dict[str, ReportProductionDataSchema] = {}
    reportnonattributableemissions_records: list[
        ReportNonAttributableEmissionSchema
    ] = []
    emission_summary: EmissionSummarySchemaOut | None = None
    report_emission_allocation: ReportEmissionAllocationSchemaOut | None = None

    @staticmethod
    def resolve_activity_data(obj: FacilityReport) -> dict[str, ReportRawActivityData]:
        activities = list(obj.reportrawactivitydata_records.all())
        fuel_units = get_fuel_units([activity.json_data for activity in activities])
        for activity in activities:
            setattr(activity, FUEL_UNITS_ATTR, fuel_units)

        return {activity.activity.name: activity for activity in activities}

    @staticmethod
    def resolve_field_display_titles(obj: FacilityReport) -> dict[str, str]:
        return get_reporting_field_display_titles()

    @staticmethod
    def resolve_report_products(obj: FacilityReport) -> dict[str, ReportProduct]:
        return {
            report_product.product.name: report_product
            for report_product in obj.report_products.all()
            if report_product.product.is_regulated
        }

    @staticmethod
    def resolve_emission_summary(obj: FacilityReport) -> Any | None:
        return EmissionCategoryService.get_facility_emission_summary_form_data(obj)

    @staticmethod
    def resolve_report_emission_allocation(
        obj: FacilityReport,
    ) -> ReportEmissionAllocationData:
        return ReportEmissionAllocationService.get_emission_allocation_data(obj)

    class Meta:
        model = FacilityReport
        fields = [
            "facility",
            "facility_name",
            "facility_type",
            "facility_bcghgid",
        ]


class ReportPersonResponsibleOut(ModelSchema):
    model_config = ConfigDict(populate_by_name=True)

    @staticmethod
    def resolve_phone_number(obj: ReportPersonResponsible) -> str:
        return str(obj.phone_number)

    class Meta:
        model = ReportPersonResponsible
        fields = [
            "street_address",
            "municipality",
            "province",
            "postal_code",
            "first_name",
            "phone_number",
            "last_name",
            "email",
            "position_title",
            "business_role",
            "report_version",
        ]


class ReportAdditionalDataSchema(ModelSchema):
    class Meta:
        model = ReportAdditionalData
        fields = [
            "capture_emissions",
            "emissions_on_site_use",
            "emissions_on_site_sequestration",
            "emissions_off_site_transfer",
            "electricity_generated",
        ]


class ReportNewEntrantEmissionSchema(ModelSchema):
    emission_category: str
    category_type: str
    emission: float

    @staticmethod
    def resolve_emission_category(obj: ReportNewEntrantEmission) -> str | None:
        return obj.emission_category.category_name if obj.emission_category else None

    @staticmethod
    def resolve_category_type(obj: ReportNewEntrantEmission) -> str | None:
        return obj.emission_category.category_type if obj.emission_category else None

    class Meta:
        model = ReportNewEntrantEmission
        fields = ["emission_category", "emission"]


class ReportProductionSchema(ModelSchema):
    product: str
    unit: str
    production_amount: float

    @staticmethod
    def resolve_product(obj: ReportNewEntrantProduction) -> str | None:
        return obj.product.name if obj.product else None

    @staticmethod
    def resolve_unit(obj: ReportNewEntrantProduction) -> str | None:
        return obj.product.unit if obj.product else None

    class Meta:
        model = ReportNewEntrantProduction
        fields = ["product", "production_amount"]


class ReportComplianceSummaryProductSchema(ModelSchema):
    class Meta:
        model = ReportComplianceSummaryProduct
        fields = "__all__"


class ReportNewEntrantSchema(ModelSchema):
    report_new_entrant_emission: dict[str, ReportNewEntrantEmissionSchema] = {}
    productions: dict[str, ReportProductionSchema] = {}

    @staticmethod
    def resolve_report_new_entrant_emission(
        obj: ReportNewEntrant,
    ) -> dict[str, ReportNewEntrantEmission]:
        return {
            e.emission_category.category_name: e
            for e in obj.report_new_entrant_emission.all()
        }

    @staticmethod
    def resolve_productions(
        obj: ReportNewEntrant,
    ) -> dict[str, ReportNewEntrantProduction]:
        return {p.product.name: p for p in obj.productions.all()}

    class Meta:
        model = ReportNewEntrant
        fields = [
            "authorization_date",
            "first_shipment_date",
            "new_entrant_period_start",
            "assertion_statement",
        ]


class ReportElectricityImportDataSchema(ModelSchema):
    class Meta:
        model = ReportElectricityImportData
        fields = [
            "import_specified_electricity",
            "import_specified_emissions",
            "import_unspecified_electricity",
            "import_unspecified_emissions",
            "export_specified_electricity",
            "export_specified_emissions",
            "export_unspecified_electricity",
            "export_unspecified_emissions",
            "canadian_entitlement_electricity",
            "canadian_entitlement_emissions",
        ]


class FacilityReportLFOSchema(ModelSchema):
    class Meta:
        model = FacilityReport
        fields = ["facility", "facility_name", "id"]


class BaseReportVersionSchema(ModelSchema):
    report_operation: ReportOperationSchema | None = None
    report_person_responsible: ReportPersonResponsibleOut | None = None
    report_compliance_summary: ComplianceDataSchemaOut | None = None
    report_additional_data: ReportAdditionalDataSchema | None = None
    report_electricity_import_data: list[ReportElectricityImportDataSchema] = []
    report_new_entrant: list[ReportNewEntrantSchema] = []
    operation_emission_summary: EmissionSummarySchemaOut | None = None
    is_supplementary_report: bool | None = None
    reporting_year: int

    @staticmethod
    def resolve_reporting_year(obj: ReportVersion) -> int:
        return obj.report.reporting_year_id

    @staticmethod
    def resolve_report_electricity_import_data(
        obj: ReportVersion,
    ) -> QuerySet[ReportElectricityImportData]:
        return obj.report_electricity_import_data.all()

    @staticmethod
    def resolve_report_new_entrant(obj: ReportVersion) -> QuerySet[ReportNewEntrant]:
        return obj.report_new_entrant.all()

    @staticmethod
    def resolve_report_compliance_summary(
        obj: ReportVersion,
    ) -> ComplianceData | None:
        if _is_electricity_import(obj) or _is_reporting_only(obj):
            return None
        data = ComplianceService.get_calculated_compliance_data(obj.id)

        return data if data else None

    @staticmethod
    def resolve_operation_emission_summary(obj: ReportVersion) -> dict | None:
        if obj.report_operation.operation_type == Operation.Types.LFO:
            return EmissionCategoryService.get_operation_emission_summary_form_data(
                obj.id
            )
        return None

    @staticmethod
    def resolve_is_supplementary_report(obj: ReportVersion) -> bool:
        return obj.id != min([v.id for v in obj.report.report_versions.all()])

    class Meta:
        model = ReportVersion
        fields = ["report_type", "is_latest_submitted", "reason_for_change", "status"]


class FinalReviewVersionSchema(BaseReportVersionSchema):
    facility_reports: (
        dict[str, FacilityReportSchema] | list[FacilityReportLFOSchema]
    ) = {}
    # override of report_compliance_summary in BaseReportVersionSchema - includes calculation breakdown
    report_compliance_summary: ComplianceSummaryDataSchemaOut | None = None

    @staticmethod
    def resolve_facility_reports(
        obj: ReportVersion,
    ) -> dict[str, FacilityReport] | list[FacilityReport]:
        if obj.report_operation.operation_type == Operation.Types.EIO:
            return {}
        if obj.report_operation.operation_type == Operation.Types.LFO:
            return list(obj.facility_reports.all())

        facility = next(iter(obj.facility_reports.all()), None)
        return {facility.facility_name: facility} if facility else {}

    @staticmethod
    def resolve_report_compliance_summary(
        obj: ReportVersion,
    ) -> ComplianceData | None:
        if _is_electricity_import(obj) or _is_reporting_only(obj):
            return None
        data = ComplianceService.get_calculated_compliance_data(
            obj.id, include_emissions_attributable_for_compliance_totals=True
        )
        return data if data else None


class ReviewChangesVersionSchema(BaseReportVersionSchema):
    facility_reports: dict[str, FacilityReportSchema] = {}

    @staticmethod
    def resolve_facility_reports(obj: ReportVersion) -> dict[str, FacilityReport]:
        return {
            facility.facility_name: facility for facility in obj.facility_reports.all()
        }
