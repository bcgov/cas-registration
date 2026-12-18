import hashlib
from uuid import UUID

from common.models.base_model import BaseModel
from django.core.serializers.json import DjangoJSONEncoder
from django.db import models
from registration.models.time_stamped_model import TimeStampedModel
from reporting.models.facility_report import FacilityReport
from reporting.models.report_emission_allocation import ReportEmissionAllocation
from reporting.models.report_non_attributable_emissions import (
    ReportNonAttributableEmissions,
)
from reporting.models.report_product import ReportProduct
from reporting.models.report_product_emission_allocation import (
    ReportProductEmissionAllocation,
)
from reporting.models.report_raw_activity_data import ReportRawActivityData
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

    data = DjangoJSONEncoder().encode(
        {
            **{field.name: field.value_from_object(model) for field in fields},
            **{
                field.name: [v.id for v in field.value_from_object(model)]
                for field in m2m_fields
            },
        },
    )

    return data


def changes_hash_from_records(
    facility_report: FacilityReport,
    raw_activity_records: list[ReportRawActivityData],
    non_attributable_emissions: list[ReportNonAttributableEmissions],
    production: list[ReportProduct],
    emission_allocations: list[ReportEmissionAllocation],
    product_emission_allocations: list[ReportProductEmissionAllocation],
) -> str:
    # Raw data has everything:
    # report activity, source type, unit, fuel, emissions, methodologies

    serialized = " ".join(
        [
            collect_fields(facility_report),
            *[collect_fields(rrad) for rrad in raw_activity_records],
            *[collect_fields(rnae) for rnae in non_attributable_emissions],
            *[collect_fields(rp) for rp in production],
            *[collect_fields(rea) for rea in emission_allocations],
            *[collect_fields(rpea) for rpea in product_emission_allocations],
        ]
    )

    return hashlib.sha256(serialized.encode()).hexdigest()


def compare_report_version_facility_hashes(
    report_version_a: int, report_version_b: int
) -> set[UUID]:
    """
    Quickly compares facility report differences between the two provided report versions,
    by computing hash values of their fields.

    returns:
      a set of facility IDs (UUID) where the report data is different. If no
      changes are found, returns an empty set
    """

    report_versions = {
        rv.id: rv
        for rv in ReportVersion.objects.prefetch_related(
            "facility_reports", "facility_reports__activities"
        ).filter(id__in=[report_version_a, report_version_b])
    }

    facility_reports_a = {
        fr.facility_id: fr
        for fr in report_versions[report_version_a].facility_reports.all()
    }
    facility_reports_b = {
        fr.facility_id: fr
        for fr in report_versions[report_version_b].facility_reports.all()
    }

    facility_ids_a = set(facility_reports_a.keys())
    facility_ids_b = set(facility_reports_b.keys())

    diffs_found = facility_ids_a.symmetric_difference(facility_ids_b)

    common_facility_ids = facility_ids_a.intersection(facility_ids_b)

    if not common_facility_ids:
        return diffs_found

    facility_report_ids = [fr.id for fr in facility_reports_a.values()] + [
        fr.id for fr in facility_reports_b.values()
    ]

    # Order by foreign keys to static records as much as possible so we
    # can compare even if records got jumbled

    raw_activities: dict[int, list[ReportRawActivityData]] = {}
    for rrad in ReportRawActivityData.objects.filter(
        facility_report_id__in=facility_report_ids
    ).order_by("facility_report_id", "activity_id"):
        raw_activities.setdefault(rrad.facility_report_id, []).append(rrad)

    non_attributable_emissions: dict[int, list] = {}
    for raw_activity_record in (
        ReportNonAttributableEmissions.objects.filter(
            facility_report_id__in=facility_report_ids
        )
        .order_by("facility_report_id", "id")
        .prefetch_related("gas_type")
    ):
        non_attributable_emissions.setdefault(
            raw_activity_record.facility_report_id, []
        ).append(raw_activity_record)

    report_products: dict[int, list] = {}
    for report_product in ReportProduct.objects.filter(
        facility_report_id__in=facility_report_ids
    ).order_by("facility_report_id", "product_id"):
        report_products.setdefault(report_product.facility_report_id, []).append(
            report_product
        )

    emission_allocations: dict[int, list] = {}
    for emission_allocation in ReportEmissionAllocation.objects.filter(
        facility_report_id__in=facility_report_ids
    ).order_by("facility_report_id", "id"):
        emission_allocations.setdefault(
            emission_allocation.facility_report_id, []
        ).append(emission_allocation)

    # Ordering matches the per-facility query: by product, then emission category.
    product_emission_allocations_by_fr: dict[int, list] = {}
    for report_production_emission_allocation in (
        ReportProductEmissionAllocation.objects.select_related(
            "report_emission_allocation", "report_product"
        )
        .filter(report_emission_allocation__facility_report_id__in=facility_report_ids)
        .order_by(
            "report_emission_allocation__facility_report_id",
            "report_product__product_id",
            "emission_category_id",
        )
    ):
        fr_id = report_production_emission_allocation.report_emission_allocation.facility_report_id
        product_emission_allocations_by_fr.setdefault(fr_id, []).append(
            report_production_emission_allocation
        )

    for facility_id in common_facility_ids:
        facility_report_a = facility_reports_a[facility_id]
        hash_a = changes_hash_from_records(
            facility_report_a,
            raw_activities.get(facility_report_a.id, []),
            non_attributable_emissions.get(facility_report_a.id, []),
            report_products.get(facility_report_a.id, []),
            emission_allocations.get(facility_report_a.id, []),
            product_emission_allocations_by_fr.get(facility_report_a.id, []),
        )

        facility_report_b = facility_reports_b[facility_id]
        hash_b = changes_hash_from_records(
            facility_report_b,
            raw_activities.get(facility_report_b.id, []),
            non_attributable_emissions.get(facility_report_b.id, []),
            report_products.get(facility_report_b.id, []),
            emission_allocations.get(facility_report_b.id, []),
            product_emission_allocations_by_fr.get(facility_report_b.id, []),
        )

        if hash_a != hash_b:
            diffs_found.add(facility_id)

    return diffs_found
