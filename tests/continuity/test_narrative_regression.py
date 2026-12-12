"""Narrative regression tests: NOVELFORGE must CATCH seeded story violations.

The violation fixture (tests/fixtures/projects/harbor-light-violations) seeds one or
more instances of every failure mode in the master specification. Each test asserts
that the deterministic auditors detect the corresponding error/warning code — and
that the clean fixture (harbor-light-clean) triggers none of them.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CLEAN = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-clean"
VIOLATIONS = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-violations"


def run_script(script: str, target: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / script), str(target), "--json"],
        capture_output=True,
        text=True,
        check=False,
    )


def codes(proc: subprocess.CompletedProcess) -> set[str]:
    data = json.loads(proc.stdout)
    return {issue["code"] for issue in data.get("errors", []) + data.get("warnings", [])}


class NarrativeViolationDetection(unittest.TestCase):
    """Every seeded failure mode must be caught (master spec §9, narrative regression list)."""

    def setUp(self) -> None:
        self.cont = codes(run_script("continuity-audit.py", VIOLATIONS))
        self.timeline = codes(run_script("timeline-check.py", VIOLATIONS))
        self.all_codes = self.cont | self.timeline

    def assert_detected(self, *names: str) -> None:
        for name in names:
            self.assertIn(name, self.all_codes, f"auditors failed to catch {name!r}")

    # -- characters ---------------------------------------------------------
    def test_character_appearing_before_introduction(self) -> None:
        self.assert_detected("pre-introduction-appearance")

    def test_dead_character_appearing_alive(self) -> None:
        self.assert_detected("dead-character-alive")

    def test_incorrect_age_vs_birth_year(self) -> None:
        self.assert_detected("age-mismatch")

    def test_contradictory_physical_description(self) -> None:
        self.assert_detected("physical-trait-contradiction")

    def test_forgotten_active_injury(self) -> None:
        self.assert_detected("forgotten-injury")

    # -- knowledge ----------------------------------------------------------
    def test_character_knowing_undiscovered_secret(self) -> None:
        self.assert_detected("knowledge-omniscience")

    # -- timeline -----------------------------------------------------------
    def test_impossible_travel_timeline(self) -> None:
        self.assert_detected("impossible-travel-time")

    def test_contradictory_chapter_chronology(self) -> None:
        self.assert_detected("date-order-contradiction")

    def test_contradictory_event_causality(self) -> None:
        self.assert_detected("causal-chronology-contradiction")

    # -- relationships --------------------------------------------------------
    def test_incorrect_relationship_with_deceased(self) -> None:
        self.assert_detected("relationship-deceased-active")

    # -- plotlines and payoffs -------------------------------------------------
    def test_forgotten_plotline(self) -> None:
        self.assert_detected("forgotten-plotline")

    def test_dangling_plotline_dependency(self) -> None:
        self.assert_detected("dangling-plot-dependency")

    def test_missing_payoff(self) -> None:
        self.assert_detected("missing-payoff")

    # -- world rules ------------------------------------------------------------
    def test_inconsistent_world_rule(self) -> None:
        self.assert_detected("world-rule-violation")

    # -- locations ---------------------------------------------------------------
    def test_simultaneous_location_conflict(self) -> None:
        self.assert_detected("simultaneous-location-conflict")


class CleanProjectNoFalsePositives(unittest.TestCase):
    """The valid fixture must produce zero errors — auditors must not cry wolf."""

    def test_clean_project_has_zero_errors(self) -> None:
        for script in ("validate-project.py", "continuity-audit.py", "timeline-check.py"):
            with self.subTest(script=script):
                proc = run_script(script, CLEAN)
                data = json.loads(proc.stdout)
                self.assertEqual(
                    data.get("error_count", 0),
                    0,
                    msg=f"{script} false positives: {json.dumps(data.get('errors', []), indent=2)}",
                )


if __name__ == "__main__":
    unittest.main()
