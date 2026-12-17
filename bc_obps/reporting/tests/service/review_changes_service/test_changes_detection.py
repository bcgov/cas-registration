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
from model_bakery.baker import make_recipe
from registration.models.activity import Activity
from registration.models.operation import Operation
from reporting.service.review_changes_service import changes_detection

pytestmark = pytest.mark.django_db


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
        report = make_recipe(
            "reporting.tests.utils.report", operation__type=Operation.Types.LFO
        )
        report_version = make_recipe(
            "reporting.tests.utils.report_version",
            report=report,
            reporting_year_id=2024,
        )
        facility_reports = make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=report_version,
            _quantity=5,
        )
        facilit_report_content = [
            {
                make_recipe(
                    "reporting.tests.utils.report_raw_activity_data",
                    report_version=report_version,
                    facility_report=f,
                    _quantity=3,
                ),
                make_recipe(
                    "reporting.tests.utils.report_non_attributable_emissions",
                    report_version=report_version,
                    facility_report=f,
                    _quantity=2,
                ),
            }
            for f in facility_reports
        ]

    def test_compares_two_versions_with_changes(self):
        pass
