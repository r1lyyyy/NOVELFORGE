"""Tests for research-audit.py."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPT = REPO_ROOT / "scripts" / "research-audit.py"
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-clean"


class ResearchAuditTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.project = self.tmp / "novel"
        shutil.copytree(FIXTURE, self.project)
        (self.project / "research").mkdir(exist_ok=True)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_clean_dossier_passes(self) -> None:
        (self.project / "research" / "res-harbor-law.md").write_text(
            '---\nid: "res-harbor-law"\ntopic: "1924 Harbor Law"\nepistemic_tier: "primary"\n---\n\n# Harbor Law\n\n'
            "Verified via https://example.org/maritime-statute-1924.\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.project), "--strict", "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["dossiers_checked"], 1)
        self.assertEqual(data["error_count"], 0)
        self.assertEqual(data["warning_count"], 0)

    def test_flags_missing_sources_and_verify_in_locked_chapter(self) -> None:
        (self.project / "research" / "res-unsourced.md").write_text(
            "# Unsourced Note\n\nSome claim with no URL or tier.\n",
            encoding="utf-8",
        )
        ch = self.project / "manuscript" / "chapters" / "ch-99.md"
        ch.parent.mkdir(parents=True, exist_ok=True)
        ch.write_text(
            '---\nid: "ch-99"\ncanon_status: "canon"\n---\n\n# Locked\n\nHe paid [VERIFY: currency].\n',
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.project), "--strict", "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 1)
        data = json.loads(proc.stdout)
        codes = {f["code"] for f in data["issues"]}
        self.assertIn("RESEARCH_MISSING_META", codes)
        self.assertIn("CHAPTER_UNRESOLVED_VERIFY", codes)


if __name__ == "__main__":
    unittest.main()
