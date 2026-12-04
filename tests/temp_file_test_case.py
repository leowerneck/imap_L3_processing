import tempfile
from pathlib import Path
from unittest import TestCase


class TempFileTestCase(TestCase):
    temp_directory: Path

    def setUp(self) -> None:
        temporary_directory = tempfile.TemporaryDirectory(prefix="imap_l3_test_")
        self.addCleanup(temporary_directory.cleanup)
        self.temp_directory = Path(temporary_directory.name)
