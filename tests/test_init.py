"""Verify package is importable."""

import sys
import unittest
from pathlib import Path

_SRC_DIR = str(Path(__file__).resolve().parents[1] / "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)


class TestInit(unittest.TestCase):
    """Verify package is importable and exposes version metadata."""

    def test_package_import(self) -> None:
        import blender_tools

        self.assertIsNotNone(blender_tools)

    def test_version(self) -> None:
        import blender_tools

        self.assertEqual(blender_tools.__version__, "0.1.0")
