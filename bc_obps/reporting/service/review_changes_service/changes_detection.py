import hashlib
import json
from decimal import Decimal
from uuid import UUID

from common.models.base_model import BaseModel
from django.db.models import F, OuterRef
from django.db.models.deletion import Collector
from mypyc.primitives.str_ops import str_eq
from registration.models.time_stamped_model import TimeStampedModel
from reporting.models.facility_report import FacilityReport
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
from reporting.models.report_source_type import ReportSourceType
from reporting.models.report_unit import ReportUnit


def custom_serialize(obj: object) -> str:
    if isinstance(obj, UUID):
        return str(obj)
    if isinstance(obj, Decimal):
        return str(obj)
    raise TypeError(f"Object of type {type(obj).__name__} is not serializable")


def collect_fields(model: BaseModel) -> str:
    timestamp_fields = [m.name for m in TimeStampedModel._meta.fields]

    fields = [f for f in model._meta.fields if f.name not in timestamp_fields]
    m2m_fields = model._meta.many_to_many

    return json.dumps(
        {
            **{field.name: field.value_from_object(model) for field in fields},
            **{
                field.name: [v.id for v in field.value_from_object(model)]
                for field in m2m_fields
            },
        },
        default=custom_serialize,
    )


def changes_hash(facility_report_id: int) -> str:

    facility_report = FacilityReport.objects.get(id=facility_report_id)

    all_report_activities = ReportActivity.objects.filter(
        facility_report_id=facility_report_id
    ).order_by("id")
    all_report_source_types = ReportSourceType.objects.filter(
        report_activity__facility_report_id=facility_report_id
    ).order_by("id")
    all_report_units = ReportUnit.objects.filter(
        report_source_type__report_activity__facility_report_id=facility_report_id
    ).order_by("id")
    all_report_fuels = ReportFuel.objects.filter(
        report_source_type__report_activity__facility_report_id=facility_report_id
    ).order_by("id")
    all_report_emissions = ReportEmission.objects.filter(
        report_source_type__report_activity__facility_report_id=facility_report_id
    ).order_by("id")
    all_report_methodologies = ReportMethodology.objects.filter(
        report_emission__report_source_type__report_activity__facility_report_id=facility_report_id
    ).order_by("id")
    all_report_non_attributable_emissions = (
        ReportNonAttributableEmissions.objects.filter(
            facility_report_id=facility_report_id
        ).order_by("id")
    )
    all_report_products = ReportProduct.objects.filter(
        facility_report_id=facility_report_id
    ).order_by("id")
    all_report_emission_allocations = ReportEmissionAllocation.objects.filter(
        facility_report_id=facility_report_id
    ).order_by("id")
    all_report_product_emission_allocations = (
        ReportProductEmissionAllocation.objects.filter(
            report_emission_allocation__facility_report_id=facility_report_id
        ).order_by("id")
    )

    hashes = "".join(
        [
            collect_fields(facility_report),
            *[collect_fields(ra) for ra in all_report_activities],
            *[collect_fields(rst) for rst in all_report_source_types],
            *[collect_fields(ru) for ru in all_report_units],
            *[collect_fields(rf) for rf in all_report_fuels],
            *[collect_fields(re) for re in all_report_emissions],
            *[collect_fields(rm) for rm in all_report_methodologies],
            *[collect_fields(rnae) for rnae in all_report_non_attributable_emissions],
            *[collect_fields(rp) for rp in all_report_products],
            *[collect_fields(rea) for rea in all_report_emission_allocations],
            *[collect_fields(rpea) for rpea in all_report_product_emission_allocations],
        ]
    )

    return hashlib.sha256(hashes.encode()).hexdigest()
