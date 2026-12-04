import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

SPACEPY_DIR_KEY: pytest.StashKey[Path] = pytest.StashKey()


def pytest_configure(config: pytest.Config) -> None:
    spacepy_dir = Path(tempfile.mkdtemp(prefix="imap_l3_spacepy_"))
    config.stash[SPACEPY_DIR_KEY] = spacepy_dir
    if "spacepy" in sys.modules:
        raise RuntimeError(
            "spacepy was imported before tests/conftest.py could isolate its config"
        )
    os.environ["SPACEPY"] = str(spacepy_dir)


def pytest_unconfigure(config: pytest.Config) -> None:
    shutil.rmtree(config.stash[SPACEPY_DIR_KEY])
