from uuid import UUID

from common.lib import pgtrigger
from django.db import transaction
from registration.models import Operation
from reporting.models.report_version import ReportVersion
from reporting.service.compliance_service import ComplianceService
from reporting.service.exceptions import ReportValidationException
from reporting.service.report_sign_off_service import (
    ReportSignOffData,
    ReportSignOffService,
)
from reporting.service.report_validation.report_validation_service import (
    ReportValidationService,
)
from reporting.service.report_validation.report_validation_tags import ValidationTags
from reporting.signals.signals import report_submitted


class ReportSubmissionService:
    """
    A service to submit reports and handle the errors
    """

    @staticmethod
    @transaction.atomic()
    def submit_report(
        version_id: int, user_guid: UUID, sign_off_data: ReportSignOffData
    ) -> ReportVersion:
        report_version = ReportVersion.objects.get(id=version_id)

        validation_result = ReportValidationService.validate_report_version(
            version_id=version_id, tag=ValidationTags.ON_SUBMIT
        )

        if validation_result:
            raise ReportValidationException(validation_result)

        ReportSignOffService.save_report_sign_off(version_id, sign_off_data)
        # Mark the previous latest submitted version as not latest
        with pgtrigger.ignore("reporting.ReportVersion:set_updated_audit_columns"):
            ReportVersion.objects.filter(
                report=report_version.report,
                status=ReportVersion.ReportVersionStatus.Submitted,
                is_latest_submitted=True,
            ).update(is_latest_submitted=False)

        # Save the compliance data for regulated operations (unregulated operations do not have compliance data)
        if report_version.report_operation.registration_purpose in [
            Operation.Purposes.OBPS_REGULATED_OPERATION,
            Operation.Purposes.OPTED_IN_OPERATION,
            Operation.Purposes.NEW_ENTRANT_OPERATION,
        ]:
            ComplianceService.save_compliance_data(version_id)

        # Set the new version as lastest submitted
        report_version.is_latest_submitted = True
        report_version.status = ReportVersion.ReportVersionStatus.Submitted
        report_version.save()

        # Send a signal that the report has been submitted
        report_submitted.send(
            sender=ReportSubmissionService, version_id=version_id, user_guid=user_guid
        )

        return report_version
