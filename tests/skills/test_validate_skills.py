"""Tests for repository-wide skill validation and validator negative edge cases."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
VALIDATOR = REPO_ROOT / "scripts" / "validate-skills.py"


class SkillValidationTests(unittest.TestCase):
    def test_repo_passes_strict_validation(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(VALIDATOR), "--strict", "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        payload = json.loads(proc.stdout)
        self.assertEqual(
            proc.returncode,
            0,
            msg=f"Strict skill validation failed:\nErrors: {payload['errors']}\nWarnings: {payload['warnings']}",
        )
        self.assertEqual(payload["error_count"], 0)
        self.assertEqual(payload["warning_count"], 0)
        self.assertGreaterEqual(payload["specialist_skills"], 100)

    def test_validator_catches_bad_frontmatter_and_missing_gotchas(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "router").mkdir(parents=True)
            (root / "router" / "references").mkdir(parents=True)
            (root / "router" / "SKILL.md").write_text(
                "---\nname: router\ndescription: Dispatcher.\n---\n# Router\n\n## Gotchas\n- x\n",
                encoding="utf-8",
            )
            (root / "router" / "references" / "skill-catalog.md").write_text("| `bad-name` | trigger |\n", encoding="utf-8")
            (root / "README.md").write_text("1 specialist skills\n", encoding="utf-8")
            (root / "docs").mkdir()
            (root / "docs" / "SKILL-CATALOG.md").write_text("`bad-name`\n", encoding="utf-8")
            (root / ".claude-plugin").mkdir()
            (root / ".claude-plugin" / "marketplace.json").write_text('{"plugins": []}', encoding="utf-8")

            bad_skill = root / "skills" / "prose" / "wrong-folder"
            bad_skill.mkdir(parents=True)
            (bad_skill / "SKILL.md").write_text(
                "---\nname: bad-name\ndescription: Missing boundary and has <tag>.\nextra_key: nope\n---\n# Bad\nSee `references/missing.md`.\n",
                encoding="utf-8",
            )
            (bad_skill / "agents").mkdir()
            (bad_skill / "agents" / "openai.yaml").write_text(
                'interface:\n  display_name: "Bad"\n  short_description: "Too short"\n  default_prompt: "No dollar ref"\n',
                encoding="utf-8",
            )

            proc = subprocess.run(
                [sys.executable, str(VALIDATOR), "--root", str(root), "--strict", "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 1)
            report = json.loads(proc.stdout)
            joined_errors = "\n".join(report["errors"])
            joined_warnings = "\n".join(report["warnings"])
            self.assertIn("non-portable frontmatter", joined_errors)
            self.assertIn("must equal folder name", joined_errors)
            self.assertIn("angle brackets", joined_errors)
            self.assertIn("does not resolve", joined_errors)
            self.assertIn("short_description", joined_errors)
            self.assertIn("default_prompt", joined_errors)
            self.assertIn("Not for", joined_warnings)
            self.assertIn("Gotchas", joined_warnings)


if __name__ == "__main__":
    unittest.main()
