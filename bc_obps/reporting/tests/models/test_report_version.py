import pytest
from common.tests.utils.helpers import BaseTestCase
from common.tests.utils.model_inspection import get_cascading_models
from django.core.exceptions import ValidationError
from django.db import ProgrammingError, connection
from model_bakery import baker
from model_bakery.baker import make_recipe
from registration.tests.constants import TIMESTAMP_COMMON_FIELDS
from reporting.models.report_verification import ReportVerification
from reporting.models.report_version import ReportVersion
from reporting.tests.utils.bakers import report_version_baker
from rls.middleware.rls import RlsMiddleware
from rls.tests.helpers import (
    assert_policies_for_cas_roles,
    assert_policies_for_industry_user,
)


class ReportVersionTest(BaseTestCase):
    @classmethod
    def setUpTestData(cls):
        cls.test_object = report_version_baker()
        cls.field_data = [
            *TIMESTAMP_COMMON_FIELDS,
            ("id", "ID", None, None),
            ("report", "report", None, None),
            ("report_type", "report type", None, None),
            ("is_latest_submitted", "is latest submitted", None, None),
            ("status", "status", 1000, None),
            ("reason_for_change", "reason for change", None, None),
            ("facility_reports", "facility report", None, 0),
            ("report_operation", "report operation", None, None),
            ("reportactivity_records", "report activity", None, 0),
            ("reportemission_records", "report emission", None, 0),
            ("report_person_responsible", "report person responsible", None, None),
            ("report_additional_data", "report additional data", None, None),
            (
                "report_non_attributable_emissions",
                "report non attributable emissions",
                None,
                None,
            ),
            ("reportfuel_records", "report fuel", None, 0),
            ("reportmethodology_records", "report methodology", None, 0),
            ("reportsourcetype_records", "report source type", None, 0),
            ("reportunit_records", "report unit", None, 0),
            ("report_products", "report product", None, 0),
            ("report_verification", "report verification", None, None),
            ("report_new_entrant", "report new entrant", None, None),
            ("report_new_entrant_emissions", "report new entrant emission", None, None),
            (
                "report_new_entrant_productions",
                "report new entrant production",
                None,
                None,
            ),
            ("report_attachments", "report attachment", None, 0),
            (
                "reportproductemissionallocation_records",
                "report product emission allocation",
                None,
                0,
            ),
            (
                "reportemissionallocation_records",
                "report emission allocation",
                None,
                0,
            ),
            (
                "report_operation_representatives",
                "report operation representative",
                None,
                None,
            ),
            (
                "report_compliance_summary",
                "report compliance summary",
                None,
                None,
            ),
            (
                "report_compliance_summary_products",
                "report compliance summary product",
                None,
                None,
            ),
            ("report_sign_off", "report sign off", None, None),
            (
                "report_electricity_import_data",
                "report electricity import data",
                None,
                None,
            ),
            (
                "report_attachment_confirmation",
                "report attachment confirmation",
                None,
                None,
            ),
            ("report_raw_activity_data", "report raw activity data", None, 0),
            ("comment_threads", "comment thread", None, None),
            ("comments", "comment", None, None),
        ]

    def test_unique_draft_version_per_report(self):
        report = baker.make_recipe("reporting.tests.utils.report")
        report_version_1 = baker.make_recipe(
            "reporting.tests.utils.report_version", status="Draft", report_id=report.id
        )

        with pytest.raises(
            ValidationError,
            match="Only one draft report version can exist on a report.",
        ):
            baker.make_recipe(
                "reporting.tests.utils.report_version",
                status="Draft",
                report_id=report.id,
            )

        report_version_1.status = "Submitted"
        report_version_1.save()

        baker.make_recipe(
            "reporting.tests.utils.report_version",
            status="Draft",
            report_id=report.id,
        )

    def test_submitted_report_version_is_immutable_except_is_latest_submitted(self):
        """
        Test that for a ReportVersion with status 'Submitted', any update is blocked
        unless the only change is to set is_latest_submitted from True to False.
        """
        # PRE‑ACT: mark this version as Submitted & latest
        self.test_object.status = ReportVersion.ReportVersionStatus.Submitted
        self.test_object.is_latest_submitted = True
        self.test_object.save()

        # Toggling only is_latest_submitted → allowed
        self.test_object.is_latest_submitted = False
        self.test_object.save()  # no exception

    def test_submitted_report_version_is_immutable_update(self):
        # PRE‑ACT: mark this version as Submitted & latest
        self.test_object.status = ReportVersion.ReportVersionStatus.Submitted
        self.test_object.is_latest_submitted = True
        self.test_object.save()

        with pytest.raises(
            ProgrammingError,
            match="pgtrigger: Cannot update rows from report_version table",
        ):
            self.test_object.report_type = ReportVersion.ReportType.SIMPLE_REPORT
            self.test_object.save()

    def test_submitted_report_version_is_immutable_update_related(self):
        report_additional_data = baker.make_recipe(
            "reporting.tests.utils.report_additional_data",
            report_version=self.test_object,
            capture_emissions=True,
        )

        # PRE‑ACT: mark this version as Submitted & latest
        self.test_object.status = ReportVersion.ReportVersionStatus.Submitted
        self.test_object.is_latest_submitted = True
        self.test_object.save()

        # update field in related table
        with pytest.raises(
            ProgrammingError,
            match="reportadditionaldata record is immutable after a report version has been submitted",
        ):
            report_additional_data.capture_emissions = False
            report_additional_data.save()

    # we only test insert on related tables, not report_version itself, because inserting a new report version doesn't affect the immutability of existing ones
    def test_submitted_report_version_is_immutable_insert_related(self):
        # PRE‑ACT: mark this version as Submitted & latest
        self.test_object.status = ReportVersion.ReportVersionStatus.Submitted
        self.test_object.is_latest_submitted = True
        self.test_object.save()
        self.test_object.refresh_from_db()

        with pytest.raises(
            ProgrammingError,
            match="reportverification record is immutable after a report version has been submitted",
        ):
            report_verification = ReportVerification.objects.create(
                report_version=self.test_object
            )
            report_verification.save()

    def test_submitted_report_version_is_immutable_delete(self):
        # PRE‑ACT: mark this version as Submitted & latest
        self.test_object.status = ReportVersion.ReportVersionStatus.Submitted
        self.test_object.is_latest_submitted = True
        self.test_object.save()
        self.test_object.refresh_from_db()
        with pytest.raises(
            ProgrammingError,
            # we hit the related table trigger first, so we get this error instead of the one from the report_version trigger
            # match="pgtrigger: Cannot delete rows from report_version table",
            match="reportoperation record is immutable after a report version has been submitted",
        ):
            self.test_object.delete()

    def test_submitted_report_version_is_immutable_delete_related(self):
        eio_data = baker.make_recipe(
            "reporting.tests.utils.electricity_import_data",
            report_version=self.test_object,
        )
        # PRE‑ACT: mark this version as Submitted & latest
        self.test_object.status = ReportVersion.ReportVersionStatus.Submitted
        self.test_object.is_latest_submitted = True
        self.test_object.save()
        self.test_object.refresh_from_db()

        # delete record in related table
        with pytest.raises(
            ProgrammingError,
            match="reportelectricityimportdata record is immutable after a report version has been submitted",
        ):
            eio_data.delete()

    def test_all_report_version_models_have_the_immutability_trigger(self):
        report_version_models = get_cascading_models(ReportVersion)

        missing_triggers = [
            m.__name__
            for m in report_version_models
            if not any(
                trigger.name == "immutable_report_version"
                for trigger in m._meta.triggers
            )
        ]

        # Remove models that should not be immutable after report submission
        models_exempt_from_immutability = [
            "ComplianceReportVersion",  # Created compliance_report_version record should not be immutable after report submission
            "ComplianceObligation",  # Created compliance_obligation record should not be immutable after report submission
            "ComplianceEarnedCredit",  # Created compliance_earned_credit record should not be immutable after report submission
            "ElicensingAdjustment",  # Created elicensing_adjustment record should not be immutable after report submission
            "CompliancePenalty",  # Created compliance_penalty record should not be immutable after report submission
            "CompliancePenaltyAccrual",  # Created compliance_penalty_accrual record should not be immutable after report submission
            "ComplianceReportVersionManualHandling",  # Manual handling should remain editable after submission
        ]
        for model_name in models_exempt_from_immutability:
            missing_triggers.remove(model_name)

        assert missing_triggers == [], (
            f"{', '.join(missing_triggers)} models are missing the `immutable_report_version` trigger"
        )


class ReportVersionRlsTest(BaseTestCase):
    def test_report_version_rls_industry_user(self):
        approved_user_operator = make_recipe(
            "registration.tests.utils.approved_user_operator"
        )
        operation = make_recipe(
            "registration.tests.utils.operation",
            operator=approved_user_operator.operator,
        )
        make_recipe(
            "registration.tests.utils.operation_designated_operator_timeline",
            operator=approved_user_operator.operator,
            operation=operation,
            start_date="2009-01-01",
            end_date="2013-01-01",
        )
        reporting_year_2010 = make_recipe(
            "reporting.tests.utils.reporting_year", reporting_year=2010
        )
        reporting_year_2012 = make_recipe(
            "reporting.tests.utils.reporting_year", reporting_year=2012
        )
        # Outside bounds of access
        reporting_year_2013 = make_recipe(
            "reporting.tests.utils.reporting_year", reporting_year=2013
        )

        # 2010 & 2012 - Within access bounds
        report_2010 = make_recipe(
            "reporting.tests.utils.report",
            operation=operation,
            operator=approved_user_operator.operator,
            reporting_year=reporting_year_2010,
        )
        report_version_2010_submitted = make_recipe(
            "reporting.tests.utils.report_version",
            report=report_2010,
            status="Submitted",
        )
        report_version_2010_draft = make_recipe(
            "reporting.tests.utils.report_version", report=report_2010, status="Draft"
        )
        report_2012 = make_recipe(
            "reporting.tests.utils.report",
            operation=operation,
            operator=approved_user_operator.operator,
            reporting_year=reporting_year_2012,
        )

        # 2013 report - Outside bounds of access
        report_2013 = make_recipe(
            "reporting.tests.utils.report",
            operation=operation,
            operator=approved_user_operator.operator,
            reporting_year=reporting_year_2013,
        )
        report_version_2013_draft = make_recipe(
            "reporting.tests.utils.report_version", report=report_2013, status="Draft"
        )

        def select_function(cursor):
            ReportVersion.objects.get(id=report_version_2010_submitted.id)

        def forbidden_select_function(cursor):
            ReportVersion.objects.get(id=report_version_2013_draft.id)

        def insert_function(cursor):
            ReportVersion.objects.create(report=report_2012, status="Draft")

        def forbidden_insert_function(cursor):
            cursor.execute(
                """
                    INSERT into "erc"."report_version"(report_id, status, is_latest_submitted, report_type)
                    values(%s, %s, %s, %s)
                """,
                (report_2013.id, "Draft", "false", "Annual Report"),
            )

        def update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."report_version"
                    SET reason_for_change = %s
                    WHERE id = %s
                """,
                ("test ok", report_version_2010_draft.id),
            )
            return cursor.rowcount

        def forbidden_update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."report_version"
                    SET reason_for_change = %s
                    WHERE id = %s
                """,
                ("test not ok", report_version_2013_draft.id),
            )
            return cursor.rowcount

        def delete_function(cursor):
            # Delete the report for the approved user operator
            cursor.execute(
                """
                    DELETE from "erc"."report_version"
                    WHERE id = %s
                """,
                (report_version_2010_draft.id,),
            )
            return cursor.rowcount

        def forbidden_delete_function(cursor):
            # Delete the report for the approved user operator
            cursor.execute(
                """
                    DELETE from "erc"."report_version"
                    WHERE id in (%s,%s)
                """,
                (report_version_2010_submitted.id, report_version_2013_draft.id),
            )
            return cursor.rowcount

        assert_policies_for_industry_user(
            ReportVersion,
            approved_user_operator.user,
            select_function=select_function,
            insert_function=insert_function,
            update_function=update_function,
            delete_function=delete_function,
            forbidden_select_function=forbidden_select_function,
            forbidden_insert_function=forbidden_insert_function,
            forbidden_update_function=forbidden_update_function,
            forbidden_delete_function=forbidden_delete_function,
        )

    def test_report_version_rls_industry_user_transfer_effective_dec_31(self):
        # A transfer effective in a year gives that reporting year to the new operator, including Dec 31
        from_user_operator = make_recipe(
            "registration.tests.utils.approved_user_operator"
        )
        to_user_operator = make_recipe(
            "registration.tests.utils.approved_user_operator"
        )
        operation = make_recipe(
            "registration.tests.utils.operation",
            operator=to_user_operator.operator,
        )
        transfer_date = "2016-12-31T09:00:00Z"
        make_recipe(
            "registration.tests.utils.operation_designated_operator_timeline",
            operator=from_user_operator.operator,
            operation=operation,
            start_date="2015-01-01T09:00:00Z",
            end_date=transfer_date,
        )
        make_recipe(
            "registration.tests.utils.operation_designated_operator_timeline",
            operator=to_user_operator.operator,
            operation=operation,
            start_date=transfer_date,
            end_date=None,
        )
        reporting_year_2015 = make_recipe(
            "reporting.tests.utils.reporting_year", reporting_year=2015
        )
        reporting_year_2016 = make_recipe(
            "reporting.tests.utils.reporting_year", reporting_year=2016
        )
        report_2015 = make_recipe(
            "reporting.tests.utils.report",
            operation=operation,
            operator=from_user_operator.operator,
            reporting_year=reporting_year_2015,
        )
        report_2016 = make_recipe(
            "reporting.tests.utils.report",
            operation=operation,
            operator=to_user_operator.operator,
            reporting_year=reporting_year_2016,
        )
        report_version_2015 = make_recipe(
            "reporting.tests.utils.report_version", report=report_2015
        )
        report_version_2016 = make_recipe(
            "reporting.tests.utils.report_version", report=report_2016
        )

        # Test that two different operators each see only their own year; reset the role between them on the shared cursor
        def visible_report_version_ids(cursor, user):
            RlsMiddleware._set_user_guid_and_role(cursor, user)
            report_version_ids = set(
                ReportVersion.objects.filter(report__operation=operation).values_list(
                    "id", flat=True
                )
            )
            RlsMiddleware._reset_user_guid_and_role(cursor)
            return report_version_ids

        with connection.cursor() as cursor:
            assert visible_report_version_ids(cursor, from_user_operator.user) == {
                report_version_2015.id
            }
            assert visible_report_version_ids(cursor, to_user_operator.user) == {
                report_version_2016.id
            }

    def test_report_version_rls_cas_user(self):
        test_quantity = 2
        make_recipe(
            "reporting.tests.utils.report_version",
        )
        make_recipe(
            "reporting.tests.utils.report_version",
        )

        def select_function(cursor):
            assert ReportVersion.objects.count() == test_quantity

        assert_policies_for_cas_roles(
            ReportVersion,
            select_function=select_function,
        )
