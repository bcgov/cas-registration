import hashlib
import json
from decimal import Decimal
from uuid import UUID

from common.models.base_model import BaseModel
from django.core.serializers.json import DjangoJSONEncoder
from django.db import models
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
from reporting.models.report_raw_activity_data import ReportRawActivityData
from reporting.models.report_source_type import ReportSourceType
from reporting.models.report_unit import ReportUnit
from reporting.models.report_version import ReportVersion

timestamp_fields = [m.name for m in TimeStampedModel._meta.fields]
ignored_fields = ["id", "is_completed", *timestamp_fields]


def collect_fields(model: BaseModel) -> str:

    fields = [
        f
        for f in model._meta.fields
        if f.name not in ignored_fields and not isinstance(f, models.ForeignKey)
    ]
    m2m_fields = model._meta.many_to_many

    # Django serializer handles UUID and Decimal fields natively
    return DjangoJSONEncoder().encode(
        {
            **{field.name: field.value_from_object(model) for field in fields},
            **{
                field.name: [v.id for v in field.value_from_object(model)]
                for field in m2m_fields
            },
        },
    )


def changes_hash(facility_report_id: int) -> str:

    facility_report = FacilityReport.objects.get(id=facility_report_id)

    # Raw data has everything:
    # report activity, source type, unit, fuel, emissions, methodologies
    # we order by foreign keys to static records as much as possible so we can compare even if records got jumbled

    all_report_raw_activity_records = ReportRawActivityData.objects.filter(
        facility_report_id=facility_report_id
    ).order_by("activity_id")

    all_report_non_attributable_emissions = (
        ReportNonAttributableEmissions.objects.filter(
            facility_report_id=facility_report_id
        ).order_by("id")
    )
    all_report_products = ReportProduct.objects.filter(
        facility_report_id=facility_report_id
    ).order_by("product_id")
    all_report_emission_allocations = ReportEmissionAllocation.objects.filter(
        facility_report_id=facility_report_id
    ).order_by("id")
    all_report_product_emission_allocations = (
        ReportProductEmissionAllocation.objects.filter(
            report_emission_allocation__facility_report_id=facility_report_id
        ).order_by("report_product__product_id", "emission_category_id")
    )

    serialized = " ".join(
        [
            collect_fields(facility_report),
            *[collect_fields(rrad) for rrad in all_report_raw_activity_records],
            *[collect_fields(rnae) for rnae in all_report_non_attributable_emissions],
            *[collect_fields(rp) for rp in all_report_products],
            *[collect_fields(rea) for rea in all_report_emission_allocations],
            *[collect_fields(rpea) for rpea in all_report_product_emission_allocations],
        ]
    )

    return hashlib.sha256(serialized.encode()).hexdigest()


def compare_report_versions(a: int, b: int) -> dict[str, str]:

    report_versions = {rv.id: rv for rv in ReportVersion.objects.filter(id__in=[a, b])}

    facility_reports_a = {
        fr.facility_id: fr for fr in report_versions[a].facility_reports.all()
    }
    facility_reports_b = {
        fr.facility_id: fr for fr in report_versions[b].facility_reports.all()
    }

    facilities_a = set(facility_reports_a.keys())
    facilities_b = set(facility_reports_b.keys())

    added_or_removed = facilities_a.symmetric_difference(facilities_b)
    common = facilities_a.intersection(facilities_b)

    diffs_found = {str(fid): "Added or removed" for fid in added_or_removed}

    for facility_id in common:
        hash_a = changes_hash(facility_reports_a[facility_id].id)
        hash_b = changes_hash(facility_reports_b[facility_id].id)
        if hash_a != hash_b:
            diffs_found[str(facility_id)] = (
                f"{hash_a} {hash_b}     - {facility_reports_a[facility_id].facility_name}"
            )

    return diffs_found
