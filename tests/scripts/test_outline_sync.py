"""Tests for outline-sync.py."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPT = REPO_ROOT / "scripts" / "outline-sync.py"
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-clean"


class OutlineSyncTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.project = self.tmp / "novel"
        shutil.copytree(FIXTURE, self.project)
        (self.project / "outlines").mkdir(exist_ok=True)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_detects_missing_draft_and_pov_mismatch(self) -> None:
        ch_dir = self.project / "manuscript" / "chapters"
        ch_dir.mkdir(parents=True, exist_ok=True)
        for old in ch_dir.glob("*.md"):
            old.unlink()
        (ch_dir / "ch-01.md").write_text(
            '---\nid: "ch-01"\nsequence_index: 1\ntitle: "One"\npov_character: "char-other"\n---\n\n# One\n\nHello world.\n',
            encoding="utf-8",
        )
        (self.project / "outlines" / "chapters.json").write_text(
            json.dumps(
                {
                    "schema": 1,
                    "chapters": [
                        {"id": "ch-01", "file": "ch-01.md", "pov_character": "char-tomas-vale", "target_words": 1000},
                        {"id": "ch-02", "file": "ch-02.md", "pov_character": "char-tomas-vale", "target_words": 1000},
                    ],
                }
            ),
            encoding="utf-8",
        )
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.project), "--strict", "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 1)
        data = json.loads(proc.stdout)
        self.assertEqual(data["planned_count"], 2)
        self.assertEqual(data["drafted_count"], 1)
        self.assertEqual(data["missing_from_disk"], ["ch-02"])
        self.assertTrue(data["warnings"])


if __name__ == "__main__":
    unittest.main()
