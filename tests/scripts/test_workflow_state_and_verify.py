"""Tests for workflow-state.py and verify-workflow.py."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
STATE_SCRIPT = REPO_ROOT / "scripts" / "workflow-state.py"
VERIFY_SCRIPT = REPO_ROOT / "scripts" / "verify-workflow.py"
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-clean"


class WorkflowStateAndVerifyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.project = self.tmp / "novel"
        shutil.copytree(FIXTURE, self.project)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_workflow_state_lifecycle(self) -> None:
        p1 = subprocess.run(
            [
                sys.executable,
                str(STATE_SCRIPT),
                str(self.project),
                "init",
                "--task",
                "Editorial Board Review",
                "--step",
                "Pass 1: Developmental",
                "--step",
                "Pass 2: Line Edit",
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(p1.returncode, 0, p1.stdout + p1.stderr)
        self.assertIn("TASK: Editorial Board Review", p1.stdout)
        self.assertIn("STATUS: In Progress", p1.stdout)

        p2 = subprocess.run(
            [
                sys.executable,
                str(STATE_SCRIPT),
                str(self.project),
                "--json",
                "checkpoint",
                "--complete",
                "Pass 1: Developmental",
                "--note",
                "Completed developmental pass",
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(p2.returncode, 0, p2.stdout + p2.stderr)
        state = json.loads(p2.stdout)
        self.assertEqual(state["completed"], ["Pass 1: Developmental"])
        self.assertEqual(state["in_progress"], ["Pass 2: Line Edit"])

        p3 = subprocess.run(
            [sys.executable, str(STATE_SCRIPT), str(self.project), "--json", "complete"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(p3.returncode, 0)
        done = json.loads(p3.stdout)
        self.assertEqual(done["status"], "Completed")

    def test_verify_workflow_plan_and_draft_stages(self) -> None:
        for stage in ("plan", "draft"):
            proc = subprocess.run(
                [sys.executable, str(VERIFY_SCRIPT), str(self.project), "--stage", stage, "--json"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            data = json.loads(proc.stdout)
            self.assertEqual(data["tool"], "verify-workflow")
            self.assertEqual(data["stage"], stage)
            self.assertTrue(data["passed"])


if __name__ == "__main__":
    unittest.main()
