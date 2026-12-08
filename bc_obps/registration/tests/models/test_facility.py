from itertools import cycle
from typing import ClassVar

from common.lib import pgtrigger
from common.tests.utils.helpers import BaseTestCase
from django.db.utils import ProgrammingError
from model_bakery import baker
from model_bakery.baker import make_recipe
from registration.models import Facility, Operation
from registration.tests.constants import (
    ADDRESS_FIXTURE,
    BC_GREENHOUSE_GAS_ID_FIXTURE,
    BC_OBPS_REGULATED_OPERATION_FIXTURE,
    CONTACT_FIXTURE,
    DOCUMENT_FIXTURE,
    FACILITY_FIXTURE,
    OPERATION_FIXTURE,
    OPERATOR_FIXTURE,
    TIMESTAMP_COMMON_FIELDS,
    USER_FIXTURE,
    WELL_AUTHORIZATION_NUMBER_FIXTURE,
)
from rls.tests.helpers import (
    assert_policies_for_cas_roles,
    assert_policies_for_industry_user,
)


class FacilityModelTest(BaseTestCase):
    fixtures: ClassVar[list[str]] = [
        ADDRESS_FIXTURE,
        USER_FIXTURE,
        CONTACT_FIXTURE,
        OPERATOR_FIXTURE,
        OPERATION_FIXTURE,
        DOCUMENT_FIXTURE,
        BC_OBPS_REGULATED_OPERATION_FIXTURE,
        BC_GREENHOUSE_GAS_ID_FIXTURE,
        WELL_AUTHORIZATION_NUMBER_FIXTURE,
        FACILITY_FIXTURE,
    ]

    @classmethod
    def setUpTestData(cls):
        cls.test_object = Facility.objects.first()
        cls.field_data = [
            *TIMESTAMP_COMMON_FIELDS,
            ("id", "ID", None, None),
            ("name", "name", 1000, None),
            ("type", "type", 100, None),
            ("address", "address", None, None),
            (
                "latitude_of_largest_emissions",
                "latitude of largest emissions",
                None,
                None,
            ),
            (
                "longitude_of_largest_emissions",
                "longitude of largest emissions",
                None,
                None,
            ),
            ("well_authorization_numbers", "well authorization numbers", None, None),
            ("swrs_facility_id", "swrs facility id", None, None),
            ("bcghg_id", "bcghg id", None, None),
            (
                "designated_operations",
                "facility designated operation timeline",
                None,
                None,
            ),
            ("facility_snapshot", "facility snapshot", None, None),
            ("operation", "operation", None, None),
            ("is_current_year", "is current year", None, None),
            ("starting_date", "starting date", None, None),
            ("facility_reports", "facility report", None, 0),
            ("comment_threads", "comment thread", None, None),
            ("transfer_events", "transfer event", None, None),
            ("restart_events", "restart event", None, None),
            ("closure_events", "closure event", None, None),
            ("temporary_shutdown_events", "temporary shutdown event", None, None),
        ]


class FacilityTriggerTests(BaseTestCase):
    def setUp(self):
        self.registered_operation = baker.make_recipe(
            "registration.tests.utils.operation", status=Operation.Statuses.REGISTERED
        )
        self.non_registered_operation = baker.make_recipe(
            "registration.tests.utils.operation",
            status=cycle(
                [
                    Operation.Statuses.DRAFT,
                    Operation.Statuses.NOT_STARTED,
                    Operation.Statuses.DECLINED,
                ]
            ),
        )
        self.facility_with_registered_op = baker.make_recipe(
            "registration.tests.utils.facility", operation=self.registered_operation
        )
        self.facility_with_non_registered_op = baker.make_recipe(
            "registration.tests.utils.facility", operation=self.non_registered_operation
        )

    def test_insert_null_bcghg_id_any_operation_status(self):
        # Test that a Facility can be created with null bcghg_id regardless of Operation status
        self.assertIsNone(self.facility_with_registered_op.bcghg_id)
        self.assertIsNone(self.facility_with_non_registered_op.bcghg_id)

    def test_insert_bcghg_id_with_non_registered_operation(self):
        # Test that setting bcghg_id fails if the related Operation isn't Registered
        with self.assertRaises(ProgrammingError) as cm:
            self.facility_with_non_registered_op.bcghg_id = baker.make_recipe(
                "registration.tests.utils.bcghg_id"
            )
            self.facility_with_non_registered_op.save()
        self.assertIn(
            "Cannot assign bcghg_id to Facility unless the related Operation status is Registered",
            str(cm.exception),
        )

    def test_insert_bcghg_id_with_registered_operation(self):
        # Test that setting bcghg_id succeeds if the related Operation is Registered
        self.facility_with_registered_op.bcghg_id = baker.make_recipe(
            "registration.tests.utils.bcghg_id"
        )
        self.facility_with_registered_op.save()
        self.assertIsNotNone(self.facility_with_registered_op.bcghg_id)

    def test_insert_new_facility_with_bcghg_id_and_non_registered_operation(self):
        # Test that creating a new Facility with bcghg_id and non-Registered Operation fails
        with self.assertRaises(ProgrammingError) as cm:
            baker.make_recipe(
                "registration.tests.utils.facility",
                operation=self.non_registered_operation,
                bcghg_id=baker.make_recipe("registration.tests.utils.bcghg_id"),
            )
        self.assertIn(
            "Cannot assign bcghg_id to Facility unless the related Operation status is Registered",
            str(cm.exception),
        )

    def test_change_operation_status_then_assign_bcghg_id(self):
        # Test that changing the Operation status to Registered allows assigning bcghg_id
        self.non_registered_operation.status = Operation.Statuses.REGISTERED
        self.non_registered_operation.save()
        self.facility_with_non_registered_op.bcghg_id = baker.make_recipe(
            "registration.tests.utils.bcghg_id"
        )
        self.facility_with_non_registered_op.save()
        self.assertIsNotNone(self.facility_with_non_registered_op.bcghg_id)

    def test_facility_with_preexisting_bcghg_id_allows_operation_registration(self):
        # If the facility already has a BCGHG ID because it was imported from SWRS, the user should be allowed to submit their operation registration

        # temporarily disable the trigger so that we can insert a mock facility into the test DB
        facility_bcghgid = baker.make_recipe("registration.tests.utils.bcghg_id")
        with pgtrigger.ignore(
            "registration.Facility:restrict_bcghg_id_unless_operation_registered"
        ):
            self.facility_with_non_registered_op.bcghg_id = facility_bcghgid
            self.facility_with_non_registered_op.save()

        self.facility_with_non_registered_op.operation.status = (
            Operation.Statuses.REGISTERED
        )
        self.facility_with_non_registered_op.save()

        assert (
            self.facility_with_non_registered_op.operation.status
            == Operation.Statuses.REGISTERED
        )
        assert self.facility_with_non_registered_op.bcghg_id == facility_bcghgid

    def test_facility_with_preexisting_bcghg_id_allows_facility_update(self):
        # If the facility already has a BCGHG ID because it was imported from SWRS, the user should be allowed to update the facility's information

        # temporarily disable the trigger so that we can insert a mock facility into the test DB
        facility_bcghgid = baker.make_recipe("registration.tests.utils.bcghg_id")
        with pgtrigger.ignore(
            "registration.Facility:restrict_bcghg_id_unless_operation_registered"
        ):
            self.facility_with_non_registered_op.bcghg_id = facility_bcghgid
            self.facility_with_non_registered_op.save()

        self.facility_with_non_registered_op.name = "Updated Facility Name"
        self.facility_with_non_registered_op.save()

        assert self.facility_with_non_registered_op.bcghg_id == facility_bcghgid
        assert self.facility_with_non_registered_op.name == "Updated Facility Name"


class FacilityRlsTest(BaseTestCase):
    def test_facility_rls_industry_user(self):
        approved_user_operator = make_recipe(
            "registration.tests.utils.approved_user_operator"
        )
        other_operator = make_recipe("registration.tests.utils.operator")
        approved_operation = make_recipe(
            "registration.tests.utils.operation",
            operator=approved_user_operator.operator,
            status="Registered",
        )
        approved_unregistered_operation = make_recipe(
            "registration.tests.utils.operation",
            operator=approved_user_operator.operator,
            status="Draft",
        )
        other_operation = make_recipe(
            "registration.tests.utils.operation", operator=other_operator
        )
        approved_facility = make_recipe(
            "registration.tests.utils.facility", operation=approved_operation
        )
        approved_unregistered_facility = make_recipe(
            "registration.tests.utils.facility",
            operation=approved_unregistered_operation,
        )
        other_facility = make_recipe(
            "registration.tests.utils.facility", operation=other_operation
        )

        make_recipe(
            "registration.tests.utils.operation_designated_operator_timeline",
            operator=approved_user_operator.operator,
            operation=approved_operation,
            start_date="2009-01-01",
            end_date="2012-12-31",
        )
        make_recipe(
            "registration.tests.utils.operation_designated_operator_timeline",
            operator=approved_user_operator.operator,
            operation=approved_unregistered_operation,
            start_date="2009-01-01",
            end_date="2012-12-31",
        )

        def select_function(cursor):
            Facility.objects.get(id=approved_facility.id)
            Facility.objects.get(id=other_facility.id)

        def insert_function(cursor):
            Facility.objects.create(
                name="inserted facility",
                type=Facility.Types.SINGLE_FACILITY,
                operation=approved_operation,
            )

        def forbidden_insert_function(cursor):
            cursor.execute(
                """
                    INSERT INTO "erc"."facility" (
                        name,
                        type,
                        operation_id
                    ) VALUES (
                        %s,
                        %s,
                        %s
                    )
                """,
                ("bad insert", "Single Facility", other_operation.id),
            )

        def update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."facility"
                    SET name = 'updated'
                    WHERE id = %s
                """,
                (str(approved_facility.id),),
            )
            return cursor.rowcount

        def forbidden_update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."facility"
                    SET name = 'should not update'
                    WHERE id = %s
                """,
                (str(other_facility.id),),
            )
            return cursor.rowcount

        def delete_function(cursor):
            cursor.execute(
                """
                    DELETE from "erc"."facility"
                    WHERE id = %s
                """,
                (approved_unregistered_facility.id,),
            )
            return cursor.rowcount

        def forbidden_delete_function(cursor):
            cursor.execute(
                """
                    DELETE from "erc"."facility"
                    WHERE id = %s
                """,
                (other_facility.id,),
            )
            return cursor.rowcount

        assert_policies_for_industry_user(
            Facility,
            approved_user_operator.user,
            select_function=select_function,
            insert_function=insert_function,
            update_function=update_function,
            delete_function=delete_function,
            forbidden_select_function=None,
            forbidden_insert_function=forbidden_insert_function,
            forbidden_update_function=forbidden_update_function,
            forbidden_delete_function=forbidden_delete_function,
        )

    def test_facility_rls_cas_users(self):
        test_quantity = 2
        op = make_recipe(
            "registration.tests.utils.facility",
        )
        make_recipe(
            "registration.tests.utils.facility",
        )

        def select_function(cursor):
            assert Operation.objects.count() == test_quantity

        def update_function(cursor):
            cursor.execute(
                """
                    UPDATE "erc"."facility"
                    SET name = 'updated'
                    WHERE id = %s
                """,
                (str(op.id),),
            )
            return cursor.rowcount

        assert_policies_for_cas_roles(
            Operation, select_function=select_function, update_function=update_function
        )
