import hashlib
from unittest.mock import patch

import pytest
from django.db.models import (
    DO_NOTHING,
    ForeignKey,
    IntegerField,
    ManyToManyField,
    Model,
)
from model_bakery.baker import make_recipe, seq
from registration.models.activity import Activity
from registration.models.operation import Operation
from reporting.models.facility_report import FacilityReport
from reporting.models.report_product import ReportProduct
from reporting.models.report_version import ReportVersion
from reporting.service.report_supplementary_version_service.report_supplementary_version_service import (
    ReportSupplementaryVersionService,
)
from reporting.service.review_changes_service import changes_detection

pytestmark = pytest.mark.django_db


def make_stripped_report_versions() -> tuple[int, int]:
    """
    Builds 2 subsequent report versions to compare
    """
    report = make_recipe(
        "reporting.tests.utils.report",
        operation__type=Operation.Types.LFO,
        reporting_year_id=2025,
    )
    report_version = make_recipe(
        "reporting.tests.utils.report_version",
        report=report,
    )
    make_recipe("reporting.tests.utils.report_operation", report_version=report_version)
    facility_reports = make_recipe(
        "reporting.tests.utils.facility_report",
        report_version=report_version,
        _quantity=5,
    )

    for f in facility_reports:
        make_recipe(
            "reporting.tests.utils.report_activity",
            report_version=report_version,
            facility_report=f,
            activity_id=seq(1),
            _quantity=3,
        )
        make_recipe(
            "reporting.tests.utils.report_raw_activity_data",
            report_version=report_version,
            facility_report=f,
            activity_id=seq(1),
            _quantity=3,
        )
        make_recipe(
            "reporting.tests.utils.report_non_attributable_emissions",
            report_version=report_version,
            facility_report=f,
            _quantity=2,
        )
        make_recipe(
            "reporting.tests.utils.report_product_emission_allocation",
            report_version=report_version,
            report_product=make_recipe(
                "reporting.tests.utils.report_product",
                report_version=report_version,
                facility_report=f,
                product_id=seq(1),
            ),
            emission_category_id=seq(1),
            report_emission_allocation__report_version=report_version,
            report_emission_allocation__facility_report=f,
            _quantity=3,
        )

    report_version.is_submitted = True
    report_version.status = ReportVersion.ReportVersionStatus.Submitted
    report_version.is_latest_submitted = True
    report_version.save()

    supplementary_version = (
        ReportSupplementaryVersionService.create_or_clone_report_version(
            report_version.id
        )
    )

    return (report_version.id, supplementary_version.id)


class TestChangesDetection:
    def test_collect_fields_doesnt_use_fkeys_and_follows_m2m(self):
        class TestModel(Model):
            prop = IntegerField()
            fkey = ForeignKey(Activity, null=True, on_delete=DO_NOTHING)
            m2m = ManyToManyField(Activity)

            class Meta:
                app_label = "reporting"

        test_instance = TestModel(prop="a", fkey=Activity.objects.first())
        result = changes_detection.collect_fields(test_instance)

        assert result == '{"prop": "a", "m2m": []}'

    def test_collect_fields_ignores_preset_fields(self):
        class TestModel(Model):
            id = IntegerField()
            is_completed = IntegerField()
            created_at = IntegerField()
            created_by = IntegerField()
            updated_at = IntegerField()
            updated_by = IntegerField()
            archived_at = IntegerField()
            archived_by = IntegerField()

            class Meta:
                app_label = "reporting"

        test_instance = TestModel()
        result = changes_detection.collect_fields(test_instance)

        assert result == "{}"

    def test_compute_changes_hash(self):

        with patch(
            "reporting.service.review_changes_service.changes_detection.collect_fields"
        ) as mock_collect_fields:
            # Instead of collecting fields from models we can just pretend we pass the expected result already
            mock_collect_fields.side_effect = lambda x: x

            result = changes_detection.changes_hash_from_records(
                "FacilityReport",
                ["RawActivity1", "RawActivity2"],
                ["NonAttr1"],
                ["Prod1", "Prod2", "Prod3"],
                ["EmissionAlloc"],
                ["ProductEmissionAlloc"],
            )

        expected_hash = (
            "aa06f0173dd4b0e042d8f1ea63793122fefb11887f3ebb567087d112ec472509"
        )

        assert (
            hashlib.sha256(
                b"FacilityReport RawActivity1 RawActivity2 NonAttr1 Prod1 Prod2 Prod3 EmissionAlloc ProductEmissionAlloc"
            ).hexdigest()
            == expected_hash
        )

        assert result == expected_hash

    def test_compares_two_versions_with_no_changes(self):
        (v1_id, v2_id) = make_stripped_report_versions()

        assert (
            changes_detection.compare_report_version_facility_hashes(v1_id, v2_id)
            == set()
        )

    def test_compares_two_versions_with_changes(self):
        (v1_id, v2_id) = make_stripped_report_versions()

        changed: FacilityReport = FacilityReport.objects.filter(
            report_version_id=v2_id
        )[1]
        changed.facility_name = "changed!"
        changed.save()

        changed_2: FacilityReport = FacilityReport.objects.filter(
            report_version_id=v2_id
        )[2]
        rp = ReportProduct.objects.filter(facility_report=changed_2).first()
        rp.annual_production = 12345678.9
        rp.save()

        assert changes_detection.compare_report_version_facility_hashes(
            v1_id, v2_id
        ) == {changed.facility.id, changed_2.facility.id}
