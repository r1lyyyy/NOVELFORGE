"""Tests for prose-baseline: project-calibrated prose fingerprints and drift checks."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPT = REPO_ROOT / "scripts" / "prose-baseline.py"
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-clean"

VOCAB = ("the harbor light kept vigil over cold water and Elena watched the tide turn with patience "
         "born of habit while Tomas counted the moored boats remembering every man who sailed them out").split()


BASELINE_PATTERN = (9, 11, 13, 17)


def _sentence(k: int, idx: int) -> str:
    words = [VOCAB[(idx + j) % len(VOCAB)] for j in range(k)]
    return " ".join(words).capitalize() + "."


def write_chapter(project: Path, name: str, paragraphs: int = 4, sentence_len: int | None = None, adverbs: bool = False) -> None:
    """Deterministic synthetic chapters. sentence_len=None -> baseline-like rhythm
    cycling 9/11/13/17; a small fixed value produces an obviously deviant chapter."""
    parts = []
    idx = 0
    for _ in range(paragraphs):
        sents = []
        for p in range(10):
            k = sentence_len if sentence_len is not None else BASELINE_PATTERN[p % len(BASELINE_PATTERN)]
            s = _sentence(max(2, k), idx)
            if adverbs and p % 2 == 0:
                s = s.replace(VOCAB[idx % len(VOCAB)].capitalize(), "Slowly", 1)
            sents.append(s)
            idx += k
        parts.append(" ".join(sents))
    body = f"---\nid: \"{name}\"\n---\n\n# Chapter\n\n" + "\n\n".join(parts) + "\n"
    (project / "manuscript" / "chapters").mkdir(parents=True, exist_ok=True)
    (project / "manuscript" / "chapters" / f"{name}.md").write_text(body, encoding="utf-8")


def run(project: Path, *args: str) -> tuple[int, str]:
    proc = subprocess.run([sys.executable, str(SCRIPT), str(project), *args], capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


class ProseBaseline(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.project = self.tmp / "novel"
        shutil.copytree(FIXTURE, self.project)
        (self.project / "manuscript" / "chapters").mkdir(parents=True, exist_ok=True)
        for old in (self.project / "manuscript" / "chapters").glob("*.md"):
            old.unlink()

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_learn_writes_baseline(self) -> None:
        for n in ("ch-01", "ch-02", "ch-03"):
            write_chapter(self.project, n)
        code, out = run(self.project, "learn")
        self.assertEqual(code, 0)
        baseline = json.loads((self.project / "continuity" / "prose-baseline.json").read_text())
        self.assertEqual(baseline["schema"], 1)
        self.assertEqual(len(baseline["chapters_included"]), 3)
        self.assertIn("mean_words_per_sentence", baseline["baseline"])

    def test_learn_refuses_overwrite_without_force(self) -> None:
        write_chapter(self.project, "ch-01")
        run(self.project, "learn")
        code, out = run(self.project, "learn")
        self.assertEqual(code, 2)
        self.assertIn("--force", out)

    def test_check_detects_drift_from_baseline(self) -> None:
        for n in ("ch-01", "ch-02", "ch-03"):
            write_chapter(self.project, n)
        run(self.project, "learn")
        write_chapter(self.project, "ch-99", paragraphs=1, sentence_len=3, adverbs=True)
        code, out = run(self.project, "check")
        self.assertEqual(code, 0)
        self.assertIn("mean_words_per_sentence", out)
        self.assertIn("baseline-drift", out)

    def test_check_json_shape(self) -> None:
        for n in ("ch-01", "ch-02", "ch-03"):
            write_chapter(self.project, n)
        run(self.project, "learn")
        write_chapter(self.project, "ch-99", paragraphs=1, sentence_len=3, adverbs=True)
        code, out = run(self.project, "check", "--json")
        self.assertEqual(code, 0)
        payload = json.loads(out[out.index("{"):])
        self.assertEqual(payload["tool"], "prose-baseline")
        self.assertEqual(payload["mode"], "check")
        self.assertGreaterEqual(payload["warning_count"], 1)
        self.assertTrue(all(w["level"] == "WARNING" for w in payload["warnings"]))

    def test_check_strict_exits_1_on_warnings(self) -> None:
        for n in ("ch-01", "ch-02", "ch-03"):
            write_chapter(self.project, n)
        run(self.project, "learn")
        write_chapter(self.project, "ch-99", paragraphs=1, sentence_len=3, adverbs=True)
        code, _ = run(self.project, "check", "--strict")
        self.assertEqual(code, 1)

    def test_check_consistent_chapter_no_warnings(self) -> None:
        for n in ("ch-01", "ch-02", "ch-03"):
            write_chapter(self.project, n, sentence_len=12)
        run(self.project, "learn")
        write_chapter(self.project, "ch-04", sentence_len=12)
        code, out = run(self.project, "check", "--strict")
        self.assertEqual(code, 0)
        self.assertIn("0 warning(s)", out)

    def test_check_without_baseline_exits_2(self) -> None:
        write_chapter(self.project, "ch-01")
        code, out = run(self.project, "check")
        self.assertEqual(code, 2)
        self.assertIn("learn", out)

    def test_missing_chapters_exit_2(self) -> None:
        code, out = run(self.project, "learn")
        self.assertEqual(code, 2)
        self.assertIn("manuscript/chapters", out)

    def test_unknown_chapter_spec_exits_2(self) -> None:
        write_chapter(self.project, "ch-01")
        code, out = run(self.project, "learn", "--chapter", "ch-77")
        self.assertEqual(code, 2)
        self.assertIn("ch-77", out)


if __name__ == "__main__":
    unittest.main()