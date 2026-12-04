import unittest
from typing import ClassVar

from common.tests.squash_integrity_base import SquashIntegrityTestBase


@unittest.skip("Remove this line to run the test")
class TestReportingSquashIntegrity(SquashIntegrityTestBase):
    __test__ = True
    SNAPSHOT_APPS: ClassVar[list[str]] = ["reporting"]
    SNAPSHOT_PATH = "reporting/fixtures/snapshots/db_snapshot.json"
