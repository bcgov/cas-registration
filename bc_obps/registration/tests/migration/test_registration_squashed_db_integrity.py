import unittest
from typing import ClassVar

from common.tests.squash_integrity_base import SquashIntegrityTestBase


@unittest.skip("Remove this line to run the test")
class TestRegistrationSquashIntegrity(SquashIntegrityTestBase):
    __test__ = True
    SNAPSHOT_APPS: ClassVar[list[str]] = ["registration"]
    SNAPSHOT_PATH = "registration/fixtures/snapshots/db_snapshot.json"
    # User is not seeded by migrations; the test conftest creates one automatically
    KNOWN_EXCLUSION_KEYS: ClassVar[set[str]] = {"registration.User"}
