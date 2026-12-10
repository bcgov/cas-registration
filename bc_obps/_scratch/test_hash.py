import random
import string
from datetime import datetime
from decimal import Decimal
from time import perf_counter

from django.db import transaction
from registration.models.activity import Activity
from registration.models.facility import Facility
from registration.models.facility_designated_operation_timeline import (
    FacilityDesignatedOperationTimeline,
)
from registration.models.naics_code import NaicsCode
from registration.models.operation import Operation
from registration.models.operation_designated_operator_timeline import (
    OperationDesignatedOperatorTimeline,
)
from registration.models.operator import Operator
from registration.models.regulated_product import RegulatedProduct
from registration.models.time_stamped_model import TimeStampedModel
from reporting.models.activity_json_schema import ActivityJsonSchema
from reporting.models.activity_source_type_json_schema import (
    ActivitySourceTypeJsonSchema,
)
from reporting.models.emission_category import EmissionCategory
from reporting.models.facility_report import FacilityReport
from reporting.models.fuel_type import FuelType
from reporting.models.gas_type import GasType
from reporting.models.methodology import Methodology
from reporting.models.report_activity import ReportActivity
from reporting.models.report_emission import ReportEmission
from reporting.models.report_emission_allocation import ReportEmissionAllocation
from reporting.models.report_fuel import ReportFuel
from reporting.models.report_methodology import ReportMethodology
from reporting.models.report_non_attributable_emissions import (
    ReportNonAttributableEmissions,
)
from reporting.models.report_product import ReportProduct
from reporting.models.report_product_emission_allocation import (
    ReportProductEmissionAllocation,
)
from reporting.models.report_raw_activity_data import ReportRawActivityData
from reporting.models.report_source_type import ReportSourceType
from reporting.models.report_unit import ReportUnit
from reporting.models.report_version import ReportVersion
from reporting.models.source_type import SourceType
from reporting.service.report_service import ReportService
from reporting.service.report_supplementary_version_service.report_supplementary_version_service import (
    ReportSupplementaryVersionService,
)
from reporting.service.review_changes_service import changes_detection

f = FacilityReport.objects.first()

timestamp_fields = [m.name for m in TimeStampedModel._meta.fields]

fields = [m.name for m in f._meta.fields]
m2m_fields = [m.name for m in f._meta.many_to_many]


@transaction.atomic
def create_lfo(facilities_count: int = 80):
    now = datetime.now()

    operator = Operator.objects.get(
        legal_name="Bravo Technologies - has parTNER operator - name from admin"
    )
    operation = Operation.objects.create(
        name=f"Test Operation {now.strftime('%Y%m%d_%H%M')}",
        type=Operation.Types.LFO,
        operator=operator,
        naics_code=NaicsCode.objects.first(),
        status=Operation.Statuses.REGISTERED,
        registration_purpose=Operation.Purposes.OBPS_REGULATED_OPERATION,
    )
    operation.regulated_products.set(
        RegulatedProduct.objects.filter(name="Cement equivalent")
    )
    operation.activities.set(Activity.objects.filter(slug="gsc_excluding_line_tracing"))

    OperationDesignatedOperatorTimeline.objects.create(
        operation=operation, operator=operator, start_date=datetime(2022, 1, 1)
    )

    for i in range(facilities_count):
        f = Facility.objects.create(
            name=f"Test Facility {i} ({operation.name})",
            operation=operation,
            type=Facility.Types.LARGE_FACILITY,
        )
        FacilityDesignatedOperationTimeline.objects.create(
            facility=f,
            operation=operation,
            start_date=datetime(2022, 1, 1),
        )

    report_version_id = ReportService.create_report(
        operation_id=operation.id, reporting_year=2025
    )

    fill_out_facilities(version_id=report_version_id)

    ReportVersion.objects.filter(id=report_version_id).update(
        is_latest_submitted=True, status=ReportVersion.ReportVersionStatus.Submitted
    )

    new_version = ReportSupplementaryVersionService.create_or_clone_report_version(
        report_version_id
    )

    for facility_report in new_version.facility_reports.all()[::20]:
        ReportEmission.objects.filter(
            report_source_type__report_activity__facility_report_id=facility_report.id
        ).update(json_data={"emission": 124, "equivalentEmission": 124.0})

        rrad = ReportRawActivityData.objects.get(facility_report_id=facility_report.id)
        rrad.json_data["sourceTypes"]["gscWithProductionOfUsefulEnergy"]["units"][0][
            "fuels"
        ][0]["emissions"][0]["emission"] = 124
        rrad.json_data["sourceTypes"]["gscWithProductionOfUsefulEnergy"]["units"][0][
            "fuels"
        ][0]["emissions"][0]["equivalentEmission"] = 124.0
        rrad.save()

    return new_version


def fill_out_facilities(version_id: int):

    report_version = ReportVersion.objects.get(id=version_id)
    facilities: list[Facility] = report_version.report.operation.facilities.all()

    activity = Activity.objects.get(slug="gsc_excluding_line_tracing")
    activity_base_schema = ActivityJsonSchema.objects.get(activity=activity)
    source_type = SourceType.objects.get(json_key="gscWithProductionOfUsefulEnergy")
    source_type_base_schema = ActivitySourceTypeJsonSchema.objects.get(
        activity=activity, source_type=source_type
    )

    product = RegulatedProduct.objects.get(name="Cement equivalent")

    for facility in facilities:
        facility_report = FacilityReport.objects.get(
            report_version_id=report_version.id,
            facility_id=facility.id,
        )

        ra = ReportActivity.objects.create(
            report_version_id=version_id,
            facility_report_id=facility_report.id,
            json_data={"gscWithProductionOfUsefulEnergy": True},
            activity_id=activity.id,
            activity_base_schema_id=activity_base_schema.id,
        )
        rst = ReportSourceType.objects.create(
            report_version_id=version_id,
            activity_source_type_base_schema_id=source_type_base_schema.id,
            report_activity_id=ra.id,
            source_type_id=source_type.id,
            json_data={},
        )
        ru = ReportUnit.objects.create(
            report_version_id=version_id,
            report_source_type_id=rst.id,
            type="Unit",
            json_data={"gscUnitName": "aaa", "gscUnitType": "Kiln"},
        )
        rf = ReportFuel.objects.create(
            report_version_id=version_id,
            report_source_type_id=rst.id,
            report_unit_id=ru.id,
            fuel_type=FuelType.objects.get(name="Diesel"),
            json_data={"fuelDescription": "fuel desc", "annualFuelAmount": 100},
        )
        re = ReportEmission.objects.create(
            report_version_id=version_id,
            report_source_type_id=rst.id,
            report_fuel_id=rf.id,
            gas_type=GasType.objects.get(chemical_formula="CO2"),
            json_data={"emission": 123, "equivalentEmission": 123.0},
        )
        re.emission_categories.set(
            EmissionCategory.objects.filter(
                category_name="Stationary fuel combustion emissions"
            )
        )
        ReportMethodology.objects.create(
            report_version_id=version_id,
            report_emission_id=re.id,
            methodology=Methodology.objects.get(name="Measured CC"),
            json_data={"fuelAnnualWeightedAverageCarbonContentWeightFraction": 1},
        )
        ReportRawActivityData.objects.create(
            report_version_id=version_id,
            facility_report_id=facility_report.id,
            activity=activity,
            json_data={
                "id": ra.id,
                "sourceTypes": {
                    "gscWithProductionOfUsefulEnergy": {
                        "units": [
                            {
                                "fuels": [
                                    {
                                        "fuelType": {
                                            "fuelName": "Diesel",
                                            "fuelClassification": "Non-biomass",
                                        },
                                        "emissions": [
                                            {
                                                "gasType": "CO2",
                                                "emission": 123,
                                                "methodology": {
                                                    "methodology": "Measured CC",
                                                    "fuelAnnualWeightedAverageCarbonContentWeightFraction": 1,
                                                },
                                                "equivalentEmission": 123.0,
                                            }
                                        ],
                                        "fuelDescription": "fuel desc",
                                        "annualFuelAmount": 100,
                                    }
                                ],
                                "gscUnitName": "aaa",
                                "gscUnitType": "Kiln",
                            }
                        ]
                    }
                },
                "gscWithProductionOfUsefulEnergy": True,
            },
        )

        rnae = ReportNonAttributableEmissions.objects.create(
            report_version_id=version_id,
            facility_report_id=facility_report.id,
            activity="Non attributable activity",
            source_type="Non attributable source type",
            emission_category_id=5,
        )
        rnae.gas_type.set(GasType.objects.filter(chemical_formula="CO2"))

        rp = ReportProduct.objects.create(
            report_version_id=version_id,
            facility_report_id=facility_report.id,
            product=product,
            annual_production=100,
            production_methodology=ReportProduct.ProductionMethodologyChoices.OBPS_CALCULATOR,
        )
        rea = ReportEmissionAllocation.objects.create(
            report_version_id=version_id,
            facility_report_id=facility_report.id,
            allocation_methodology=ReportEmissionAllocation.AllocationMethodologyChoices.CALCULATOR,
        )
        ReportProductEmissionAllocation.objects.create(
            report_version_id=version_id,
            report_product_id=rp.id,
            report_emission_allocation_id=rea.id,
            emission_category_id=5,
            allocated_quantity=Decimal("123"),
        )

        facility_report.is_completed = True
        facility_report.save()


def compute_hashes(version_id: int):
    start = perf_counter()

    r = ReportVersion.objects.get(id=version_id)
    for facility_report in r.facility_reports.all():
        h = changes_detection.changes_hash(facility_report.id)
        print(f"{facility_report.facility_name}: {h}")

    end = perf_counter()
    print(f"Time taken: {end - start:.4f} seconds")
