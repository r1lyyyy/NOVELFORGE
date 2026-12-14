"""Tests for init-project: scaffolding a valid NOVELFORGE novel workspace."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
INIT_SCRIPT = REPO_ROOT / "scripts" / "init-project.py"
VALIDATE_SCRIPT = REPO_ROOT / "scripts" / "validate-project.py"


class InitProjectTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_init_project_creates_valid_workspace(self) -> None:
        target = self.tmp / "my-novel"
        proc = subprocess.run(
            [
                sys.executable,
                str(INIT_SCRIPT),
                str(target),
                "--title",
                "The Iron Harbor",
                "--genre",
                "mystery",
                "--concept",
                "A harbor archivist uncovers a forged ledger.",
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertTrue((target / "PROJECT.md").is_file())
        self.assertTrue((target / "indexes" / "characters.json").is_file())
        self.assertIn("The Iron Harbor", (target / "PROJECT.md").read_text(encoding="utf-8"))

        val = subprocess.run(
            [sys.executable, str(VALIDATE_SCRIPT), str(target)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(val.returncode, 0, val.stdout + val.stderr)

    def test_refuses_non_empty_without_force(self) -> None:
        target = self.tmp / "occupied"
        target.mkdir()
        (target / "existing.txt").write_text("hi", encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, str(INIT_SCRIPT), str(target), "--title", "Occupied"],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(proc.returncode, 0)


if __name__ == "__main__":
    unittest.main()
