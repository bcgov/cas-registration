from unittest import mock

from django.core.exceptions import ObjectDoesNotExist
from django.test import TestCase
from model_bakery import baker
from model_bakery.baker import make_recipe
from registration.models import Activity, Operation, RegulatedProduct
from registration.tests.utils.bakers import (
    bc_obps_regulated_operation_baker,
    operation_baker,
    operator_baker,
)
from reporting.models import (
    EmissionCategory,
    FacilityReport,
    ReportActivity,
    ReportEmissionAllocation,
    ReportingYear,
    ReportOperation,
    ReportProduct,
    ReportProductEmissionAllocation,
    ReportRawActivityData,
    ReportVersion,
)
from reporting.schema.report_operation import ReportOperationIn
from reporting.service.report_service import ReportService
from reporting.tests.utils.bakers import report_baker, reporting_year_baker


class TestReportService(TestCase):
    def test_throws_if_operation_doesnt_exist(self):
        baker.make(ReportingYear, reporting_year=2000)

        with self.assertRaises(ObjectDoesNotExist) as exception_context:
            ReportService.create_report(
                operation_id="00000000-00000000-00000000-00000000", reporting_year=2000
            )

        self.assertEqual(
            str(exception_context.exception),
            "Designated operator for reporting year 2000 not found for operation 00000000-00000000-00000000-00000000.",
        )

    def test_throws_if_year_doesnt_exist(self):
        operator = operator_baker({"trade_name": "test_trade_name"})
        operation = operation_baker(operator_id=operator.id, type=Operation.Types.SFO)
        make_recipe(
            "registration.tests.utils.operation_designated_operator_timeline",
            operator=operator,
            operation=operation,
            start_date="2023-01-01T00:00:00Z",
            end_date=None,
        )

        with self.assertRaises(ObjectDoesNotExist) as exception_context:
            ReportService.create_report(operation.id, reporting_year=2000)

        self.assertEqual(
            str(exception_context.exception),
            f"Designated operator for reporting year 2000 not found for operation {operation.id}.",
        )

    def test_throws_if_report_already_exists(self):
        operation = operation_baker(type=Operation.Types.LFO)
        reporting_year = reporting_year_baker(reporting_year=2002)
        _ = report_baker(operation=operation, reporting_year=reporting_year)

        with self.assertRaises(Exception) as exception_context:
            ReportService.create_report(operation.id, 2002)

        self.assertEqual(
            str(exception_context.exception),
            "A report already exists for this operation and year, unable to create a new one.",
        )

    def test_creates_report_with_right_data(self):
        with (
            mock.patch(
                "reporting.service.data_access_service.report_service.ReportDataAccessService.report_exists"
            ) as mock_report_data_access_service_report_exists,
            mock.patch(
                "registration.service.data_access_service.facility_service.FacilityDataAccessService.get_current_facilities_by_operation"
            ) as mock_facility_data_access_service_get_current_facilities_by_operation,
        ):
            mock_facilities = baker.make_recipe(
                "registration.tests.utils.facility", _quantity=3
            )

            mock_report_data_access_service_report_exists.return_value = False
            mock_facility_data_access_service_get_current_facilities_by_operation.return_value = mock_facilities

            operation = operation_baker(
                type=Operation.Types.LFO,
                bc_obps_regulated_operation=bc_obps_regulated_operation_baker(),
                status=Operation.Statuses.REGISTERED,
            )
            operation.activities.add(
                Activity.objects.get(name="Magnesium production"),
                Activity.objects.get(name="Hydrogen production"),
            )
            operation.regulated_products.add(
                RegulatedProduct.objects.get(name="Cement equivalent"),
                RegulatedProduct.objects.get(name="Mining: gold-equivalent"),
                RegulatedProduct.objects.get(name="Liquefied natural gas"),
            )
            reporting_year = reporting_year_baker(reporting_year=2101)
            make_recipe(
                "registration.tests.utils.operation_designated_operator_timeline",
                operator=operation.operator,
                operation=operation,
                start_date="2023-01-01T00:00:00Z",
                end_date=None,
            )

            # Calling the method under test
            report_version_id = ReportService.create_report(
                operation.id, reporting_year=2101
            )
            report = ReportVersion.objects.get(pk=report_version_id).report

            # Testing the report data
            self.assertEqual(report.operation.id, operation.id)
            self.assertEqual(report.operator.id, operation.operator.id)
            self.assertEqual(report.reporting_year, reporting_year)

            self.assertEqual(report.report_versions.count(), 1)
            # Testing the report version
            report_version = report.report_versions.first()
            self.assertEqual(report_version.report, report)
            self.assertFalse(report_version.is_latest_submitted)
            self.assertEqual(report_version.status, "Draft")

            # Testing the report_operation data
            self.assertSequenceEqual(
                (
                    report_version.report_operation.operator_legal_name,
                    report_version.report_operation.operator_trade_name,
                    report_version.report_operation.operation_name,
                    report_version.report_operation.operation_type,
                    report_version.report_operation.operation_bcghgid,
                    report_version.report_operation.bc_obps_regulated_operation_id,
                    report_version.report_operation.naics_code,
                    report_version.report_operation.activities.count(),
                ),
                (
                    operation.operator.legal_name,
                    operation.operator.trade_name,
                    operation.name,
                    operation.type,
                    operation.bcghg_id,
                    operation.bc_obps_regulated_operation.id,
                    operation.naics_code,
                    2,
                ),
            )

            # Testing the facilityreport data
            facility_reports = report_version.facility_reports.order_by("facility__id")
            self.assertEqual(facility_reports.count(), 3)

            mock_facilities.sort(key=lambda f: f.id)

            for index, facility in enumerate(mock_facilities):
                facility_report = facility_reports.all()[index]
                self.assertSequenceEqual(
                    (
                        facility_report.facility,
                        facility_report.facility_name,
                        facility_report.facility_type,
                        facility_report.facility_bcghgid,
                        facility_report.activities.count(),
                    ),
                    (
                        facility,
                        facility.name,
                        facility.type,
                        facility.bcghg_id,
                        2,
                    ),
                )

    def test_creates_report_with_right_data_with_transferred_operation(self):
        with (
            mock.patch(
                "reporting.service.data_access_service.report_service.ReportDataAccessService.report_exists"
            ) as mock_report_data_access_service_report_exists,
            mock.patch(
                "registration.service.data_access_service.facility_service.FacilityDataAccessService.get_current_facilities_by_operation"
            ) as mock_facility_data_access_service_get_current_facilities_by_operation,
        ):
            mock_facilities = baker.make_recipe(
                "registration.tests.utils.facility", _quantity=2
            )

            mock_report_data_access_service_report_exists.return_value = False
            mock_facility_data_access_service_get_current_facilities_by_operation.return_value = mock_facilities

            # Create two operators to simulate a transfer
            operator_old = operator_baker()
            operator_new = operator_baker()
            # Create Operation associated with the new operator
            operation = operation_baker(
                type=Operation.Types.SFO,
                bc_obps_regulated_operation=bc_obps_regulated_operation_baker(),
                status=Operation.Statuses.REGISTERED,
                operator_id=operator_new.id,
                name="Gimli's Mines of Moria",
            )
            operation.activities.add(
                Activity.objects.get(name="Magnesium production"),
                Activity.objects.get(name="Hydrogen production"),
            )
            operation.regulated_products.add(
                RegulatedProduct.objects.get(name="Cement equivalent"),
                RegulatedProduct.objects.get(name="Mining: gold-equivalent"),
                RegulatedProduct.objects.get(name="Liquefied natural gas"),
            )

            # Create timeline entries to simulate a transfer happened from operator_old to operator_new after the end of the reporting year
            make_recipe(
                "registration.tests.utils.operation_designated_operator_timeline",
                operator=operator_old,
                operation=operation,
                start_date="2020-01-01T00:00:00Z",
                end_date="2025-03-01T00:00:00Z",
            )
            make_recipe(
                "registration.tests.utils.operation_designated_operator_timeline",
                operator=operator_new,
                operation=operation,
                start_date="2025-03-02T00:00:00Z",
                end_date=None,
            )
            # Create contacts for the old operator because they will be used as operation representatives instead of the operation contacts
            contacts = baker.make_recipe(
                "registration.tests.utils.contact",
                operator=operator_old,
                business_role_id="Operation Representative",
                _quantity=3,
            )
            # Contacts with any business role are selectable
            senior_officer = baker.make_recipe(
                "registration.tests.utils.contact",
                operator=operator_old,
                business_role_id="Senior Officer",
            )
            # Assigned to the operation, but must not be pre-selected for a transferred operation
            operation.contacts.add(contacts[0])

            # Calling the method under test
            report_version_id = ReportService.create_report(
                operation.id, reporting_year=2024
            )
            report = ReportVersion.objects.get(pk=report_version_id).report

            # Testing the report data
            self.assertEqual(report.operation.id, operation.id)
            self.assertEqual(report.operator.id, operator_old.id)
            self.assertEqual(report.reporting_year.reporting_year, 2024)
            self.assertEqual(report.report_versions.count(), 1)
            # Testing the report version
            report_version = report.report_versions.first()
            self.assertEqual(report_version.report, report)
            self.assertFalse(report_version.is_latest_submitted)
            self.assertEqual(report_version.status, "Draft")

            # Testing the report_operation data
            # NOTE: This test will need to be updated when we improve our handling for transferred operations
            self.assertSequenceEqual(
                (
                    report_version.report_operation.operator_legal_name,
                    report_version.report_operation.operator_trade_name,
                    report_version.report_operation.operation_name,
                    report_version.report_operation.operation_type,
                    report_version.report_operation.operation_bcghgid,
                    report_version.report_operation.bc_obps_regulated_operation_id,
                    report_version.report_operation.naics_code,
                    report_version.report_operation.activities.count(),
                ),
                (
                    operator_old.legal_name,
                    operator_old.trade_name,
                    operation.name,
                    operation.type,
                    operation.bcghg_id,
                    operation.bc_obps_regulated_operation.id,
                    operation.naics_code,
                    2,
                ),
            )
            # Testing the operation representatives come from the contacts of the original operator
            operation_representatives = (
                report_version.report_operation_representatives.all().order_by(
                    "representative_name"
                )
            )

            self.assertEqual(operation_representatives.count(), 4)
            self.assertSetEqual(
                {rep.representative_name for rep in operation_representatives},
                {contact.get_full_name() for contact in [*contacts, senior_officer]},
            )
            # No representative is pre-selected for a transferred operation
            self.assertFalse(
                operation_representatives.filter(selected_for_report=True).exists()
            )

    def test_save_report_operation_updates_fields_and_relationships(self):
        operation = operation_baker(type=Operation.Types.LFO)
        reporting_year = reporting_year_baker(reporting_year=2101)
        report_version = report_baker(
            operation=operation, reporting_year=reporting_year
        )

        # Create input data for the ReportOperationIn object
        data = ReportOperationIn(
            operator_legal_name="Updated Legal Name",
            operator_trade_name="Updated Trade Name",
            operation_name="Updated Operation Name",
            operation_type="Updated Operation Type",
            operation_bcghgid="Updated BC GHID",
            bc_obps_regulated_operation_id="Updated Regulated Operation ID",
            activities=[18, 14],
            regulated_products=[2, 13],
            operation_representative_name=[1, 2],
            operation_report_type="New Report Type",
            registration_purpose="OBPS Regulated Operation",
        )

        with (
            mock.patch(
                "reporting.service.report_service.ReportOperation.objects.get"
            ) as mock_get,
            mock.patch(
                "reporting.service.report_service.ReportOperationRepresentative.objects.filter"
            ) as mock_filter,
            mock.patch(
                "reporting.service.report_service.FacilityReport.objects.filter"
            ) as mock_facility_filter,
            mock.patch(
                "reporting.service.report_service.FacilityReport.objects.get"
            ) as mock_facility_get,
            mock.patch(
                "reporting.service.report_service.Activity.objects.filter"
            ) as mock_activity_filter,
            mock.patch(
                "reporting.service.report_service.RegulatedProduct.objects.filter"
            ) as mock_regulated_product_filter,
        ):
            mock_report_operation = mock.MagicMock(spec=ReportOperation)
            mock_get.return_value = mock_report_operation

            mock_filter.return_value.update.return_value = None

            # Mock FacilityReport behavior
            mock_facility_report = mock.MagicMock(
                spec=FacilityReport, report_version_id=report_version.id, id=999
            )
            mock_facility_reports = [
                mock.MagicMock(spec=FacilityReport, report_version_id=report_version.id)
                for _ in range(3)
            ]
            mock_facility_get.return_value = mock_facility_report
            mock_facility_filter.return_value = mock_facility_reports

            # Mock Activity filtering
            mock_activity_1 = mock.MagicMock(spec=Activity, name="Hydrogen production")
            mock_activity_2 = mock.MagicMock(spec=Activity, name="Magnesium production")
            mock_activity_filter.return_value = [mock_activity_1, mock_activity_2]

            # Mock RegulatedProduct filtering
            mock_regulated_product_1 = mock.MagicMock(
                spec=RegulatedProduct, name="Cement equivalent"
            )
            mock_regulated_product_2 = mock.MagicMock(
                spec=RegulatedProduct, name="Mining: gold-equivalent"
            )
            mock_regulated_product_filter.return_value = [
                mock_regulated_product_1,
                mock_regulated_product_2,
            ]

            ReportService.save_report_operation(report_version.id, data)

            mock_report_operation.activities.set.assert_called_once_with(
                [mock_activity_1, mock_activity_2]
            )

            mock_report_operation.regulated_products.set.assert_called_once_with(
                [mock_regulated_product_1, mock_regulated_product_2]
            )

            # Verify that other fields were updated correctly
            mock_report_operation.operator_legal_name = data.operator_legal_name
            mock_report_operation.operator_trade_name = data.operator_trade_name
            mock_report_operation.operation_name = data.operation_name
            mock_report_operation.operation_type = data.operation_type
            mock_report_operation.operation_bcghgid = data.operation_bcghgid
            mock_report_operation.bc_obps_regulated_operation_id = (
                data.bc_obps_regulated_operation_id
            )
            mock_report_operation.operation_report_type = data.operation_report_type

    def test_get_registration_purpose_by_version_id_returns_correct_data(self):
        """
        Test that the service retrieves the correct registration purpose
        for a given report version ID.
        """
        self.report_version = baker.make_recipe("reporting.tests.utils.report_version")
        self.report_operation = make_recipe(
            "reporting.tests.utils.report_operation", report_version=self.report_version
        )
        retrieved_data = ReportService.get_registration_purpose_by_version_id(
            version_id=self.report_version.id
        )
        self.assertIsNotNone(retrieved_data)
        self.assertEqual(
            retrieved_data["registration_purpose"],
            self.report_operation.registration_purpose,
        )

    def test_deletes_child_report_product_records_on_product_set_change(self):
        operator = baker.make_recipe("registration.tests.utils.operator")
        operation = operation_baker(type=Operation.Types.LFO, operator_id=operator.id)
        report = baker.make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = baker.make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        report_operation = baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )
        report_operation.regulated_products.set([1, 2, 3])
        facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report", report_version=report_version
        )
        report_product_1 = baker.make_recipe(
            "reporting.tests.utils.report_product",
            report_version=report_version,
            facility_report=facility_report,
            product_id=1,
        )
        report_product_2 = baker.make_recipe(
            "reporting.tests.utils.report_product",
            report_version=report_version,
            facility_report=facility_report,
            product_id=2,
        )
        report_product_3 = baker.make_recipe(
            "reporting.tests.utils.report_product",
            report_version=report_version,
            facility_report=facility_report,
            product_id=3,
        )

        data = ReportOperationIn(
            operator_legal_name="Updated Legal Name",
            operator_trade_name="Updated Trade Name",
            operation_name="Updated Operation Name",
            operation_type="Updated Operation Type",
            operation_bcghgid="Updated BC GHID",
            bc_obps_regulated_operation_id="Updated Regulated Operation ID",
            activities=[18, 14],
            regulated_products=[1],
            operation_representative_name=[1, 2],
            operation_report_type="New Report Type",
            registration_purpose="OBPS Regulated Operation",
        )

        ReportService.save_report_operation(report_version.id, data)

        report_operation.refresh_from_db()

        assert ReportProduct.objects.filter(id=report_product_1.id).exists()
        assert not ReportProduct.objects.filter(id=report_product_2.id).exists()
        assert not ReportProduct.objects.filter(id=report_product_3.id).exists()

    def test_lfo_adds_newly_selected_operation_activities_to_existing_facility(self):
        """
        For LFOs, when a facility already has activities and the user adds new
        activities at the operation level, those newly-selected operation activities
        are added to the facility report (so they appear pre-selected in the
        operation list on the Review Facility Information page). Activities removed
        from the operation are also removed from the facility.
        """
        operator = baker.make_recipe("registration.tests.utils.operator")
        operation = operation_baker(type=Operation.Types.LFO, operator_id=operator.id)
        report = baker.make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = baker.make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        report_operation = baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )
        report_operation.activities.set([1, 2, 3])
        facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report", report_version=report_version
        )
        facility_report.activities.set([1, 2, 3])
        report_activity = baker.make_recipe(
            "reporting.tests.utils.report_activity",
            facility_report=facility_report,
            activity_id=1,
        )

        data = ReportOperationIn(
            operator_legal_name="Updated Legal Name",
            operator_trade_name="Updated Trade Name",
            operation_name="Updated Operation Name",
            operation_type="Linear Facilities Operation",
            operation_bcghgid="Updated BC GHID",
            bc_obps_regulated_operation_id="Updated Regulated Operation ID",
            # Operation activities change: keep 1, drop 2 & 3, add 18 & 14
            activities=[1, 18, 14],
            regulated_products=[1],
            operation_representative_name=[1, 2],
            operation_report_type="New Report Type",
            registration_purpose="OBPS Regulated Operation",
        )

        ReportService.save_report_operation(report_version.id, data)

        facility_report.refresh_from_db()

        # Newly-selected operation activities (18, 14) are added.
        # Activities deselected at the operation level (2, 3) are removed.
        self.assertQuerySetEqual(
            facility_report.activities.all(),
            Activity.objects.filter(id__in=[1, 18, 14]),
            ordered=False,
        )
        # Existing report activity rows for kept activities are preserved.
        self.assertQuerySetEqual(
            facility_report.reportactivity_records.all(),
            [report_activity],
            ordered=False,
        )

    def test_lfo_does_not_re_add_operation_activities_deselected_at_facility_level(
        self,
    ):
        """
        For LFOs, an operation activity the user deselected at the facility level
        must not be re-added when the operation is saved again; only newly selected
        operation activities are added to the facility.
        """
        operator = baker.make_recipe("registration.tests.utils.operator")
        operation = operation_baker(type=Operation.Types.LFO, operator_id=operator.id)
        report = baker.make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = baker.make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        report_operation = baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )
        report_operation.activities.set([1, 2])
        facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report", report_version=report_version
        )
        # Operation activity 2 was deselected at the facility level
        facility_report.activities.set([1])

        for activities, expected_facility_activity_ids in [
            # Saving the operation without changing its activities keeps the deselection
            ([1, 2], [1]),
            # Selecting a new operation activity adds only that activity
            ([1, 2, 18], [1, 18]),
        ]:
            data = ReportOperationIn(
                operator_legal_name="Updated Legal Name",
                operator_trade_name="Updated Trade Name",
                operation_name="Updated Operation Name",
                operation_type="Linear Facilities Operation",
                operation_bcghgid="Updated BC GHID",
                bc_obps_regulated_operation_id="Updated Regulated Operation ID",
                activities=activities,
                regulated_products=[1],
                operation_representative_name=[1, 2],
                operation_report_type="New Report Type",
                registration_purpose="OBPS Regulated Operation",
            )

            ReportService.save_report_operation(report_version.id, data)

            facility_report.refresh_from_db()
            self.assertQuerySetEqual(
                facility_report.activities.all(),
                Activity.objects.filter(id__in=expected_facility_activity_ids),
                ordered=False,
            )

    def test_lfo_sets_initial_activities_for_facility_without_activities(self):
        """
        Test that for LFOs, when a facility has no activities yet,
        updating operation-level activities DOES set the facility's activities.
        This allows initial setup of activities.
        """
        operator = baker.make_recipe("registration.tests.utils.operator")
        operation = operation_baker(type=Operation.Types.LFO, operator_id=operator.id)
        report = baker.make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = baker.make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        report_operation = baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )
        report_operation.activities.set([1, 2, 3])
        facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report", report_version=report_version
        )
        # Facility has NO activities initially

        data = ReportOperationIn(
            operator_legal_name="Updated Legal Name",
            operator_trade_name="Updated Trade Name",
            operation_name="Updated Operation Name",
            operation_type="Linear Facilities Operation",
            operation_bcghgid="Updated BC GHID",
            bc_obps_regulated_operation_id="Updated Regulated Operation ID",
            activities=[18, 14],
            regulated_products=[1],
            operation_representative_name=[1, 2],
            operation_report_type="New Report Type",
            registration_purpose="OBPS Regulated Operation",
        )

        ReportService.save_report_operation(report_version.id, data)

        facility_report.refresh_from_db()

        # Activities SHOULD be set since facility had no activities before
        assert facility_report.activities.count() == 2
        self.assertQuerySetEqual(
            facility_report.activities.all(),
            Activity.objects.filter(id__in=[18, 14]),
            ordered=False,
        )

    def test_lfo_does_not_update_activities_for_completed_facility_report(self):
        """
        Once a facility report is marked as completed, newly-selected operation-level
        activities must NOT propagate to that facility's activities.
        """
        operator = baker.make_recipe("registration.tests.utils.operator")
        operation = operation_baker(type=Operation.Types.LFO, operator_id=operator.id)
        report = baker.make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = baker.make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        report_operation = baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )
        report_operation.activities.set([1, 2, 3])
        facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=report_version,
            is_completed=True,
        )
        facility_report.activities.set([1, 2, 3])

        data = ReportOperationIn(
            operator_legal_name="Updated Legal Name",
            operator_trade_name="Updated Trade Name",
            operation_name="Updated Operation Name",
            operation_type="Linear Facilities Operation",
            operation_bcghgid="Updated BC GHID",
            bc_obps_regulated_operation_id="Updated Regulated Operation ID",
            activities=[1, 2, 3, 18, 14],
            regulated_products=[1],
            operation_representative_name=[1, 2],
            operation_report_type="New Report Type",
            registration_purpose="OBPS Regulated Operation",
        )

        ReportService.save_report_operation(report_version.id, data)

        facility_report.refresh_from_db()

        # The completed facility's activities are unchanged.
        self.assertQuerySetEqual(
            facility_report.activities.all(),
            Activity.objects.filter(id__in=[1, 2, 3]),
            ordered=False,
        )

    def _lfo_with_completed_facility_report(self):
        operation = operation_baker(
            type=Operation.Types.LFO,
            operator_id=make_recipe("registration.tests.utils.operator").id,
        )
        report = make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        ).regulated_products.set([1, 2])
        facility_report = make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=report_version,
            is_completed=True,
        )
        return report_version, facility_report

    def _report_product(self, facility_report, **kwargs):
        return make_recipe(
            "reporting.tests.utils.report_product",
            report_version=facility_report.report_version,
            facility_report=facility_report,
            **kwargs,
        )

    def _allocate_emissions(
        self, report_product, allocated_quantity, emission_category=None
    ):
        report_emission_allocation, _ = ReportEmissionAllocation.objects.get_or_create(
            report_version=report_product.report_version,
            facility_report=report_product.facility_report,
        )
        return make_recipe(
            "reporting.tests.utils.report_product_emission_allocation",
            report_version=report_product.report_version,
            report_emission_allocation=report_emission_allocation,
            report_product=report_product,
            allocated_quantity=allocated_quantity,
            **({"emission_category": emission_category} if emission_category else {}),
        )

    def _save_lfo_report_operation(self, report_version, regulated_products):
        ReportService.save_report_operation(
            report_version.id,
            ReportOperationIn(
                operator_legal_name="Updated Legal Name",
                operator_trade_name="Updated Trade Name",
                operation_name="Updated Operation Name",
                operation_type="Linear Facilities Operation",
                operation_bcghgid="Updated BC GHID",
                bc_obps_regulated_operation_id="Updated Regulated Operation ID",
                activities=[1],
                regulated_products=regulated_products,
                operation_representative_name=[1, 2],
                operation_report_type="New Report Type",
                registration_purpose="OBPS Regulated Operation",
            ),
        )

    def test_lfo_removes_deselected_product_data_from_all_facility_reports(self):
        report_version, completed_facility_report = (
            self._lfo_with_completed_facility_report()
        )
        incomplete_facility_report = make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=report_version,
            is_completed=False,
        )
        allocations = []
        for facility_report in [completed_facility_report, incomplete_facility_report]:
            self._report_product(facility_report, product_id=1)
            allocations.append(
                self._allocate_emissions(
                    self._report_product(facility_report, product_id=2),
                    allocated_quantity=10,
                )
            )

        self._save_lfo_report_operation(report_version, regulated_products=[1])

        for facility_report in [completed_facility_report, incomplete_facility_report]:
            assert list(
                ReportProduct.objects.filter(
                    facility_report=facility_report
                ).values_list("product_id", flat=True)
            ) == [1]
            facility_report.refresh_from_db()
            assert not facility_report.is_completed
        assert not ReportProductEmissionAllocation.objects.filter(
            id__in=[a.id for a in allocations]
        ).exists()

    def test_lfo_only_resets_completion_of_facility_reports_with_removed_product_data(
        self,
    ):
        report_version, affected_facility_report = (
            self._lfo_with_completed_facility_report()
        )
        unaffected_facility_report = make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=report_version,
            is_completed=True,
        )
        self._report_product(affected_facility_report, product_id=2)
        self._report_product(unaffected_facility_report, product_id=1)

        self._save_lfo_report_operation(report_version, regulated_products=[1])

        affected_facility_report.refresh_from_db()
        unaffected_facility_report.refresh_from_db()
        assert not affected_facility_report.is_completed
        assert unaffected_facility_report.is_completed

    def test_lfo_keeps_completion_when_no_product_is_removed(self):
        report_version, facility_report = self._lfo_with_completed_facility_report()
        self._report_product(facility_report, product_id=1)

        self._save_lfo_report_operation(report_version, regulated_products=[1, 2])

        facility_report.refresh_from_db()
        assert facility_report.is_completed

    def test_lfo_removed_unregulated_product_resets_completion_only_with_allocated_emissions(
        self,
    ):
        unregulated_product = make_recipe(
            "registration.tests.utils.regulated_product", is_regulated=False
        )

        for allocated_quantity, expected_is_completed in [(0, True), (10, False)]:
            with self.subTest(allocated_quantity=allocated_quantity):
                report_version, facility_report = (
                    self._lfo_with_completed_facility_report()
                )
                report_product = self._report_product(
                    facility_report, product=unregulated_product
                )
                self._allocate_emissions(report_product, allocated_quantity)

                self._save_lfo_report_operation(report_version, regulated_products=[1])

                facility_report.refresh_from_db()
                assert facility_report.is_completed is expected_is_completed
                assert not ReportProduct.objects.filter(id=report_product.id).exists()

    def _report_activity_data(
        self, facility_report, activity_id, emission_category=None
    ):
        """
        Creates reported activity data (report activity and raw activity data) for a facility report,
        with an emission in the given emission category, if any.
        """
        report_activity = make_recipe(
            "reporting.tests.utils.report_activity",
            report_version=facility_report.report_version,
            facility_report=facility_report,
            activity_id=activity_id,
        )
        if emission_category:
            report_source_type = make_recipe(
                "reporting.tests.utils.report_source_type",
                report_version=facility_report.report_version,
                report_activity=report_activity,
            )
            make_recipe(
                "reporting.tests.utils.report_emission",
                report_version=facility_report.report_version,
                report_source_type=report_source_type,
                report_fuel=None,
            ).emission_categories.set([emission_category])
        raw_activity_data = make_recipe(
            "reporting.tests.utils.report_raw_activity_data",
            report_version=facility_report.report_version,
            facility_report=facility_report,
            activity_id=activity_id,
        )
        return report_activity, raw_activity_data

    def test_lfo_removes_deselected_activity_data_from_facility_reports(self):
        operation = operation_baker(
            type=Operation.Types.LFO,
            operator_id=make_recipe("registration.tests.utils.operator").id,
        )
        report = make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        ).activities.set([1, 2])

        # Has reported data for the removed activity (2) and an "Other activities" selection (5)
        affected_facility_report = make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=report_version,
            is_completed=True,
        )
        affected_facility_report.activities.set([1, 2, 5])
        kept_category, removed_category = EmissionCategory.objects.order_by("id")[:2]
        kept_report_activity, kept_raw_data = self._report_activity_data(
            affected_facility_report, activity_id=1, emission_category=kept_category
        )
        other_report_activity, other_raw_data = self._report_activity_data(
            affected_facility_report, activity_id=5
        )
        removed_report_activity, removed_raw_data = self._report_activity_data(
            affected_facility_report, activity_id=2, emission_category=removed_category
        )
        affected_report_product = self._report_product(
            affected_facility_report, product_id=1
        )
        affected_allocation = self._allocate_emissions(
            affected_report_product,
            allocated_quantity=10,
            emission_category=removed_category,
        )
        kept_allocation = self._allocate_emissions(
            affected_report_product,
            allocated_quantity=10,
            emission_category=kept_category,
        )

        # Only reported data for the kept activity (1)
        unaffected_facility_report = make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=report_version,
            is_completed=True,
        )
        unaffected_facility_report.activities.set([1])
        unaffected_report_activity, unaffected_raw_data = self._report_activity_data(
            unaffected_facility_report, activity_id=1
        )
        unaffected_allocation = self._allocate_emissions(
            self._report_product(unaffected_facility_report, product_id=1),
            allocated_quantity=10,
        )

        # Has the removed activity selected, but no reported data for it
        selected_only_facility_report = make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=report_version,
            is_completed=True,
        )
        selected_only_facility_report.activities.set([1, 2])

        self._save_lfo_report_operation(report_version, regulated_products=[1])

        # The removed activity's selection, data and the emission allocations in its emissions' categories are deleted
        self.assertQuerySetEqual(
            affected_facility_report.activities.all(),
            Activity.objects.filter(id__in=[1, 5]),
            ordered=False,
        )
        assert not ReportActivity.objects.filter(id=removed_report_activity.id).exists()
        assert not ReportRawActivityData.objects.filter(id=removed_raw_data.id).exists()
        assert not ReportProductEmissionAllocation.objects.filter(
            id=affected_allocation.id
        ).exists()
        # Emission allocations in other categories are preserved
        assert ReportProductEmissionAllocation.objects.filter(
            id=kept_allocation.id
        ).exists()
        # Data for kept and "Other activities" selections is preserved
        assert (
            ReportActivity.objects.filter(
                id__in=[kept_report_activity.id, other_report_activity.id]
            ).count()
            == 2
        )
        assert (
            ReportRawActivityData.objects.filter(
                id__in=[kept_raw_data.id, other_raw_data.id]
            ).count()
            == 2
        )

        # The unaffected facility report is unchanged
        self.assertQuerySetEqual(
            unaffected_facility_report.activities.all(),
            Activity.objects.filter(id__in=[1]),
            ordered=False,
        )
        assert ReportActivity.objects.filter(id=unaffected_report_activity.id).exists()
        assert ReportRawActivityData.objects.filter(id=unaffected_raw_data.id).exists()
        assert ReportProductEmissionAllocation.objects.filter(
            id=unaffected_allocation.id
        ).exists()

        # The removed activity is deselected even without reported data
        self.assertQuerySetEqual(
            selected_only_facility_report.activities.all(),
            Activity.objects.filter(id__in=[1]),
            ordered=False,
        )

        # Completion is reset only where reported data was lost
        for facility_report, expected_is_completed in [
            (affected_facility_report, False),
            (unaffected_facility_report, True),
            (selected_only_facility_report, True),
        ]:
            facility_report.refresh_from_db()
            assert facility_report.is_completed is expected_is_completed

    def test_sfo_removes_deselected_activity_data_and_emission_allocations(self):
        operation = operation_baker(
            type=Operation.Types.SFO,
            operator_id=make_recipe("registration.tests.utils.operator").id,
        )
        report = make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        ).activities.set([1, 2])
        facility_report = make_recipe(
            "reporting.tests.utils.facility_report", report_version=report_version
        )
        facility_report.activities.set([1, 2])
        kept_category, removed_category = EmissionCategory.objects.order_by("id")[:2]
        kept_report_activity, kept_raw_data = self._report_activity_data(
            facility_report, activity_id=1, emission_category=kept_category
        )
        removed_report_activity, removed_raw_data = self._report_activity_data(
            facility_report, activity_id=2, emission_category=removed_category
        )
        report_product = self._report_product(facility_report, product_id=1)
        allocation = self._allocate_emissions(
            report_product, allocated_quantity=10, emission_category=removed_category
        )
        kept_allocation = self._allocate_emissions(
            report_product, allocated_quantity=10, emission_category=kept_category
        )

        ReportService.save_report_operation(
            report_version.id,
            ReportOperationIn(
                operator_legal_name="Updated Legal Name",
                operator_trade_name="Updated Trade Name",
                operation_name="Updated Operation Name",
                operation_type="Single Facility Operation",
                operation_bcghgid="Updated BC GHID",
                bc_obps_regulated_operation_id="Updated Regulated Operation ID",
                activities=[1],
                regulated_products=[1],
                operation_representative_name=[1, 2],
                operation_report_type="New Report Type",
                registration_purpose="OBPS Regulated Operation",
            ),
        )

        self.assertQuerySetEqual(
            facility_report.activities.all(),
            Activity.objects.filter(id__in=[1]),
            ordered=False,
        )
        assert not ReportActivity.objects.filter(id=removed_report_activity.id).exists()
        assert not ReportRawActivityData.objects.filter(id=removed_raw_data.id).exists()
        assert not ReportProductEmissionAllocation.objects.filter(
            id=allocation.id
        ).exists()
        assert ReportProductEmissionAllocation.objects.filter(
            id=kept_allocation.id
        ).exists()
        assert ReportActivity.objects.filter(id=kept_report_activity.id).exists()
        assert ReportRawActivityData.objects.filter(id=kept_raw_data.id).exists()

    def test_sfo_removes_deselected_product_data_and_emission_allocations(self):
        operation = operation_baker(
            type=Operation.Types.SFO,
            operator_id=make_recipe("registration.tests.utils.operator").id,
        )
        report = make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        ).regulated_products.set([1, 2])
        facility_report = make_recipe(
            "reporting.tests.utils.facility_report", report_version=report_version
        )
        report_emission_allocation = make_recipe(
            "reporting.tests.utils.report_emission_allocation",
            report_version=report_version,
            facility_report=facility_report,
        )
        kept_allocation, removed_allocation = [
            make_recipe(
                "reporting.tests.utils.report_product_emission_allocation",
                report_version=report_version,
                report_emission_allocation=report_emission_allocation,
                report_product=self._report_product(
                    facility_report, product_id=product_id
                ),
                allocated_quantity=10,
            )
            for product_id in [1, 2]
        ]

        ReportService.save_report_operation(
            report_version.id,
            ReportOperationIn(
                operator_legal_name="Updated Legal Name",
                operator_trade_name="Updated Trade Name",
                operation_name="Updated Operation Name",
                operation_type="Single Facility Operation",
                operation_bcghgid="Updated BC GHID",
                bc_obps_regulated_operation_id="Updated Regulated Operation ID",
                activities=[1],
                regulated_products=[1],
                operation_representative_name=[1, 2],
                operation_report_type="New Report Type",
                registration_purpose="OBPS Regulated Operation",
            ),
        )

        assert list(
            ReportProduct.objects.filter(facility_report=facility_report).values_list(
                "product_id", flat=True
            )
        ) == [1]
        assert not ReportProductEmissionAllocation.objects.filter(
            id=removed_allocation.id
        ).exists()
        kept_allocation.refresh_from_db()
        assert kept_allocation.allocated_quantity == 10

    def test_lfo_creates_unregulated_product_entries_for_all_facilities(self):
        operator = baker.make_recipe("registration.tests.utils.operator")
        operation = operation_baker(type=Operation.Types.LFO, operator_id=operator.id)
        facilities = baker.make_recipe(
            "registration.tests.utils.facility", operation=operation, _quantity=3
        )

        unregulated_products = baker.make_recipe(
            "registration.tests.utils.regulated_product",
            is_regulated=False,
            _quantity=2,
        )

        report = baker.make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = baker.make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )

        facility_reports = [
            baker.make_recipe(
                "reporting.tests.utils.facility_report",
                report_version=report_version,
                facility=f,
            )
            for f in facilities
        ]

        for f_report in facility_reports:
            assert not ReportProduct.objects.filter(
                facility_report=f_report, product__in=unregulated_products
            ).exists()

        data = ReportOperationIn(
            operator_legal_name="Updated Legal Name",
            operator_trade_name="Updated Trade Name",
            operation_name="Updated Operation Name",
            operation_type="Linear Facilities Operation",
            operation_bcghgid="Updated BC GHID",
            bc_obps_regulated_operation_id="Updated Regulated Operation ID",
            activities=[1, 18, 14],
            regulated_products=[p.id for p in unregulated_products],
            operation_representative_name=[1, 2],
            operation_report_type="New Report Type",
            registration_purpose="OBPS Regulated Operation",
        )
        ReportService.save_report_operation(report_version.id, data)

        for f_report in facility_reports:
            for product in unregulated_products:
                assert ReportProduct.objects.filter(
                    facility_report=f_report, product=product
                ).exists()

    def test_sfo_creates_unregulated_product_entries_for_all_facilities(self):
        operator = baker.make_recipe("registration.tests.utils.operator")
        operation = operation_baker(type=Operation.Types.SFO, operator_id=operator.id)
        facility = baker.make_recipe(
            "registration.tests.utils.facility", operation=operation
        )

        unregulated_products = baker.make_recipe(
            "registration.tests.utils.regulated_product",
            is_regulated=False,
            _quantity=2,
        )

        report = baker.make_recipe("reporting.tests.utils.report", operation=operation)
        report_version = baker.make_recipe(
            "reporting.tests.utils.report_version", report=report
        )
        baker.make_recipe(
            "reporting.tests.utils.report_operation", report_version=report_version
        )

        facility_report = baker.make_recipe(
            "reporting.tests.utils.facility_report",
            report_version=report_version,
            facility=facility,
        )

        assert not ReportProduct.objects.filter(
            facility_report=facility_report, product__in=unregulated_products
        ).exists()

        data = ReportOperationIn(
            operator_legal_name="Updated Legal Name",
            operator_trade_name="Updated Trade Name",
            operation_name="Updated Operation Name",
            operation_type="Single Facility Operation",
            operation_bcghgid="Updated BC GHID",
            bc_obps_regulated_operation_id="Updated Regulated Operation ID",
            activities=[1, 18, 14],
            regulated_products=[p.id for p in unregulated_products],
            operation_representative_name=[1, 2],
            operation_report_type="New Report Type",
            registration_purpose="OBPS Regulated Operation",
        )
        ReportService.save_report_operation(report_version.id, data)

        for product in unregulated_products:
            assert ReportProduct.objects.filter(
                facility_report=facility_report, product=product
            ).exists()
