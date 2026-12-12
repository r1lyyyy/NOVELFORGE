"""Tests for loop-report: telemetry & drift dashboard for infinite writing loops."""

from __future__ import annotations

import json
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPT = REPO_ROOT / "scripts" / "loop-report.py"
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-clean"

VOCAB = ("the harbor light kept vigil over cold water and Elena watched the tide turn while Tomas "
         "counted the moored boats remembering every man who sailed out and never back again").split()


def run(project: Path, *args: str) -> tuple[int, str]:
    proc = subprocess.run([sys.executable, str(SCRIPT), str(project), *args], capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


class LoopReport(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.project = self.tmp / "novel"
        shutil.copytree(FIXTURE, self.project)
        (self.project / "manuscript" / "chapters").mkdir(parents=True, exist_ok=True)
        for old in (self.project / "manuscript" / "chapters").glob("*.md"):
            old.unlink()
        (self.project / "outlines").mkdir(parents=True, exist_ok=True)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _chapter(self, num: int, sentence_len: int = 11, padding: int = 0) -> None:
        rng = random.Random(num)
        sents = []
        for _ in range(40):
            k = max(3, sentence_len + rng.choice([-4, -2, 0, 2, 5]))
            sents.append(" ".join(rng.choices(VOCAB, k=k)).capitalize() + ".")
        body = " ".join(sents) + (" salt fog ghost" * max(0, padding // 3))
        (self.project / "manuscript" / "chapters" / f"ch-{num:02d}.md").write_text(
            f"---\nid: \"ch-{num:02d}\"\nsequence_index: {num}\n---\n\n# Chapter {num}\n\n{body}\n", encoding="utf-8")

    def _state(self, **overrides) -> Path:
        state = {
            "loop_id": "loop-test", "status": "running", "iteration": 3,
            "start_chapter": 12, "chapters_completed": [12, 13, 14],
            "stop_target": {"type": "story_complete"},
            "guardrails": {"max_iterations": 50},
            "gate_failures": [], "warnings": [], "assumptions_log": [],
            "next_beat": "next beat",
        }
        state.update(overrides)
        path = self.project / "outlines" / "write-loop.json"
        path.write_text(json.dumps(state), encoding="utf-8")
        return path

    def test_report_from_healthy_loop(self) -> None:
        for n in (12, 13, 14):
            self._chapter(n)
        self._state()
        code, out = run(self.project)
        self.assertEqual(code, 0)
        self.assertIn("loop-test", out)
        self.assertIn("ch-12", out)
        self.assertIn("3 chapter(s) reported, 0 finding(s)", out)

    def test_missing_chapter_is_error_exit_1(self) -> None:
        for n in (12, 13):
            self._chapter(n)
        self._state(chapters_completed=[12, 13, 99])
        code, out = run(self.project)
        self.assertEqual(code, 1)
        self.assertIn("missing-chapter", out)

    def test_json_shape(self) -> None:
        for n in (12, 13):
            self._chapter(n)
        self._state(chapters_completed=[12, 13])
        code, out = run(self.project, "--json")
        self.assertEqual(code, 0)
        payload = json.loads(out[out.index("{"):])
        self.assertEqual(payload["tool"], "loop-report")
        self.assertEqual(payload["schema"], 1)
        self.assertEqual(len(payload["chapters"]), 2)
        self.assertIn("run_summary", payload)
        self.assertIn("iteration_slope_words_per_chapter", payload["run_summary"])

    def test_length_inflation_flagged(self) -> None:
        for i, n in enumerate((12, 13, 14, 15, 16)):
            self._chapter(n, padding=0 if i < 4 else 900)
        self._state(chapters_completed=[12, 13, 14, 15, 16])
        code, out = run(self.project)
        self.assertEqual(code, 0)
        self.assertIn("length-inflation", out)

    def test_no_loop_state_exits_2(self) -> None:
        for n in (12,):
            self._chapter(n)
        code, out = run(self.project)
        self.assertEqual(code, 2)
        self.assertIn("workflow-infinite-writing", out)

    def test_custom_loop_state_path(self) -> None:
        for n in (12,):
            self._chapter(n)
        custom = self._state(chapters_completed=[12])
        code, out = run(self.project, "--loop-state", str(custom))
        self.assertEqual(code, 0)
        self.assertIn("loop-test", out)

    def test_strict_exit_1_on_findings(self) -> None:
        # Without --strict, WARNING-level findings still exit 0 (the report succeeded).
        for i, n in enumerate((12, 13, 14, 15, 16)):
            self._chapter(n, padding=0 if i < 4 else 900)
        self._state(chapters_completed=[12, 13, 14, 15, 16])
        code, out = run(self.project)
        self.assertEqual(code, 0)
        self.assertIn("length-inflation", out)
        # With --strict, the same findings gate the exit code.
        code2, _ = run(self.project, "--strict")
        self.assertEqual(code2, 1)
        # ERROR-level findings (missing chapter) exit 1 even without --strict.
        self._state(chapters_completed=[12, 13, 14, 15, 16, 42])
        code3, _ = run(self.project)
        self.assertEqual(code3, 1)


if __name__ == "__main__":
    unittest.main()