from common.tests.utils.helpers import BaseTestCase
from django.db import connection
from model_bakery.baker import make_recipe
from registration.tests.constants import TIMESTAMP_COMMON_FIELDS
from reporting.models.report import Report
from reporting.tests.utils.bakers import report_baker, reporting_year_baker
from rls.middleware.rls import RlsMiddleware
from rls.tests.helpers import (
    assert_policies_for_cas_roles,
    assert_policies_for_industry_user,
)


class ReportTest(BaseTestCase):
    @classmethod
    def setUpTestData(cls):
        cls.test_object = report_baker()
        cls.field_data = [
            *TIMESTAMP_COMMON_FIELDS,
            ("id", "ID", None, None),
            ("operator", "operator", None, None),
            ("operation", "operation", None, None),
            ("reporting_year", "reporting year", None, None),
            ("report_versions", "report version", None, 0),
            ("compliance_report", "compliance report", None, None),
            ("comment_threads", "comment thread", None, None),
        ]


class ReportRlsTest(BaseTestCase):
    def test_report_rls_industry_user(self):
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
        reporting_year_baker(reporting_year=2009)
        reporting_year_2010 = reporting_year_baker(reporting_year=2010)
        reporting_year_2012 = reporting_year_baker(reporting_year=2012)
        # Outside bounds of access
        reporting_year_2013 = reporting_year_baker(reporting_year=2013)
        reporting_year_2014 = reporting_year_baker(reporting_year=2014)

        # 2010 & 2011 reports - Within access bounds
        report_2010 = report_baker(
            operation=operation,
            operator=approved_user_operator.operator,
            reporting_year=reporting_year_2010,
        )
        # 2013 report - Outside bounds of
        report_2013 = report_baker(
            operation=operation,
            operator=approved_user_operator.operator,
            reporting_year=reporting_year_2013,
        )

        def select_function(cursor):
            Report.objects.get(reporting_year_id=2010)

        def forbidden_select_function(cursor):
            Report.objects.get(reporting_year_id=2013)

        def insert_function(cursor):
            Report.objects.create(
                operation=operation,
                operator=approved_user_operator.operator,
                reporting_year=reporting_year_2012,
            )

        def forbidden_insert_function(cursor):
            Report.objects.create(
                operation=operation,
                operator=approved_user_operator.operator,
                reporting_year=reporting_year_2014,
            )

        def update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."report"
                    SET reporting_year_id = %s
                    WHERE id = %s
                """,
                (2009, report_2010.id),
            )
            return cursor.rowcount

        def forbidden_update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."report"
                    SET reporting_year_id = %s
                    WHERE id = %s
                """,
                (2009, report_2013.id),
            )
            return cursor.rowcount

        def delete_function(cursor):
            cursor.execute(
                """
                    DELETE from "erc"."report"
                    WHERE id = %s
                """,
                (report_2010.id,),
            )
            return cursor.rowcount

        def forbidden_delete_function(cursor):
            cursor.execute(
                """
                    DELETE from "erc"."report"
                    WHERE id = %s
                """,
                (report_2013.id,),
            )
            return cursor.rowcount

        assert_policies_for_industry_user(
            Report,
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

    def test_report_rls_industry_user_transfer_effective_dec_31(self):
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
        reporting_year_2015 = reporting_year_baker(reporting_year=2015)
        reporting_year_2016 = reporting_year_baker(reporting_year=2016)
        report_2015 = report_baker(
            operation=operation,
            operator=from_user_operator.operator,
            reporting_year=reporting_year_2015,
        )
        report_2016 = report_baker(
            operation=operation,
            operator=to_user_operator.operator,
            reporting_year=reporting_year_2016,
        )

        # Test that two different operators each see only their own year; reset the role between them on the shared cursor
        def visible_report_ids(cursor, user):
            RlsMiddleware._set_user_guid_and_role(cursor, user)
            report_ids = set(
                Report.objects.filter(operation=operation).values_list("id", flat=True)
            )
            RlsMiddleware._reset_user_guid_and_role(cursor)
            return report_ids

        with connection.cursor() as cursor:
            assert visible_report_ids(cursor, from_user_operator.user) == {
                report_2015.id
            }
            assert visible_report_ids(cursor, to_user_operator.user) == {report_2016.id}

    def test_report_rls_cas_user(self):
        test_quantity = 2
        make_recipe(
            "reporting.tests.utils.report",
        )
        make_recipe(
            "reporting.tests.utils.report",
        )

        def select_function(cursor):
            assert Report.objects.count() == test_quantity

        assert_policies_for_cas_roles(
            Report,
            select_function=select_function,
        )
