from django.db import models
from django.db.models import BooleanField, ForeignKey
from registration.models.time_stamped_model import TimeStampedModel
from reporting.models.facility_report import FacilityReport
from reporting.models.rls_configs.comment_thread import (
    Rls as ThreadRls,
)


class CommentThread(TimeStampedModel):
    report = ForeignKey(
        "reporting.Report",
        on_delete=models.CASCADE,
        related_name="comment_threads",
        db_comment="The report this thread belongs to. Foreign key to erc.report",
    )
    report_version = ForeignKey(
        "reporting.ReportVersion",
        on_delete=models.DO_NOTHING,  # Do not delete the thread if the report version is deleted
        null=True,
        blank=True,
        related_name="comment_threads",
        db_comment="The report version this thread was started at. Foreign key to erc.report_version",
    )
    facility_report = ForeignKey(
        FacilityReport,
        on_delete=models.DO_NOTHING,  # Do not delete the thread if the facility report is deleted
        null=True,
        blank=True,
        related_name="comment_threads",
        db_comment="The facility report this thread is optionally associated with. Foreign key to reporting.facility_report",
    )
    resolved = BooleanField(
        default=False,
        db_comment="Indicates whether the comment thread has been resolved",
    )

    class Meta(TimeStampedModel.Meta):
        db_table_comment = "Table containing comment threads about a report"
        db_table = 'erc"."comment_thread'
        app_label = "reporting"

    Rls = ThreadRls
