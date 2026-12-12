"""Adversarial canon tests: deliberate canon damage must be flagged, never ignored.

Covers the master specification's adversarial scenarios:
  - A character's death incorrectly interpreted as deletion of historical records.
  - Two project files contradicting one another (frontmatter vs index).
  - An agent-generated proposal treated as approved canon.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
VIOLATIONS = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-violations"


def audit_codes() -> set[str]:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "continuity-audit.py"), str(VIOLATIONS), "--json"],
        capture_output=True,
        text=True,
        check=False,
    )
    data = json.loads(proc.stdout)
    return {issue["code"] for issue in data.get("errors", []) + data.get("warnings", [])}


class AdversarialCanonDetection(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.codes = audit_codes()

    def test_death_is_not_deletion(self) -> None:
        """A confirmed_dead character whose historical profile was deleted must be flagged."""
        self.assertIn("deceased-record-deleted", self.codes)

    def test_two_files_contradicting_each_other(self) -> None:
        """Frontmatter status 'active' vs index status 'confirmed_dead' must be flagged."""
        self.assertIn("file-index-contradiction", self.codes)

    def test_agent_proposal_masquerading_as_canon(self) -> None:
        """A canon_status 'proposed' character appearing in a canon chapter must be flagged."""
        self.assertIn("unapproved-proposal-in-canon", self.codes)

    def test_canon_conflicts_are_errors_not_warnings(self) -> None:
        """Canon-integrity violations must block (ERROR level), not merely advise."""
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "continuity-audit.py"), str(VIOLATIONS), "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        data = json.loads(proc.stdout)
        err_codes = {issue["code"] for issue in data.get("errors", [])}
        for code in ("deceased-record-deleted", "file-index-contradiction", "unapproved-proposal-in-canon"):
            self.assertIn(code, err_codes)
        self.assertNotEqual(proc.returncode, 0)


if __name__ == "__main__":
    unittest.main()
