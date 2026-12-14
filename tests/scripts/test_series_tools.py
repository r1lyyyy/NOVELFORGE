"""Tests for init-series.py and series-audit.py."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
INIT_SERIES = REPO_ROOT / "scripts" / "init-series.py"
SERIES_AUDIT = REPO_ROOT / "scripts" / "series-audit.py"


class SeriesToolsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _scaffold(self) -> Path:
        root = self.tmp / "salt-trilogy"
        proc = subprocess.run(
            [
                sys.executable,
                str(INIT_SERIES),
                str(root),
                "--title",
                "The Salt Trilogy",
                "--genre",
                "mystery",
                "--planned-books",
                "3",
                "--scaffold-books",
                "2",
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        return root

    def test_init_and_clean_series_audit(self) -> None:
        root = self._scaffold()
        self.assertTrue((root / "SERIES.md").is_file())
        self.assertTrue((root / "books" / "book-01" / "PROJECT.md").is_file())
        self.assertTrue((root / "books" / "book-02" / "PROJECT.md").is_file())

        proc = subprocess.run(
            [sys.executable, str(SERIES_AUDIT), str(root), "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["tool"], "series-audit")
        self.assertEqual(data["volumes_registered"], 2)
        self.assertEqual(data["error_count"], 0)

    def test_series_audit_catches_dead_character_reappearing_and_rule_drift(self) -> None:
        root = self._scaffold()
        b1_chars = root / "books" / "book-01" / "indexes" / "characters.json"
        b2_chars = root / "books" / "book-02" / "indexes" / "characters.json"
        b1_chars.write_text(
            json.dumps(
                {
                    "characters": [
                        {
                            "id": "char-mira",
                            "name": "Mira",
                            "status": "confirmed_dead",
                            "birth_year": 1990,
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        b2_chars.write_text(
            json.dumps(
                {
                    "characters": [
                        {
                            "id": "char-mira",
                            "name": "Mira",
                            "status": "active",
                            "birth_year": 1985,
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        b1_rules = root / "books" / "book-01" / "indexes" / "world-rules.json"
        b2_rules = root / "books" / "book-02" / "indexes" / "world-rules.json"
        b1_rules.write_text(
            json.dumps({"rules": [{"id": "rule-salt", "forbidden_actions": ["fly"]}]}),
            encoding="utf-8",
        )
        b2_rules.write_text(
            json.dumps({"rules": [{"id": "rule-salt", "forbidden_actions": ["teleport"]}]}),
            encoding="utf-8",
        )

        proc = subprocess.run(
            [sys.executable, str(SERIES_AUDIT), str(root), "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 1)
        data = json.loads(proc.stdout)
        codes = {f["code"] for f in data["issues"]}
        self.assertIn("SERIES_DEAD_CHARACTER_RESURRECTED", codes)
        self.assertIn("SERIES_TRAIT_DRIFT", codes)
        self.assertIn("SERIES_WORLD_RULE_CONFLICT", codes)


if __name__ == "__main__":
    unittest.main()
