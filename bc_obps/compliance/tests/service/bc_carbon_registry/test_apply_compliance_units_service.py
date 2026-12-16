from decimal import Decimal
from unittest.mock import Mock, patch

import pytest
from common.exceptions import UserError
from compliance.dataclass import BCCRUnit, ComplianceUnitsPageData, RefreshWrapperReturn
from compliance.models.compliance_obligation import ComplianceObligation
from compliance.models.compliance_report_version import ComplianceReportVersion
from compliance.models.elicensing_adjustment import ElicensingAdjustment
from compliance.service.bc_carbon_registry.apply_compliance_units_service import (
    ApplyComplianceUnitsService,
)
from compliance.tests.utils.compliance_test_helper import ComplianceTestHelper
from model_bakery import baker

pytestmark = pytest.mark.django_db

# Base import path for services used in apply_compliance_units_service
APPLY_UNITS_BASE_PATH = (
    "compliance.service.bc_carbon_registry.apply_compliance_units_service"
)

# Service paths
APPLY_UNITS_SERVICE_PATH = f"{APPLY_UNITS_BASE_PATH}.ApplyComplianceUnitsService"
BCCR_ACCOUNT_SERVICE_PATH = f"{APPLY_UNITS_BASE_PATH}.bccr_account_service"
COMPLIANCE_REPORT_VERSION_SERVICE_PATH = (
    f"{APPLY_UNITS_BASE_PATH}.ComplianceReportVersionService"
)
COMPLIANCE_CHARGE_RATE_SERVICE_PATH = (
    f"{APPLY_UNITS_BASE_PATH}.ComplianceChargeRateService"
)
COMPLIANCE_OBLIGATION_SERVICE_PATH = (
    f"{APPLY_UNITS_BASE_PATH}.ComplianceObligationService"
)
COMPLIANCE_ADJUSTMENT_SERVICE_PATH = (
    f"{APPLY_UNITS_BASE_PATH}.ComplianceAdjustmentService"
)
ELICENSING_DATA_REFRESH_SERVICE_PATH = (
    f"{APPLY_UNITS_BASE_PATH}.ElicensingDataRefreshService"
)

# Specific method paths
COMPUTE_COMPLIANCE_UNIT_CAPS_PATH = (
    f"{APPLY_UNITS_SERVICE_PATH}._compute_compliance_unit_caps"
)
VALIDATE_QUANTITY_LIMITS = f"{APPLY_UNITS_SERVICE_PATH}._validate_quantity_limits"
CAN_APPLY_COMPLIANCE_UNITS_PATH = (
    f"{APPLY_UNITS_SERVICE_PATH}.can_apply_compliance_units"
)
COMPLIANCE_CREATE_ADJUSTMENT_PATH = (
    f"{COMPLIANCE_ADJUSTMENT_SERVICE_PATH}.create_adjustment_for_current_version"
)
GET_OBLIGATION_FOR_REPORT_VERSION_PATH = (
    f"{COMPLIANCE_OBLIGATION_SERVICE_PATH}.get_obligation_for_report_version"
)
GET_OBLIGATION_DATA_BY_REPORT_VERSION_PATH = (
    f"{COMPLIANCE_OBLIGATION_SERVICE_PATH}.get_obligation_data_by_report_version"
)
ELICENSING_DATA_REFRESH_WRAPPER_PATH = f"{ELICENSING_DATA_REFRESH_SERVICE_PATH}.refresh_data_wrapper_by_compliance_report_version_id"

# Model path for adjustments
ELICENSING_ADJUSTMENT_MODEL_PATH = (
    "compliance.models.elicensing_adjustment.ElicensingAdjustment.objects"
)


@pytest.fixture
def mock_bccr_service():
    with patch(BCCR_ACCOUNT_SERVICE_PATH) as mock:
        yield mock


@pytest.fixture
def mock_compliance_report_version_service():
    with patch(COMPLIANCE_REPORT_VERSION_SERVICE_PATH) as mock:
        yield mock


@pytest.fixture
def mock_compliance_charge_rate_service():
    with patch(COMPLIANCE_CHARGE_RATE_SERVICE_PATH) as mock:
        yield mock


@pytest.fixture
def mock_get_obligation():
    with patch(GET_OBLIGATION_FOR_REPORT_VERSION_PATH) as mock:
        yield mock


@pytest.fixture
def mock_get_obligation_data():
    with patch(GET_OBLIGATION_DATA_BY_REPORT_VERSION_PATH) as mock:
        yield mock


@pytest.fixture
def mock_create_adjustment():
    with patch(COMPLIANCE_CREATE_ADJUSTMENT_PATH) as mock:
        yield mock


@pytest.fixture
def mock_adjustments_manager():
    with patch(ELICENSING_ADJUSTMENT_MODEL_PATH) as mock:
        yield mock


@pytest.fixture
def mock_can_apply_units():
    with patch(CAN_APPLY_COMPLIANCE_UNITS_PATH) as mock:
        mock.return_value = True
        yield mock


@pytest.fixture
def mock_validate_limits():
    with patch(VALIDATE_QUANTITY_LIMITS) as mock:
        yield mock


@pytest.fixture
def mock_compute_compliance_unit_caps():
    with patch(COMPUTE_COMPLIANCE_UNIT_CAPS_PATH) as mock:
        mock.return_value = (Decimal("500.00"), Decimal("400.00"))
        yield mock


@pytest.fixture
def mock_refresh_data():
    with patch(ELICENSING_DATA_REFRESH_WRAPPER_PATH) as mock:
        yield mock


class TestApplyComplianceUnitsService:
    def test_format_bccr_units_display(self):
        # Arrange
        bccr_units = [
            {
                "id": "1",
                "unitType": "BCE",
                "serialNo": "BCE-2023-0001",
                "vintage": "2023",
                "holdingQuantity": 100,
            },
            {
                "id": "2",
                "unitType": "BCO",
                "serialNo": "BCO-2023-0001",
                "vintage": "2022 - 2023",
                "holdingQuantity": 50,
            },
            None,  # Test handling of None values
        ]

        # Act
        result = ApplyComplianceUnitsService._format_bccr_units_for_grid_display(
            bccr_units
        )

        # Assert
        assert len(result) == 2
        assert isinstance(result[0], BCCRUnit)
        assert result[0].id == "1"
        assert result[0].type == "Earned Credits"
        assert result[0].serial_number == "BCE-2023-0001"
        assert result[0].vintage_year == "2023"
        assert result[0].quantity_available == 100

        assert isinstance(result[1], BCCRUnit)
        assert result[1].id == "2"
        assert result[1].type == "Offset Units"
        assert result[1].serial_number == "BCO-2023-0001"
        assert result[1].vintage_year == "2022 - 2023"
        assert result[1].quantity_available == 50

    def test_get_apply_compliance_units_page_data_success(
        self,
        mock_compute_compliance_unit_caps,
        mock_bccr_service,
        mock_compliance_report_version_service,
        mock_compliance_charge_rate_service,
        mock_get_obligation_data,
    ):
        # Arrange
        mock_bccr_service.get_account_details.return_value = Mock(
            entity_id="123",
            organization_classification_id="456",
            type_of_account_holder="Corporation",
            trading_name="Test Corp",
        )

        mock_bccr_service.validate_holding_account_ownership.return_value = True

        mock_bccr_service.get_or_create_compliance_account.return_value = Mock(
            entity_id="789",
            master_account_name="Test Corp Compliance",
        )

        mock_bccr_service.client.list_all_units.return_value = {
            "entities": [
                {
                    "id": "1",
                    "unitType": "BCE",
                    "serialNo": "BCE-2023-0001",
                    "vintage": 2023,
                    "holdingQuantity": 100,
                }
            ]
        }

        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET
        )
        mock_compliance_report_version_service.get_compliance_report_version.return_value = test_data.compliance_report_version
        mock_compliance_charge_rate_service.get_rate_for_year.return_value = Decimal(
            "75.00"
        )
        test_data.compliance_obligation.reporting_year = 2023
        test_data.compliance_obligation.outstanding_balance = Decimal("400.00")
        test_data.compliance_obligation.equivalent_value = Decimal("30000.00")
        test_data.compliance_obligation.fee_amount_dollars = Decimal("3000.00")
        test_data.compliance_obligation.obligation_id = "23-0001-1-1"
        test_data.compliance_obligation.penalty_status = "NONE"
        test_data.compliance_obligation.save()

        mock_get_obligation_data.return_value = test_data.compliance_obligation

        # Stub compute caps: limit 500, remaining 400
        mock_compute_compliance_unit_caps.return_value = (
            Decimal("500.00"),
            Decimal("400.00"),
        )

        # Act
        result = ApplyComplianceUnitsService.get_apply_compliance_units_page_data(
            account_id="123",
            compliance_report_version_id=1,
        )

        # Assert
        assert isinstance(result, ComplianceUnitsPageData)
        assert result.bccr_trading_name == "Test Corp Compliance"
        assert result.bccr_compliance_account_id == "789"
        assert result.charge_rate == Decimal("75.00")
        assert result.outstanding_balance == Decimal("30000.00")
        assert len(result.bccr_units) == 1
        assert result.bccr_units[0].serial_number == "BCE-2023-0001"

        assert result.compliance_unit_cap_limit == Decimal("500.00")
        assert result.compliance_unit_cap_remaining == Decimal("400.00")
        assert result.max_credit_usage_percentage == Decimal("0.40")

        mock_get_obligation_data.assert_called_once_with(1)
        mock_bccr_service.validate_holding_account_ownership.assert_called_once_with(
            holding_account_id="123",
            compliance_report_version_id=1,
        )
        mock_bccr_service.client.list_all_units.assert_called_once_with(
            account_id="123",
            vintage_year=test_data.compliance_report_version.compliance_report.compliance_period.start_date.year,
            limit=100,
            fetch_all_pages=True,
        )

    def test_get_apply_compliance_units_page_data_no_holding_account(
        self,
        mock_bccr_service,
        mock_compliance_report_version_service,
        mock_compliance_charge_rate_service,
    ):
        # Arrange
        mock_bccr_service.get_account_details.return_value = None

        # Act & Assert
        with pytest.raises(UserError, match="Account not found in BCCR"):
            ApplyComplianceUnitsService.get_apply_compliance_units_page_data(
                account_id="123",
                compliance_report_version_id=1,
            )

        # Verify that subsequent service calls were not made
        mock_compliance_report_version_service.get_compliance_report_version.assert_not_called()
        mock_bccr_service.get_or_create_compliance_account.assert_not_called()
        mock_bccr_service.client.list_all_units.assert_not_called()
        mock_compliance_charge_rate_service.get_rate_for_year.assert_not_called()

    @patch(
        "compliance.service.elicensing.elicensing_data_refresh_service.ElicensingDataRefreshService.refresh_data_wrapper_by_compliance_report_version_id"
    )
    def test_calculate_apply_units_cap_success(self, mock_refresh):
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        test_data.compliance_obligation.fee_amount_dollars = Decimal("1000.00")
        test_data.compliance_obligation.save()

        mock_refresh.return_value = RefreshWrapperReturn(
            data_is_fresh=True, invoice=test_data.invoice
        )

        result = ApplyComplianceUnitsService._calculate_apply_units_cap(
            compliance_report_version_id=test_data.compliance_report_version.id
        )
        assert result == Decimal("400.00")

    def test_calculate_apply_units_cap_missing_obligation(self, mock_get_obligation):
        mock_obligation = None
        mock_get_obligation.return_value = mock_obligation

        with pytest.raises(
            UserError,
            match="Unable to calculate unit cap: missing obligation or fee amount.",
        ):
            ApplyComplianceUnitsService._calculate_apply_units_cap(1)

    def test_calculate_apply_units_cap_missing_fee(self, mock_get_obligation):
        mock_obligation = Mock(fee_amount_dollars=None)
        mock_get_obligation.return_value = mock_obligation

        with pytest.raises(
            UserError,
            match="Unable to calculate unit cap: missing obligation or fee amount.",
        ):
            ApplyComplianceUnitsService._calculate_apply_units_cap(1)

    def test_can_apply_compliance_units_success(
        self,
        mock_compute_compliance_unit_caps,
        mock_get_obligation_data,
    ):
        # Arrange: simulate cap limit >0 and remaining >0
        mock_compute_compliance_unit_caps.return_value = (
            Decimal("1000.00"),
            Decimal("500.00"),
        )

        mock_obligation = Mock()
        mock_obligation.equivalent_value = Decimal("200.00")
        mock_obligation.fee_amount_dollars = Decimal("2000.00")
        mock_obligation.elicensing_invoice = Mock(outstanding_balance=Decimal("600.00"))
        mock_get_obligation_data.return_value = mock_obligation

        assert ApplyComplianceUnitsService.can_apply_compliance_units(1) is True

    def test_can_apply_compliance_units_cap_exhausted(
        self,
        mock_compute_compliance_unit_caps,
        mock_get_obligation_data,
    ):
        # Simulate remaining cap zero
        mock_compute_compliance_unit_caps.return_value = (
            Decimal("1000.00"),
            Decimal("0.00"),
        )

        mock_obligation = Mock()
        mock_obligation.equivalent_value = Decimal("200.00")
        mock_obligation.fee_amount_dollars = Decimal("2000.00")
        mock_obligation.elicensing_invoice = Mock(outstanding_balance=Decimal("600.00"))
        mock_get_obligation_data.return_value = mock_obligation

        assert ApplyComplianceUnitsService.can_apply_compliance_units(1) is False

    def test_can_apply_compliance_units_missing_obligation(
        self, mock_compute_compliance_unit_caps, mock_get_obligation_data
    ):
        # Arrange: no obligation data
        mock_compute_compliance_unit_caps.return_value = (
            Decimal("0.00"),
            Decimal("0.00"),
        )
        mock_get_obligation_data.return_value = None

        assert ApplyComplianceUnitsService.can_apply_compliance_units(1) is False

    def test_can_apply_compliance_units_zero_outstanding(
        self,
        mock_compute_compliance_unit_caps,
        mock_get_obligation_data,
    ):
        # Simulate cap available but outstanding/equivalent value zero
        mock_compute_compliance_unit_caps.return_value = (
            Decimal("1000.00"),
            Decimal("500.00"),
        )

        mock_obligation = Mock()
        mock_obligation.equivalent_value = Decimal("0.00")
        mock_obligation.fee_amount_dollars = Decimal("2000.00")
        mock_obligation.elicensing_invoice = Mock(outstanding_balance=Decimal("0.00"))
        mock_get_obligation_data.return_value = mock_obligation

        assert ApplyComplianceUnitsService.can_apply_compliance_units(1) is False

    def test_validate_quantity_limits_success(
        self, mock_compute_compliance_unit_caps, mock_get_obligation_data
    ):
        # Arrange
        mock_compute_compliance_unit_caps.return_value = (
            Decimal("1000.00"),
            Decimal("500.00"),
        )
        mock_obligation = Mock()
        mock_obligation.fee_amount_dollars = Decimal("2000.00")
        mock_get_obligation_data.return_value = mock_obligation

        payload = {
            "total_equivalent_value": "400.00",  # Below remaining cap
            "bccr_units": [
                {
                    "serial_number": "BCE-2023-0001",
                    "quantity_available": 100,
                    "quantity_to_be_applied": 50,
                },
                {
                    "serial_number": "BCO-2023-0001",
                    "quantity_available": 200,
                    "quantity_to_be_applied": 200,
                },
                {
                    "serial_number": "BCE-2023-0002",
                    "quantity_available": 75,
                    "quantity_to_be_applied": 0,
                },
            ],
        }

        # Act & Assert — should not raise
        ApplyComplianceUnitsService._validate_quantity_limits(
            payload, compliance_report_version_id=1
        )

    def test_validate_quantity_limits_exceeds_available(
        self, mock_compute_compliance_unit_caps, mock_get_obligation_data
    ):
        # Arrange
        mock_compute_compliance_unit_caps.return_value = (
            Decimal("1000.00"),
            Decimal("500.00"),
        )
        mock_obligation = Mock()
        mock_obligation.fee_amount_dollars = Decimal("2000.00")
        mock_get_obligation_data.return_value = mock_obligation

        payload = {
            "total_equivalent_value": "100.00",  # below remaining cap
            "bccr_units": [
                {
                    "serial_number": "BCE-2023-0001",
                    "quantity_available": 100,
                    "quantity_to_be_applied": 150,  # Exceeds available
                }
            ],
        }

        with pytest.raises(
            UserError,
            match=r"Quantity to be applied .* exceeds available quantity .* for unit BCE-2023-0001",
        ):
            ApplyComplianceUnitsService._validate_quantity_limits(
                payload, compliance_report_version_id=1
            )

    def test_validate_quantity_limits_exceeds_remaining_cap(
        self, mock_compute_compliance_unit_caps, mock_get_obligation_data
    ):
        # Arrange: remaining cap is 500, payload asks for 600
        mock_compute_compliance_unit_caps.return_value = (
            Decimal("1000.00"),
            Decimal("500.00"),
        )
        mock_obligation = Mock()
        mock_obligation.fee_amount_dollars = Decimal("2000.00")
        mock_get_obligation_data.return_value = mock_obligation

        payload = {
            "total_equivalent_value": "600.00",  # exceeds remaining cap
            "bccr_units": [
                {
                    "serial_number": "BCE-2023-0001",
                    "quantity_available": 100,
                    "quantity_to_be_applied": 50,
                }
            ],
        }

        with pytest.raises(UserError, match="exceeds remaining cap"):
            ApplyComplianceUnitsService._validate_quantity_limits(
                payload, compliance_report_version_id=1
            )

    def test_get_total_adjustments_no_invoice(self):
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
        )

        result = (
            ApplyComplianceUnitsService._get_total_adjustments_for_report_by_reason(
                test_data.compliance_report_version.id, "Compliance Units Applied"
            )
        )

        # Assert
        assert result == Decimal(0)

    @patch(
        "compliance.service.elicensing.elicensing_data_refresh_service.ElicensingDataRefreshService.refresh_data_wrapper_by_compliance_report_version_id"
    )
    def test_get_total_adjustments_no_line_items_or_aggregate_none(self, mock_refresh):
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        test_data.invoice.elicensing_line_items.all().delete()
        mock_refresh.return_value = RefreshWrapperReturn(
            data_is_fresh=True, invoice=test_data.invoice
        )

        result = (
            ApplyComplianceUnitsService._get_total_adjustments_for_report_by_reason(
                test_data.compliance_report_version.id, "Compliance Units Applied"
            )
        )

        # Assert: fallback to zero when no line items or aggregate is None
        assert result == Decimal(0)

    def test_apply_compliance_units_success(
        self,
        mock_can_apply_units,
        mock_validate_limits,
        mock_create_adjustment,
        mock_bccr_service,
        mock_get_obligation_data,
        mock_refresh_data,
    ):
        # Arrange
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        test_data.compliance_obligation.fee_amount_dollars = Decimal("1000.00")
        test_data.compliance_obligation.equivalent_value = Decimal("100.00")
        test_data.compliance_obligation.save()

        mock_get_obligation_data.return_value = test_data.compliance_obligation

        test_data.invoice.outstanding_balance = Decimal("500.00")
        test_data.invoice.elicensing_line_items.set([])
        test_data.invoice.save()
        mock_refresh_data.return_value.invoice = test_data.invoice

        mock_bccr_service.validate_holding_account_ownership.return_value = True

        account_id = "123"
        payload = {
            "bccr_compliance_account_id": "456",
            "bccr_units": [
                {
                    "id": "unit-1",
                    "serial_number": "BCE-2023-0001",
                    "quantity_available": 100,
                    "quantity_to_be_applied": 50,
                },
                {
                    "id": "unit-2",
                    "serial_number": "BCO-2023-0001",
                    "quantity_available": 200,
                    "quantity_to_be_applied": 75,
                },
            ],
            "total_equivalent_value": "80.00",
        }

        # Act
        ApplyComplianceUnitsService.apply_compliance_units(
            account_id, test_data.compliance_report_version.id, payload
        )

        # Assert
        mock_bccr_service.client.transfer_compliance_units.assert_called_once()
        transfer_payload = mock_bccr_service.client.transfer_compliance_units.call_args[
            0
        ][0]
        assert transfer_payload["destination_account_id"] == "456"
        assert len(transfer_payload["mixedUnitList"]) == 2

        assert {
            "account_id": "123",
            "serial_no": "BCE-2023-0001",
            "new_quantity": 50,
            "id": "unit-1",
        } in transfer_payload["mixedUnitList"]
        assert {
            "account_id": "123",
            "serial_no": "BCO-2023-0001",
            "new_quantity": 75,
            "id": "unit-2",
        } in transfer_payload["mixedUnitList"]

        mock_can_apply_units.assert_called_once_with(
            test_data.compliance_report_version.id
        )
        mock_create_adjustment.assert_called_once()
        assert mock_create_adjustment.call_args.kwargs["adjustment_total"] == -Decimal(
            "80.00"
        )
        mock_bccr_service.validate_holding_account_ownership.assert_called_once_with(
            holding_account_id=account_id,
            compliance_report_version_id=test_data.compliance_report_version.id,
        )

    def test_apply_compliance_units_filters_zero_quantities(
        self,
        mock_can_apply_units,
        mock_validate_limits,
        mock_create_adjustment,
        mock_bccr_service,
        mock_get_obligation_data,
        mock_refresh_data,
    ):
        # Arrange
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        test_data.compliance_obligation.fee_amount_dollars = Decimal("1000.00")
        test_data.compliance_obligation.equivalent_value = Decimal("100.00")
        test_data.compliance_obligation.save()
        mock_get_obligation_data.return_value = test_data.compliance_obligation

        test_data.invoice.outstanding_balance = Decimal("500.00")
        test_data.invoice.elicensing_line_items.set([])
        test_data.invoice.save()
        mock_refresh_data.return_value.invoice = test_data.invoice

        mock_bccr_service.client.transfer_compliance_units.return_value = {
            "success": True
        }

        mock_bccr_service.validate_holding_account_ownership.return_value = True

        account_id = "123"
        payload = {
            "bccr_compliance_account_id": "456",
            "bccr_units": [
                {
                    "id": "unit-1",
                    "serial_number": "BCE-2023-0001",
                    "quantity_available": 100,
                    "quantity_to_be_applied": 50,
                },
                {
                    "id": "unit-2",
                    "serial_number": "BCO-2023-0001",
                    "quantity_available": 200,
                    "quantity_to_be_applied": 0,
                },
                {
                    "id": "unit-3",
                    "serial_number": "BCE-2023-0002",
                    "quantity_available": 150,
                    "quantity_to_be_applied": -10,
                },
                {
                    "id": "unit-4",
                    "serial_number": "BCO-2023-0002",
                    "quantity_available": 300,
                    "quantity_to_be_applied": 25,
                },
            ],
            "total_equivalent_value": "80.00",
        }

        # Act
        ApplyComplianceUnitsService.apply_compliance_units(
            account_id, test_data.compliance_report_version.id, payload
        )

        # Assert
        transfer_payload = mock_bccr_service.client.transfer_compliance_units.call_args[
            0
        ][0]
        serials = [u["serial_no"] for u in transfer_payload["mixedUnitList"]]
        assert "BCE-2023-0001" in serials
        assert "BCO-2023-0002" in serials
        assert "BCO-2023-0001" not in serials
        assert "BCE-2023-0002" not in serials
        assert mock_create_adjustment.call_args.kwargs["adjustment_total"] == -Decimal(
            "80.00"
        )
        mock_bccr_service.validate_holding_account_ownership.assert_called_once_with(
            holding_account_id=account_id,
            compliance_report_version_id=test_data.compliance_report_version.id,
        )

    def test_apply_compliance_units_all_zero_quantities(
        self,
        mock_can_apply_units,
        mock_validate_limits,
        mock_create_adjustment,
        mock_bccr_service,
        mock_get_obligation_data,
        mock_refresh_data,
    ):
        # Arrange
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )

        mock_get_obligation_data.return_value = test_data.compliance_obligation

        test_data.invoice.elicensing_line_items.set([])
        mock_refresh_data.return_value.invoice = test_data.invoice

        mock_bccr_service.client.transfer_compliance_units.return_value = {
            "success": True
        }

        mock_bccr_service.validate_holding_account_ownership.return_value = True

        account_id = "123"
        payload = {
            "bccr_compliance_account_id": "456",
            "bccr_units": [
                {
                    "id": "unit-1",
                    "serial_number": "BCE-2023-0001",
                    "quantity_available": 100,
                    "quantity_to_be_applied": 0,
                },
                {
                    "id": "unit-2",
                    "serial_number": "BCO-2023-0001",
                    "quantity_available": 200,
                    "quantity_to_be_applied": 0,
                },
            ],
            "total_equivalent_value": "0.00",
        }

        # Act
        ApplyComplianceUnitsService.apply_compliance_units(
            account_id, test_data.compliance_report_version.id, payload
        )

        # Assert
        call_args = mock_bccr_service.client.transfer_compliance_units.call_args[0][0]
        assert call_args["mixedUnitList"] == []
        assert mock_create_adjustment.call_args.kwargs["adjustment_total"] == -Decimal(
            "0.00"
        )
        mock_bccr_service.validate_holding_account_ownership.assert_called_once_with(
            holding_account_id=account_id,
            compliance_report_version_id=test_data.compliance_report_version.id,
        )

    @patch(
        "compliance.service.elicensing.elicensing_data_refresh_service.ElicensingDataRefreshService.refresh_data_wrapper_by_compliance_report_version_id"
    )
    @patch(
        "compliance.service.compliance_charge_rate_service.ComplianceChargeRateService.get_rate_for_year"
    )
    def test_compute_units_cap_uses_report_total_and_current_outstanding_balance(
        self, mock_get_charge_rate, mock_refresh
    ):
        mock_get_charge_rate.return_value = Decimal("1.00")
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        test_data.compliance_obligation.fee_amount_dollars = Decimal("54000.00")
        test_data.invoice.save()
        test_data.compliance_obligation.save()

        test_supplementary_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
            previous_data=test_data,
        )
        test_supplementary_data.compliance_obligation.fee_amount_dollars = Decimal(
            "6000.00"
        )
        test_supplementary_data.compliance_obligation.save()
        test_supplementary_data.invoice.invoice_fee_balance = Decimal("6000.00")
        test_supplementary_data.invoice.save()
        applied_units = baker.make_recipe(
            "compliance.tests.utils.elicensing_adjustment",
            reason=ElicensingAdjustment.Reason.COMPLIANCE_UNITS_APPLIED,
            elicensing_line_item=test_data.invoice.elicensing_line_items.first(),
            amount=Decimal("-22000.00"),
        )

        invoices_by_version = {
            test_data.compliance_report_version.id: test_data.invoice,
            test_supplementary_data.compliance_report_version.id: test_supplementary_data.invoice,
        }
        mock_refresh.side_effect = lambda compliance_report_version_id, **kwargs: (
            RefreshWrapperReturn(
                data_is_fresh=True,
                invoice=invoices_by_version[compliance_report_version_id],
            )
        )

        result = ApplyComplianceUnitsService._compute_compliance_unit_caps(
            compliance_report_version_id=test_supplementary_data.compliance_report_version.id
        )
        assert result == (Decimal("24000.0000"), Decimal("2000.0000"))

        applied_units.amount = Decimal("-10000.00")
        applied_units.save()
        result = ApplyComplianceUnitsService._compute_compliance_unit_caps(
            compliance_report_version_id=test_supplementary_data.compliance_report_version.id
        )
        assert result == (Decimal("24000.0000"), Decimal("6000.0000"))

    @patch(
        "compliance.service.elicensing.elicensing_data_refresh_service.ElicensingDataRefreshService.refresh_data_wrapper_by_compliance_report_version_id"
    )
    @patch(
        "compliance.service.compliance_charge_rate_service.ComplianceChargeRateService.get_rate_for_year"
    )
    def test_is_credit_usage_over_cap(self, mock_get_charge_rate, mock_refresh):
        mock_get_charge_rate.return_value = Decimal("80.00")
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        test_data.compliance_obligation.fee_amount_dollars = Decimal(1000)
        test_data.compliance_obligation.save()

        test_supplementary_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
            previous_data=test_data,
        )
        baker.make_recipe(
            "compliance.tests.utils.elicensing_adjustment",
            reason=ElicensingAdjustment.Reason.SUPPLEMENTARY_REPORT_ADJUSTMENT,
            supplementary_compliance_report_version=test_supplementary_data.compliance_report_version,
            elicensing_line_item=test_data.invoice.elicensing_line_items.first(),
            amount=Decimal(500),
        )
        mock_refresh.return_value = RefreshWrapperReturn(
            data_is_fresh=True, invoice=test_data.invoice
        )

        # The report-wide obligation is $1,500 after the $500 supplementary increase.
        # $700 applied -> over the $600 cap.
        over = baker.make_recipe(
            "compliance.tests.utils.elicensing_adjustment",
            reason="Compliance Units Applied",
            elicensing_line_item=test_data.invoice.elicensing_line_items.first(),
            amount=Decimal(-700),
        )
        assert (
            ApplyComplianceUnitsService.is_credit_usage_over_cap(
                test_data.compliance_report_version.id
            )
            is True
        )

        # Reduce applied units to $600 total -> exactly at the report-wide cap.
        over.amount = Decimal(-600)
        over.save()
        assert (
            ApplyComplianceUnitsService.is_credit_usage_over_cap(
                test_data.compliance_report_version.id
            )
            is False
        )

    @patch(
        "compliance.service.elicensing.elicensing_data_refresh_service.ElicensingDataRefreshService.refresh_data_wrapper_by_compliance_report_version_id"
    )
    @patch(
        "compliance.service.compliance_charge_rate_service.ComplianceChargeRateService.get_rate_for_year"
    )
    def test_is_credit_usage_over_cap_with_supplementary_report(
        self, mock_get_charge_rate, mock_refresh
    ):
        # The original $50,000 obligation is fully paid in cash.
        mock_get_charge_rate.return_value = Decimal("80.00")
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        compliance_period = (
            test_data.compliance_report_version.compliance_report.compliance_period
        )
        compliance_period.max_credit_usage_percentage = Decimal("0.40")
        compliance_period.save(update_fields=["max_credit_usage_percentage"])
        test_data.compliance_obligation.fee_amount_dollars = Decimal("50000.00")
        test_data.compliance_obligation.save()
        test_data.fee.base_amount = Decimal("50000.00")
        test_data.fee.save()
        test_data.invoice.outstanding_balance = Decimal("0.00")
        test_data.invoice.invoice_fee_balance = Decimal("0.00")
        test_data.invoice.save()

        # The supplementary report adds a $10,000 obligation, then the operator
        # applies units for its full amount. The units are over 40% of this new
        # obligation alone, but remain under 40% of the combined $60,000 obligation.
        supplementary_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
            previous_data=test_data,
        )
        supplementary_data.compliance_obligation.fee_amount_dollars = Decimal(
            "10000.00"
        )
        supplementary_data.compliance_obligation.save()
        supplementary_data.fee.base_amount = Decimal("10000.00")
        supplementary_data.fee.save()

        baker.make_recipe(
            "compliance.tests.utils.elicensing_adjustment",
            reason=ElicensingAdjustment.Reason.COMPLIANCE_UNITS_APPLIED,
            elicensing_line_item=supplementary_data.fee,
            amount=Decimal("-10000.00"),
        )

        invoices_by_version = {
            test_data.compliance_report_version.id: test_data.invoice,
            supplementary_data.compliance_report_version.id: supplementary_data.invoice,
        }
        mock_refresh.side_effect = lambda compliance_report_version_id, **kwargs: (
            RefreshWrapperReturn(
                data_is_fresh=True,
                invoice=invoices_by_version[compliance_report_version_id],
            )
        )

        assert (
            ApplyComplianceUnitsService.is_credit_usage_over_cap(
                supplementary_data.compliance_report_version.id
            )
            is False
        )

    def test_is_credit_usage_over_cap_no_obligation_raises(self):
        crv = baker.make_recipe("compliance.tests.utils.compliance_report_version")
        with pytest.raises(ComplianceObligation.DoesNotExist):
            ApplyComplianceUnitsService.is_credit_usage_over_cap(crv.id)

    def test_is_credit_usage_over_cap_no_fee_amount_raises(self):
        obligation = baker.make_recipe("compliance.tests.utils.compliance_obligation")
        obligation.fee_amount_dollars = None
        obligation.save()
        with pytest.raises(
            UserError, match="Unable to calculate unit cap: missing fee amount"
        ):
            ApplyComplianceUnitsService.is_credit_usage_over_cap(
                obligation.compliance_report_version_id
            )

    @patch(
        "compliance.service.elicensing.elicensing_data_refresh_service.ElicensingDataRefreshService.refresh_data_wrapper_by_compliance_report_version_id"
    )
    @patch(
        "compliance.service.compliance_charge_rate_service.ComplianceChargeRateService.get_rate_for_year"
    )
    def test_is_credit_usage_over_cap_with_pending_adjustment(
        self, mock_get_charge_rate, mock_refresh
    ):
        mock_get_charge_rate.return_value = Decimal("80.00")
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        test_data.compliance_obligation.fee_amount_dollars = Decimal(1000)
        test_data.compliance_obligation.save()
        baker.make_recipe(
            "compliance.tests.utils.elicensing_adjustment",
            reason="Compliance Units Applied",
            elicensing_line_item=test_data.invoice.elicensing_line_items.first(),
            amount=Decimal(-300),
        )
        mock_refresh.return_value = RefreshWrapperReturn(
            data_is_fresh=True, invoice=test_data.invoice
        )

        crv_id = test_data.compliance_report_version.id
        # No decrease yet -> within cap.
        assert ApplyComplianceUnitsService.is_credit_usage_over_cap(crv_id) is False
        # Fold in the pending decrease -> over cap, without any posted supplementary adjustment row.
        assert (
            ApplyComplianceUnitsService.is_credit_usage_over_cap(
                crv_id, pending_supplementary_adjustment=Decimal(-500)
            )
            is True
        )

    def test_get_apply_compliance_units_page_data_invalid_ownership(
        self,
        mock_compute_compliance_unit_caps,
        mock_bccr_service,
        mock_compliance_report_version_service,
        mock_compliance_charge_rate_service,
        mock_get_obligation_data,
    ):
        """Test that invalid holding account ownership raises an error."""
        # Arrange
        mock_bccr_service.get_account_details.return_value = Mock(
            entity_id="123",
            organization_classification_id="456",
            type_of_account_holder="Corporation",
            trading_name="Test Corp",
        )

        # Mock ownership validation to raise error (invalid ownership)
        mock_bccr_service.validate_holding_account_ownership.side_effect = UserError(
            "The provided holding account does not own the compliance sub-account for this operation."
        )

        # Test data
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )
        mock_compliance_report_version_service.get_compliance_report_version.return_value = test_data.compliance_report_version

        # Act & Assert
        with pytest.raises(
            UserError,
            match="The provided holding account does not own the compliance sub-account for this operation.",
        ):
            ApplyComplianceUnitsService.get_apply_compliance_units_page_data(
                account_id="123",
                compliance_report_version_id=1,
            )

        # Verify that ownership validation was called
        mock_bccr_service.validate_holding_account_ownership.assert_called_once()

        # Verify that subsequent service calls were not made since ownership failed
        mock_bccr_service.get_or_create_compliance_account.assert_not_called()
        mock_bccr_service.client.list_all_units.assert_not_called()
        mock_compliance_charge_rate_service.get_rate_for_year.assert_not_called()

    def test_apply_compliance_units_invalid_ownership(
        self,
        mock_bccr_service,
        mock_compliance_report_version_service,
        mock_refresh_data,
    ):
        """Test that applying units with invalid ownership raises an error."""
        # Arrange
        test_data = ComplianceTestHelper.build_test_data(
            crv_status=ComplianceReportVersion.ComplianceStatus.OBLIGATION_NOT_MET,
            create_invoice_data=True,
        )

        mock_compliance_report_version_service.get_compliance_report_version.return_value = test_data.compliance_report_version

        # Mock ownership validation to return False (invalid ownership)
        mock_bccr_service.validate_holding_account_ownership.return_value = False

        account_id = "123"
        payload = {
            "bccr_compliance_account_id": "456",
            "bccr_units": [],
            "total_equivalent_value": "0.00",
        }

        # Act & Assert
        with pytest.raises(
            UserError,
            match="The provided holding account does not own the compliance sub-account for this operation.",
        ):
            ApplyComplianceUnitsService.apply_compliance_units(
                account_id, test_data.compliance_report_version.id, payload
            )

        # Verify that ownership validation was called
        mock_bccr_service.validate_holding_account_ownership.assert_called_once_with(
            holding_account_id=account_id,
            compliance_report_version_id=test_data.compliance_report_version.id,
        )

        # Verify that no further processing occurred
        mock_refresh_data.assert_not_called()

    def test_apply_compliance_units_exceeds_max_credit_usage_percentage(
        self,
        mock_can_apply_units,
        mock_validate_limits,
        mock_create_adjustment,
        mock_bccr_service,
        mock_get_obligation_data,
        mock_refresh_data,
    ):
        """Test that applying units when can_apply_compliance_units returns False raises the correct error."""
        # Arrange
        mock_bccr_service.validate_holding_account_ownership.return_value = True
        mock_refresh_data.return_value.data_is_fresh = True
        mock_can_apply_units.return_value = False

        compliance_report_version = baker.make_recipe(
            "compliance.tests.utils.compliance_report_version"
        )
        account_id = "123"
        payload = {
            "bccr_compliance_account_id": "456",
            "bccr_units": [],
            "total_equivalent_value": "0.00",
        }

        # Act & Assert
        with pytest.raises(
            UserError,
            match="Quantity to be applied exceeds the maximum credit usage percentage for the total obligation.",
        ):
            ApplyComplianceUnitsService.apply_compliance_units(
                account_id, compliance_report_version.id, payload
            )

        mock_can_apply_units.assert_called_once_with(compliance_report_version.id)
        mock_validate_limits.assert_not_called()
