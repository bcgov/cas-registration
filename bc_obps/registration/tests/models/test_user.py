import uuid

from common.tests.utils.helpers import BaseTestCase
from django.core.exceptions import ValidationError
from django.db import connection
from registration.models import (
    AppRole,
    User,
)
from registration.tests.constants import (
    DOCUMENT_FIXTURE,
    TIMESTAMP_COMMON_FIELDS,
    USER_FIXTURE,
)
from rls.middleware.rls import RlsMiddleware


class UserModelTest(BaseTestCase):
    fixtures = [USER_FIXTURE, DOCUMENT_FIXTURE]

    @classmethod
    def setUpTestData(cls):
        cls.test_object = User.objects.get(
            user_guid="3fa85f64-5717-4562-b3fc-2c963f66afa6"
        )
        cls.field_data = [
            *TIMESTAMP_COMMON_FIELDS,
            ("first_name", "first name", 1000, None),
            ("last_name", "last name", 1000, None),
            ("position_title", "position title", 1000, None),
            ("email", "email", 254, None),
            (
                "phone_number",
                "phone number",
                None,
                None,
            ),  # Replace None with the actual max length if available
            ("user_guid", "user guid", None, None),
            ("business_guid", "business guid", None, None),
            ("bceid_business_name", "bceid business name", None, None),
            ("app_role", "app role", None, None),
            ("user_operators", "user operator", None, None),
            ("user_operators_verified_by", "user operator", None, None),
            # related models by TimestampedModel
            ("user_created", "user", None, None),
            ("user_updated", "user", None, None),
            ("user_archived", "user", None, None),
            ("document_created", "document", None, None),
            ("document_updated", "document", None, None),
            ("document_archived", "document", None, None),
            ("contact_created", "contact", None, None),
            ("contact_updated", "contact", None, None),
            ("contact_archived", "contact", None, None),
            ("operator_created", "operator", None, None),
            ("operator_updated", "operator", None, None),
            ("operator_archived", "operator", None, None),
            ("useroperator_created", "user operator", None, None),
            ("useroperator_updated", "user operator", None, None),
            ("useroperator_archived", "user operator", None, None),
            ("operation_created", "operation", None, None),
            ("operation_updated", "operation", None, None),
            ("operation_archived", "operation", None, None),
            ("multipleoperator_created", "multiple operator", None, None),
            ("multipleoperator_updated", "multiple operator", None, None),
            ("multipleoperator_archived", "multiple operator", None, None),
            ("parentoperator_created", "parent operator", None, None),
            ("parentoperator_updated", "parent operator", None, None),
            ("parentoperator_archived", "parent operator", None, None),
            ("partneroperator_created", "partner operator", None, None),
            ("partneroperator_updated", "partner operator", None, None),
            ("partneroperator_archived", "partner operator", None, None),
            ("facility_created", "facility", None, None),
            ("facility_updated", "facility", None, None),
            ("facility_archived", "facility", None, None),
            (
                "wellauthorizationnumber_created",
                "well authorization number",
                None,
                None,
            ),
            (
                "wellauthorizationnumber_updated",
                "well authorization number",
                None,
                None,
            ),
            (
                "wellauthorizationnumber_archived",
                "well authorization number",
                None,
                None,
            ),
            (
                "facilitydesignatedoperationtimeline_created",
                "facility designated operation timeline",
                None,
                None,
            ),
            (
                "facilitydesignatedoperationtimeline_updated",
                "facility designated operation timeline",
                None,
                None,
            ),
            (
                "facilitydesignatedoperationtimeline_archived",
                "facility designated operation timeline",
                None,
                None,
            ),
            ("facilitysnapshot_created", "facility snapshot", None, None),
            ("facilitysnapshot_updated", "facility snapshot", None, None),
            ("facilitysnapshot_archived", "facility snapshot", None, None),
            (
                "operationdesignatedoperatortimeline_created",
                "operation designated operator timeline",
                None,
                None,
            ),
            (
                "operationdesignatedoperatortimeline_updated",
                "operation designated operator timeline",
                None,
                None,
            ),
            (
                "operationdesignatedoperatortimeline_archived",
                "operation designated operator timeline",
                None,
                None,
            ),
            ("reportactivity_created", "report activity", None, None),
            ("reportactivity_updated", "report activity", None, None),
            ("reportactivity_archived", "report activity", None, None),
            ("reportemission_created", "report emission", None, None),
            ("reportemission_updated", "report emission", None, None),
            ("reportemission_archived", "report emission", None, None),
            ("reportfuel_created", "report fuel", None, None),
            ("reportfuel_updated", "report fuel", None, None),
            ("reportfuel_archived", "report fuel", None, None),
            ("reportmethodology_created", "report methodology", None, None),
            ("reportmethodology_updated", "report methodology", None, None),
            ("reportmethodology_archived", "report methodology", None, None),
            ("reportoperation_created", "report operation", None, None),
            ("reportoperation_updated", "report operation", None, None),
            ("reportoperation_archived", "report operation", None, None),
            ("reportsourcetype_created", "report source type", None, None),
            ("reportsourcetype_updated", "report source type", None, None),
            ("reportsourcetype_archived", "report source type", None, None),
            ("reportunit_created", "report unit", None, None),
            ("reportunit_updated", "report unit", None, None),
            ("reportunit_archived", "report unit", None, None),
            ("reportversion_created", "report version", None, None),
            ("reportversion_updated", "report version", None, None),
            ("reportversion_archived", "report version", None, None),
            (
                "reportpersonresponsible_created",
                "report person responsible",
                None,
                None,
            ),
            (
                "reportpersonresponsible_updated",
                "report person responsible",
                None,
                None,
            ),
            (
                "reportpersonresponsible_archived",
                "report person responsible",
                None,
                None,
            ),
            (
                "reportelectricityimportdata_created",
                "report electricity import data",
                None,
                None,
            ),
            (
                "reportelectricityimportdata_updated",
                "report electricity import data",
                None,
                None,
            ),
            (
                "reportelectricityimportdata_archived",
                "report electricity import data",
                None,
                None,
            ),
            (
                "reportnonattributableemissions_created",
                "report non attributable emissions",
                None,
                None,
            ),
            (
                "reportnonattributableemissions_updated",
                "report non attributable emissions",
                None,
                None,
            ),
            (
                "reportnonattributableemissions_archived",
                "report non attributable emissions",
                None,
                None,
            ),
            ("reportadditionaldata_created", "report additional data", None, None),
            ("reportadditionaldata_updated", "report additional data", None, None),
            ("reportadditionaldata_archived", "report additional data", None, None),
            ("reportrawactivitydata_created", "report raw activity data", None, None),
            ("reportrawactivitydata_updated", "report raw activity data", None, None),
            ("reportrawactivitydata_archived", "report raw activity data", None, None),
            ("report_created", "report", None, None),
            ("report_updated", "report", None, None),
            ("report_archived", "report", None, None),
            ("facilityreport_created", "facility report", None, None),
            ("facilityreport_updated", "facility report", None, None),
            ("facilityreport_archived", "facility report", None, None),
            ("optedinoperationdetail_created", "opted in operation detail", None, None),
            ("optedinoperationdetail_updated", "opted in operation detail", None, None),
            (
                "optedinoperationdetail_archived",
                "opted in operation detail",
                None,
                None,
            ),
            ("closureevent_created", "closure event", None, None),
            ("closureevent_updated", "closure event", None, None),
            ("closureevent_archived", "closure event", None, None),
            ("restartevent_created", "restart event", None, None),
            ("restartevent_updated", "restart event", None, None),
            ("restartevent_archived", "restart event", None, None),
            ("temporaryshutdownevent_created", "temporary shutdown event", None, None),
            ("temporaryshutdownevent_updated", "temporary shutdown event", None, None),
            ("temporaryshutdownevent_archived", "temporary shutdown event", None, None),
            ("transferevent_created", "transfer event", None, None),
            ("transferevent_updated", "transfer event", None, None),
            ("transferevent_archived", "transfer event", None, None),
            (
                "bc_obps_regulated_operation_issued_by",
                "bc obps regulated operation",
                None,
                None,
            ),
            ("bc_greenhouse_gas_id_issued_by", "bc greenhouse gas id", None, None),
            ("reportproduct_created", "report product", None, None),
            ("reportproduct_updated", "report product", None, None),
            ("reportproduct_archived", "report product", None, None),
            (
                "reportnewentrantemission_created",
                "report new entrant emission",
                None,
                None,
            ),
            (
                "reportnewentrantemission_updated",
                "report new entrant emission",
                None,
                None,
            ),
            (
                "reportnewentrantemission_archived",
                "report new entrant emission",
                None,
                None,
            ),
            (
                "reportnewentrantproduction_created",
                "report new entrant production",
                None,
                None,
            ),
            (
                "reportnewentrantproduction_updated",
                "report new entrant production",
                None,
                None,
            ),
            (
                "reportnewentrantproduction_archived",
                "report new entrant production",
                None,
                None,
            ),
            ("reportnewentrant_created", "report new entrant", None, None),
            ("reportnewentrant_updated", "report new entrant", None, None),
            ("reportnewentrant_archived", "report new entrant", None, None),
            ("reportverification_created", "report verification", None, None),
            ("reportverification_updated", "report verification", None, None),
            ("reportverification_archived", "report verification", None, None),
            ("reportattachment_created", "report attachment", None, None),
            ("reportattachment_updated", "report attachment", None, None),
            ("reportattachment_archived", "report attachment", None, None),
            (
                "reportproductemissionallocation_created",
                "report product emission allocation",
                None,
                None,
            ),
            (
                "reportproductemissionallocation_updated",
                "report product emission allocation",
                None,
                None,
            ),
            (
                "reportproductemissionallocation_archived",
                "report product emission allocation",
                None,
                None,
            ),
            (
                "reportemissionallocation_created",
                "report emission allocation",
                None,
                None,
            ),
            (
                "reportemissionallocation_updated",
                "report emission allocation",
                None,
                None,
            ),
            (
                "reportemissionallocation_archived",
                "report emission allocation",
                None,
                None,
            ),
            (
                "reportoperationrepresentative_created",
                "report operation representative",
                None,
                None,
            ),
            (
                "reportoperationrepresentative_updated",
                "report operation representative",
                None,
                None,
            ),
            (
                "reportoperationrepresentative_archived",
                "report operation representative",
                None,
                None,
            ),
            ("complianceperiod_created", "compliance period", None, None),
            ("complianceperiod_updated", "compliance period", None, None),
            ("complianceperiod_archived", "compliance period", None, None),
            ("complianceobligation_created", "compliance obligation", None, None),
            ("complianceobligation_updated", "compliance obligation", None, None),
            ("complianceobligation_archived", "compliance obligation", None, None),
            ("reportsignoff_created", "report sign off", None, None),
            ("reportsignoff_updated", "report sign off", None, None),
            ("reportsignoff_archived", "report sign off", None, None),
            ("compliancechargerate_created", "compliance charge rate", None, None),
            ("compliancechargerate_updated", "compliance charge rate", None, None),
            ("compliancechargerate_archived", "compliance charge rate", None, None),
            (
                "reportattachmentconfirmation_created",
                "report attachment confirmation",
                None,
                None,
            ),
            (
                "reportattachmentconfirmation_updated",
                "report attachment confirmation",
                None,
                None,
            ),
            (
                "reportattachmentconfirmation_archived",
                "report attachment confirmation",
                None,
                None,
            ),
            ("compliancereport_created", "compliance report", None, None),
            ("compliancereport_updated", "compliance report", None, None),
            ("compliancereport_archived", "compliance report", None, None),
            (
                "compliancereportversion_created",
                "compliance report version",
                None,
                None,
            ),
            (
                "compliancereportversion_updated",
                "compliance report version",
                None,
                None,
            ),
            (
                "compliancereportversion_archived",
                "compliance report version",
                None,
                None,
            ),
            (
                "reportcompliancesummary_created",
                "report compliance summary",
                None,
                None,
            ),
            (
                "reportcompliancesummary_updated",
                "report compliance summary",
                None,
                None,
            ),
            (
                "reportcompliancesummary_archived",
                "report compliance summary",
                None,
                None,
            ),
            (
                "reportcompliancesummaryproduct_created",
                "report compliance summary product",
                None,
                None,
            ),
            (
                "reportcompliancesummaryproduct_updated",
                "report compliance summary product",
                None,
                None,
            ),
            (
                "reportcompliancesummaryproduct_archived",
                "report compliance summary product",
                None,
                None,
            ),
            ("complianceearnedcredit_created", "compliance earned credit", None, None),
            ("complianceearnedcredit_updated", "compliance earned credit", None, None),
            ("complianceearnedcredit_archived", "compliance earned credit", None, None),
            (
                "compliance_earned_credits_issued_by",
                "compliance earned credit",
                None,
                None,
            ),
            (
                "compliance_earned_credits_analyst_submitted_by",
                "compliance earned credit",
                None,
                None,
            ),
            (
                "elicensingclientoperator_created",
                "elicensing client operator",
                None,
                None,
            ),
            (
                "elicensingclientoperator_updated",
                "elicensing client operator",
                None,
                None,
            ),
            (
                "elicensingclientoperator_archived",
                "elicensing client operator",
                None,
                None,
            ),
            ("elicensinginvoice_created", "elicensing invoice", None, None),
            ("elicensinginvoice_updated", "elicensing invoice", None, None),
            ("elicensinginvoice_archived", "elicensing invoice", None, None),
            ("elicensinglineitem_created", "elicensing line item", None, None),
            ("elicensinglineitem_updated", "elicensing line item", None, None),
            ("elicensinglineitem_archived", "elicensing line item", None, None),
            ("elicensingpayment_created", "elicensing payment", None, None),
            ("elicensingpayment_updated", "elicensing payment", None, None),
            ("elicensingpayment_archived", "elicensing payment", None, None),
            ("elicensingadjustment_created", "elicensing adjustment", None, None),
            ("elicensingadjustment_updated", "elicensing adjustment", None, None),
            ("elicensingadjustment_archived", "elicensing adjustment", None, None),
            ("compliancepenalty_created", "compliance penalty", None, None),
            ("compliancepenalty_updated", "compliance penalty", None, None),
            ("compliancepenalty_archived", "compliance penalty", None, None),
            (
                "compliancepenaltyaccrual_created",
                "compliance penalty accrual",
                None,
                None,
            ),
            (
                "compliancepenaltyaccrual_updated",
                "compliance penalty accrual",
                None,
                None,
            ),
            (
                "compliancepenaltyaccrual_archived",
                "compliance penalty accrual",
                None,
                None,
            ),
            ("compliancepenaltyrate_created", "compliance penalty rate", None, None),
            ("compliancepenaltyrate_updated", "compliance penalty rate", None, None),
            ("compliancepenaltyrate_archived", "compliance penalty rate", None, None),
            (
                "compliancereportversionmanualhandling_created",
                "compliance report version manual handling",
                None,
                None,
            ),
            (
                "compliancereportversionmanualhandling_updated",
                "compliance report version manual handling",
                None,
                None,
            ),
            (
                "compliancereportversionmanualhandling_archived",
                "compliance report version manual handling",
                None,
                None,
            ),
            (
                "compliance_manual_handling_analyst_submitted_by",
                "compliance report version manual handling",
                None,
                None,
            ),
            (
                "compliance_manual_handling_director_decision_by",
                "compliance report version manual handling",
                None,
                None,
            ),
            ("commentthread_created", "comment thread", None, None),
            ("commentthread_updated", "comment thread", None, None),
            ("commentthread_archived", "comment thread", None, None),
            ("comment_created", "comment", None, None),
            ("comment_updated", "comment", None, None),
            ("comment_archived", "comment", None, None),
        ]

    def test_unique_user_guid_and_business_guid_constraint(self):
        # First user is `cls.test_object` from the fixture, attempt to create another user with the same user_guid and business_guid
        user2 = User(
            first_name="fname-test2",
            last_name="lname-test2",
            position_title="Manager",
            email="alicesmith@example.com",
            phone_number="+16044011234",
            user_guid="3fa85f64-5717-4562-b3fc-2c963f66afa6",
            business_guid="11111111-1111-1111-1111-111111111111",
            app_role=AppRole.objects.get(role_name="cas_admin"),
        )

        with self.assertRaises(
            ValidationError, msg="User with this User guid already exists."
        ):
            user2.save()

    def test_business_guid_not_null_constraint(self):
        # First user is `cls.test_object` from the fixture, attempt to create another user with the same user_guid and business_guid
        user2 = User(
            first_name="fname-test2",
            last_name="lname-test2",
            position_title="Manager",
            email="alicesmith@example.com",
            phone_number="+16044011234",
            user_guid="3fa85f64-5717-4562-b3fc-2c963f66afa6",
            business_guid=None,
        )

        with self.assertRaises(ValidationError, msg="This field cannot be null."):
            user2.save()

    def test_bceid_business_name_not_null_constraint(self):
        # First user is `cls.test_object` from the fixture, attempt to create another user with the same user_guid and business_guid
        user2 = User(
            first_name="fname-test2",
            last_name="lname-test2",
            position_title="Manager",
            email="alicesmith@example.com",
            phone_number="+16044011234",
            user_guid="3fa85f64-5717-4562-b3fc-2c963f66afa6",
            business_guid="11111111-1111-1111-1111-111111111111",
            bceid_business_name=None,
        )

        with self.assertRaises(ValidationError, msg="This field cannot be blank."):
            user2.save()

    def test_get_user_full_name(self):
        user = User.objects.first()
        self.assertEqual(user.get_full_name(), f"{user.first_name} {user.last_name}")


class UserRlsTest(BaseTestCase):
    def test_user_rls_all_users(self):
        user = User.objects.first()

        def select_function(cursor):
            RlsMiddleware._set_user_guid_and_role(cursor, user)
            cursor.execute(
                """
                    select * from "erc"."user"
                    WHERE user_guid = (current_setting('my.guid', true)::uuid)
                """
            )
            return cursor.rowcount

        def forbidden_select_function(cursor):
            RlsMiddleware._set_user_guid_and_role(cursor, user)
            cursor.execute(
                """
                    select * from "erc"."user"
                    where user_guid != (current_setting('my.guid', true)::uuid)
                """
            )
            return cursor.rowcount

        def insert_function(cursor, guid):
            buisiness_guid = str(uuid.uuid4())
            cursor.execute(
                """
                    insert into erc.user (user_guid, business_guid, bceid_business_name, app_role_id, first_name, last_name, position_title, email, phone_number)
                    values (%s, %s, 'business', 'industry_user', 'a', 'b', 'c', 'd@d.ca', '')
                """,
                (
                    guid,
                    buisiness_guid,
                ),
            )
            return cursor.rowcount

        def update_function(cursor):
            cursor.execute(
                """
                    update "erc"."user"
                    set first_name = 'updated'
                    where user_guid = (current_setting('my.guid', true)::uuid)
                """
            )
            return cursor.rowcount

        def forbidden_update_function(cursor):
            cursor.execute(
                """
                    update "erc"."user"
                    set first_name = 'updated'
                    where user_guid != (current_setting('my.guid', true)::uuid)
                """
            )
            return cursor.rowcount

        with connection.cursor() as cursor:
            for role in [
                "industry_user",
                "cas_analyst",
                "cas_director",
                "cas_view_only",
                "cas_admin",
            ]:
                set_role_statement = f"set role {role}"
                cursor.execute(set_role_statement)
                assert select_function(cursor) == 1
                assert forbidden_select_function(cursor) == 0
                assert update_function(cursor) == 1
                if role != "cas_admin":
                    assert forbidden_update_function(cursor) == 0
                cursor.execute("set role postgres")
                insert_guid = str(uuid.uuid4())
                cursor.execute(
                    "set my.guid = %s",
                    [
                        insert_guid,
                    ],
                )
                cursor.execute(set_role_statement)
                assert insert_function(cursor, insert_guid) == 1
