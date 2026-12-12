"""Regression baseline: repository-level invariants that must never silently drift.

- The generated skill catalogue matches the skills on disk.
- All skill names are globally unique.
- The prose-quality fixtures behave as designed (slop flagged, grounded clean).
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def all_skill_names() -> list[str]:
    return [p.parent.name for p in sorted((REPO_ROOT / "skills").rglob("SKILL.md"))]


class CatalogueConsistency(unittest.TestCase):
    def test_catalogue_count_matches_disk(self) -> None:
        catalog = (REPO_ROOT / "docs" / "SKILL-CATALOG.md").read_text(encoding="utf-8")
        disk_count = len(all_skill_names())
        self.assertIn(f"{disk_count}", catalog)

    def test_skill_names_unique_and_valid(self) -> None:
        names = all_skill_names()
        self.assertEqual(len(names), len(set(names)), "duplicate skill names found")
        for name in names:
            self.assertRegex(name, NAME_RE)

    def test_marketplace_manifest_exists_and_lists_all(self) -> None:
        manifest = json.loads((REPO_ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        text = json.dumps(manifest)
        for name in all_skill_names():
            self.assertIn(name, text, f"skill {name!r} missing from marketplace.json")


class ProseFixtureBehaviour(unittest.TestCase):
    def test_slop_sample_is_flagged(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "prose-audit.py"),
             str(REPO_ROOT / "tests" / "fixtures" / "prose-samples" / "slop-sample.md")],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(proc.returncode, 0, "slop sample must produce findings")

    def test_grounded_sample_is_clean(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "prose-audit.py"),
             str(REPO_ROOT / "tests" / "fixtures" / "prose-samples" / "grounded-sample.md")],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, f"grounded sample flagged: {proc.stdout}")


if __name__ == "__main__":
    unittest.main()
