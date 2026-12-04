from itertools import cycle
from typing import ClassVar

from common.tests.utils.helpers import BaseTestCase
from django.core.exceptions import ValidationError
from django.db import ProgrammingError, transaction
from django.utils import timezone
from model_bakery import baker
from model_bakery.baker import make_recipe
from registration.models import (
    Activity,
    BcObpsRegulatedOperation,
    Operation,
    User,
)
from registration.models.business_role import BusinessRole
from registration.models.contact import Contact
from registration.tests.constants import (
    ADDRESS_FIXTURE,
    BC_GREENHOUSE_GAS_ID_FIXTURE,
    BC_OBPS_REGULATED_OPERATION_FIXTURE,
    CONTACT_FIXTURE,
    DOCUMENT_FIXTURE,
    OPERATION_FIXTURE,
    OPERATOR_FIXTURE,
    TIMESTAMP_COMMON_FIELDS,
    USER_FIXTURE,
)
from registration.tests.utils.bakers import operation_baker
from rls.tests.helpers import (
    assert_policies_for_cas_roles,
    assert_policies_for_industry_user,
)


class OperationModelTest(BaseTestCase):
    fixtures: ClassVar[list[str]] = [
        ADDRESS_FIXTURE,
        USER_FIXTURE,
        CONTACT_FIXTURE,
        OPERATOR_FIXTURE,
        OPERATION_FIXTURE,
        DOCUMENT_FIXTURE,
        BC_OBPS_REGULATED_OPERATION_FIXTURE,
        BC_GREENHOUSE_GAS_ID_FIXTURE,
        BC_GREENHOUSE_GAS_ID_FIXTURE,
    ]

    @classmethod
    def setUpTestData(cls):
        cls.test_object = make_recipe(
            "registration.tests.utils.operation",
            swrs_facility_id=6565,
            status=Operation.Statuses.REGISTERED,
        )
        Operation.objects.filter(swrs_facility_id__isnull=False).first()

        cls.test_object.activities.set(
            [
                Activity.objects.create(
                    name="test",
                    applicable_to=Activity.Applicability.ALL,
                    slug="test",
                    regulated_name="test regulated name",
                    weight=100,
                ),
                Activity.objects.create(
                    name="test2",
                    applicable_to=Activity.Applicability.LFO,
                    slug="test2",
                    regulated_name="test2 regulated name",
                    weight=200,
                ),
            ]
        )
        cls.test_object.regulated_products.set(
            [
                make_recipe(
                    "registration.tests.utils.regulated_product",
                    name="test",
                    unit="test unit",
                    is_regulated=True,
                ),
                make_recipe(
                    "registration.tests.utils.regulated_product",
                    name="test2",
                    unit="test2 unit2",
                    is_regulated=False,
                ),
            ]
        )
        cls.field_data = [
            *TIMESTAMP_COMMON_FIELDS,
            ("id", "ID", None, None),
            ("name", "name", 1000, None),
            ("type", "type", 1000, None),
            ("naics_code", "naics code", None, None),
            ("secondary_naics_code", "secondary naics code", None, None),
            ("tertiary_naics_code", "tertiary naics code", None, None),
            ("regulated_products", "regulated products", None, 2),
            ("activities", "activities", None, 2),
            ("swrs_facility_id", "swrs facility id", None, None),
            ("bcghg_id", "bcghg id", None, None),
            ("submission_date", "submission date", None, None),
            ("documents", "document", None, None),
            ("bc_obps_regulated_operation", "bc obps regulated operation", None, None),
            ("operator", "operator", None, None),
            ("status", "status", 1000, None),
            ("multiple_operators", "multiple operator", None, None),
            (
                "facility_designated_operations",
                "facility designated operation timeline",
                None,
                None,
            ),
            ("facility_snapshot", "facility snapshot", None, None),
            (
                "designated_operators",
                "operation designated operator timeline",
                None,
                None,
            ),
            ("facilities", "facility", None, None),
            ("report", "report", None, None),
            ("registration_purpose", "registration purpose", 1000, None),
            ("opted_in_operation", "opted in operation", None, None),
            ("transfer_events", "transfer event", None, None),
            ("transfer_events", "transfer event", None, None),
            ("restart_events", "restart event", None, None),
            ("closure_events", "closure event", None, None),
            ("temporary_shutdown_events", "temporary shutdown event", None, None),
            ("contacts", "contacts", None, None),
            ("date_of_first_shipment", "date of first shipment", 1000, None),
            ("status", "status", 1000, None),
        ]

    def test_unique_boro_id_per_operation(self):
        boro_id_instance = baker.make(BcObpsRegulatedOperation, id="22-0001")
        operation_instance: Operation = make_recipe(
            "registration.tests.utils.operation", status=Operation.Statuses.REGISTERED
        )

        operation_instance.bc_obps_regulated_operation = boro_id_instance
        operation_instance.save(update_fields=["bc_obps_regulated_operation"])

        with self.assertRaises(
            ValidationError,
            msg="Operation with this Bc obps regulated operation already exists.",
        ):
            make_recipe(
                "registration.tests.utils.operation",
                bc_obps_regulated_operation=boro_id_instance,
                status=Operation.Statuses.REGISTERED,
            )

    def test_generate_unique_boro_id_existing_id(self):
        existing_id = baker.make(
            BcObpsRegulatedOperation, id="22-0001"
        )  # Example existing ID for the current year
        self.test_object.bc_obps_regulated_operation = existing_id
        cas_director = make_recipe("registration.tests.utils.cas_director")
        self.test_object.generate_unique_boro_id(user_guid=cas_director.user_guid)
        self.assertEqual(
            self.test_object.bc_obps_regulated_operation,
            existing_id,
            "Should not change the existing ID.",
        )

    def test_generate_unique_boro_id_no_existing_id(self):
        # Case: No existing BORO ID
        self.test_object.bc_obps_regulated_operation = None
        cas_director = make_recipe("registration.tests.utils.cas_director")
        self.test_object.generate_unique_boro_id(user_guid=cas_director.user_guid)
        current_year = timezone.now().year % 100
        expected_id = f"{current_year:02d}-0001"  # Assuming the first ID for the year
        self.assertEqual(
            self.test_object.bc_obps_regulated_operation.pk,
            expected_id,
        )

    def test_generate_unique_boro_id_multiple_existing_ids_same_year(self):
        current_year = timezone.now().year % 100
        # Case: Multiple existing BORO IDs for the current year
        existing_ids = [
            f"{current_year:02d}-0002",
            f"{current_year:02d}-0003",
            f"{current_year:02d}-0001",
        ]
        for existing_id in existing_ids:
            make_recipe(
                "registration.tests.utils.operation",
                bc_obps_regulated_operation=baker.make(
                    BcObpsRegulatedOperation, id=existing_id
                ),
                status=Operation.Statuses.REGISTERED,
            )

        self.test_object.bc_obps_regulated_operation = None
        cas_director = make_recipe("registration.tests.utils.cas_director")
        self.test_object.generate_unique_boro_id(user_guid=cas_director.user_guid)
        expected_id = f"{current_year:02d}-0004"
        self.assertEqual(
            self.test_object.bc_obps_regulated_operation.pk,
            expected_id,
        )

    def test_generate_unique_boro_id_multiple_existing_ids_different_year(self):
        # Case: Multiple existing BORO IDs for the current year
        existing_ids = ["22-0001", "22-0002", "22-0003"]
        for existing_id in existing_ids:
            make_recipe(
                "registration.tests.utils.operation",
                bc_obps_regulated_operation=baker.make(
                    BcObpsRegulatedOperation, id=existing_id
                ),
                status=Operation.Statuses.REGISTERED,
            )

        self.test_object.bc_obps_regulated_operation = None
        cas_director = make_recipe("registration.tests.utils.cas_director")
        self.test_object.generate_unique_boro_id(user_guid=cas_director.user_guid)
        current_year = timezone.now().year % 100
        expected_id = f"{current_year:02d}-0001"
        self.assertEqual(
            self.test_object.bc_obps_regulated_operation.pk,
            expected_id,
        )

    def test_unique_swrs_facility_id_constraint(self):
        # First operation is `cls.test_object` from the fixture, attempt to create another operation with matching swrs_facility_id
        invalid_operation = operation_baker()
        invalid_operation.swrs_facility_id = self.test_object.swrs_facility_id

        with self.assertRaises(
            ValidationError, msg="Operation with this Swrs facility id already exists."
        ):
            invalid_operation.save()

    def test_user_has_access_to_operation(self):
        random_user_operator = make_recipe("registration.tests.utils.user_operator")
        operation_for_random_user_operator = make_recipe(
            "registration.tests.utils.operation", operator=random_user_operator.operator
        )
        approved_user_operator = make_recipe(
            "registration.tests.utils.approved_user_operator", user=User.objects.first()
        )

        operation_for_approved_user_operator = make_recipe(
            "registration.tests.utils.operation",
            operator=approved_user_operator.operator,
        )
        self.assertFalse(
            operation_for_random_user_operator.user_has_access(
                approved_user_operator.user.user_guid
            ),
            "There is no approved user-operator association.",
        )
        self.assertTrue(
            operation_for_approved_user_operator.user_has_access(
                approved_user_operator.user.user_guid
            ),
            "There is an approved user-operator association.",
        )

    def test_get_operation_representatives(self):
        # a senior officer for this operation
        officer = baker.make(
            Contact,
            business_role=BusinessRole.objects.get(role_name="Senior Officer"),
        )
        # operation rep for this operation
        operation_rep = baker.make(
            Contact,
            business_role=BusinessRole.objects.get(
                role_name="Operation Representative"
            ),
        )
        # set contacts for the operation
        self.test_object.contacts.set([officer, operation_rep])

        # someone else's operation rep
        baker.make(
            Contact,
            business_role=BusinessRole.objects.get(
                role_name="Operation Representative"
            ),
        )

        result = self.test_object.get_operation_representatives()
        assert result.count() == 1
        assert result[0].email == operation_rep.email


class OperationTriggerTests(BaseTestCase):
    def setUp(self):
        self.registered_operation = make_recipe(
            "registration.tests.utils.operation",
            status=Operation.Statuses.REGISTERED,
        )
        self.non_registered_operation = make_recipe(
            "registration.tests.utils.operation",
            status=cycle(
                [
                    Operation.Statuses.DRAFT,
                    Operation.Statuses.NOT_STARTED,
                    Operation.Statuses.DECLINED,
                ]
            ),
        )

    def test_initial_values_null(self):
        self.assertIsNone(self.registered_operation.bc_obps_regulated_operation)
        self.assertIsNone(self.registered_operation.bcghg_id)

    def test_assign_id_with_non_registered_status_fails(self):
        fields = {
            "bc_obps_regulated_operation": "registration.tests.utils.boro_id",
            "bcghg_id": "registration.tests.utils.bcghg_id",
        }

        for field, recipe in fields.items():
            field_instance = make_recipe(recipe)
            with self.assertRaises(ProgrammingError) as cm:
                setattr(self.non_registered_operation, field, field_instance)
                with transaction.atomic():
                    self.non_registered_operation.save()
            self.assertIn(
                f"Cannot assign {field} to Operation unless status is Registered",
                str(cm.exception),
            )

    def test_assign_both_ids_with_registered_status_succeeds(self):
        self.registered_operation.bcghg_id = make_recipe(
            "registration.tests.utils.bcghg_id"
        )
        self.registered_operation.bc_obps_regulated_operation = make_recipe(
            "registration.tests.utils.boro_id"
        )
        self.registered_operation.save()
        self.assertIsNotNone(self.registered_operation.bcghg_id)
        self.assertIsNotNone(self.registered_operation.bc_obps_regulated_operation)

    def test_change_status_then_assign_id_succeeds(self):
        self.non_registered_operation.status = Operation.Statuses.REGISTERED
        self.non_registered_operation.save()
        self.non_registered_operation.bcghg_id = make_recipe(
            "registration.tests.utils.bcghg_id"
        )
        self.non_registered_operation.save()
        self.assertIsNotNone(self.non_registered_operation.bcghg_id)

    def test_create_operation_with_id_and_non_registered_status_fails(self):
        # Ensure creating an operation with an ID and non-Registered status fails
        with self.assertRaises(ProgrammingError) as cm:
            make_recipe(
                "registration.tests.utils.operation",
                status=Operation.Statuses.DRAFT,
                bcghg_id=make_recipe("registration.tests.utils.bcghg_id"),
            )
        self.assertIn(
            "Cannot assign bcghg_id to Operation unless status is Registered",
            str(cm.exception),
        )


#  RLS tests
class TestOperationRls(BaseTestCase):
    def test_operation_rls_industry_user(self):
        approved_user_operator = make_recipe(
            "registration.tests.utils.approved_user_operator"
        )
        # operation belonging to the approved user operator
        approved_operation = make_recipe(
            "registration.tests.utils.operation",
            operator=approved_user_operator.operator,
        )

        random_operator = make_recipe("registration.tests.utils.operator")
        # operation belonging to a random operator
        random_operation = make_recipe(
            "registration.tests.utils.operation", operator=random_operator
        )

        assert Operation.objects.count() == 2  # Two operations created

        def select_function(cursor):
            Operation.objects.get(id=approved_operation.id)

        def forbidden_select_function(cursor):
            Operation.objects.get(id=random_operation.id)

        def insert_function(cursor):
            Operation.objects.create(
                name="Sample Operation Name",
                type=Operation.Types.LFO,
                operator=approved_user_operator.operator,
                status="Not Started",
            )

        def forbidden_insert_function(cursor):
            cursor.execute(
                """
                    INSERT INTO "erc"."operation" (
                        id,
                        name,
                        type,
                        operator_id,
                        status
                    ) VALUES (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s
                    )
                """,
                (
                    "7f83c2a1-56f4-4bc5-b4ce-bc1f18a72e03",
                    "Sample Operation Name",
                    "LFO",
                    random_operator.id,
                    "Not Started",
                ),
            )

        def update_function(cursor):
            return Operation.objects.filter(id=approved_operation.id).update(
                name="name updated"
            )

        def forbidden_update_function(cursor):
            return Operation.objects.filter(id=random_operation.id).update(
                name="name updated"
            )

        assert_policies_for_industry_user(
            Operation,
            approved_user_operator.user,
            select_function=select_function,
            insert_function=insert_function,
            update_function=update_function,
            forbidden_select_function=forbidden_select_function,
            forbidden_insert_function=forbidden_insert_function,
            forbidden_update_function=forbidden_update_function,
        )

    def test_operation_rls_cas_users(self):

        make_recipe(
            "registration.tests.utils.operation",
            _quantity=5,
            operator=make_recipe("registration.tests.utils.operator"),
            status=Operation.Statuses.REGISTERED,
        )

        # we have to create up here because in the update_function, the role is cas, and they don't have permission to create bcghg ids
        bcghg_id = make_recipe("registration.tests.utils.bcghg_id")

        def select_function(cursor):
            assert Operation.objects.count() == 5

        def update_function(cursor):
            updated_operation = Operation.objects.first()
            updated_operation.bcghg_id = bcghg_id
            updated_operation.save()

            assert Operation.objects.filter(bcghg_id__isnull=False).count() == 1

        assert_policies_for_cas_roles(
            Operation, select_function=select_function, update_function=update_function
        )


class OperationRlsTest(BaseTestCase):
    def test_operation_rls_industry_user(self):
        approved_user_operator = make_recipe(
            "registration.tests.utils.approved_user_operator"
        )
        approved_operator = approved_user_operator.operator
        other_operator = make_recipe("registration.tests.utils.operator")
        approved_operation = make_recipe(
            "registration.tests.utils.operation",
            operator=approved_user_operator.operator,
        )
        other_operation = make_recipe(
            "registration.tests.utils.operation", operator=other_operator
        )

        previously_owned_operation = make_recipe(
            "registration.tests.utils.operation", operator=other_operator
        )
        make_recipe(
            "registration.tests.utils.operation_designated_operator_timeline",
            operator=approved_user_operator.operator,
            operation=previously_owned_operation,
            start_date="2009-01-01",
            end_date="2012-12-31",
        )

        def select_function(cursor):
            Operation.objects.get(id=approved_operation.id)
            Operation.objects.get(id=previously_owned_operation.id)

        def forbidden_select_function(cursor):
            Operation.objects.get(id=other_operation.id)

        def insert_function(cursor):
            Operation.objects.create(
                name="inserted operation",
                type=Operation.Types.SFO,
                operator=approved_operator,
            )

        def forbidden_insert_function(cursor):
            Operation.objects.create(
                name="bad insert", type=Operation.Types.SFO, operator=other_operator
            )

        def update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."operation"
                    SET name = 'updated'
                    WHERE id = %s
                """,
                (str(approved_operation.id),),
            )
            return cursor.rowcount

        def forbidden_update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."operation"
                    SET name = 'should not update'
                    WHERE id = %s
                """,
                (str(other_operation.id),),
            )
            return cursor.rowcount

        assert_policies_for_industry_user(
            Operation,
            approved_user_operator.user,
            select_function=select_function,
            insert_function=insert_function,
            update_function=update_function,
            forbidden_select_function=forbidden_select_function,
            forbidden_insert_function=forbidden_insert_function,
            forbidden_update_function=forbidden_update_function,
        )

    def test_operation_rls_cas_users(self):
        test_quantity = 2
        op = make_recipe(
            "registration.tests.utils.operation",
        )
        make_recipe(
            "registration.tests.utils.operation",
        )

        def select_function(cursor):
            assert Operation.objects.count() == test_quantity

        def update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."operation"
                    SET name = 'updated'
                    WHERE id = %s
                """,
                (str(op.id),),
            )
            return cursor.rowcount

        assert_policies_for_cas_roles(
            Operation, select_function=select_function, update_function=update_function
        )
