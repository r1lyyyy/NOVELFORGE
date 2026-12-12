"""Tests for query-memory: deterministic queries over NOVELFORGE index memory."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPT = REPO_ROOT / "scripts" / "query-memory.py"
CLEAN = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-clean"
VIOLATIONS = REPO_ROOT / "tests" / "fixtures" / "projects" / "harbor-light-violations"


def run(*args: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), *args], capture_output=True, text=True
    )
    return proc.returncode, proc.stdout + proc.stderr


class PublicApi(unittest.TestCase):
    def test_who_knows_matches_fact_tokens(self) -> None:
        code, out = run(str(CLEAN), "who-knows", "logbook deed")
        self.assertEqual(code, 0)
        self.assertIn("sec-heirloom", out)
        self.assertIn("char-elena-maris: knows", out)

    def test_who_knows_json_shape(self) -> None:
        code, out = run(str(CLEAN), "--json", "who-knows", "logbook")
        self.assertEqual(code, 0)
        payload = json.loads(out.split("query-memory", 1)[1]) if False else json.loads(out)
        self.assertEqual(payload["tool"], "query-memory")
        self.assertEqual(len(payload["results"]), 1)
        states = {r["character"]: r["state"] for r in payload["results"][0]["readers"]}
        self.assertEqual(states["char-tomas-vale"], "unaware")

    def test_who_knows_respects_by_order(self) -> None:
        code, out = run(str(CLEAN), "--json", "who-knows", "logbook", "--by-order", "0")
        self.assertEqual(code, 0)
        payload = json.loads(out)
        self.assertEqual(payload["results"][0]["readers"], [])

    def test_unresolved_setups_finds_unpaid(self) -> None:
        code, out = run(str(VIOLATIONS), "unresolved-setups")
        self.assertEqual(code, 0)
        self.assertIn("setup-lighthouse-key", out)

    def test_unresolved_setups_clean_project_empty(self) -> None:
        code, out = run(str(CLEAN), "--json", "unresolved-setups")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["unresolved_setups"], [])

    def test_events_chapter_filter_via_timeline_order(self) -> None:
        code, out = run(str(CLEAN), "--json", "events", "--chapter", "ch-02")
        self.assertEqual(code, 0)
        payload = json.loads(out)
        self.assertEqual([e["event"] for e in payload["events"]], ["evt-storm"])

    def test_where_is_reports_location_and_last_chapter(self) -> None:
        code, out = run(str(CLEAN), "--json", "where-is", "char-tomas-vale")
        self.assertEqual(code, 0)
        payload = json.loads(out)
        self.assertEqual(payload["current_location"], "loc-inland")
        self.assertEqual(payload["last_chapter"], "ch-02")
        self.assertEqual(payload["appearances"], 2)

    def test_who_was_with_lists_costar(self) -> None:
        code, out = run(str(CLEAN), "who-was-with", "char-tomas-vale")
        self.assertEqual(code, 0)
        self.assertIn("char-elena-maris", out)

    def test_last_seen_since_filter(self) -> None:
        code, out = run(str(CLEAN), "--json", "last-seen", "--since", "1")
        self.assertEqual(code, 0)
        payload = json.loads(out)
        rows = {r["character"]: r for r in payload["characters"]}
        self.assertIn("char-elena-maris", rows)
        self.assertEqual(rows["char-elena-maris"]["last_chapter"], "ch-01")

    def test_timeline_lists_chapters_chronologically(self) -> None:
        code, out = run(str(CLEAN), "--json", "timeline")
        self.assertEqual(code, 0)
        orders = [c["timeline_order"] for c in json.loads(out)["chapters"]]
        self.assertEqual(orders, [1, 2])

    def test_rules_includes_name_and_forbidden_actions(self) -> None:
        code, out = run(str(CLEAN), "--json", "rules")
        self.assertEqual(code, 0)
        rules = json.loads(out)["rules"]
        self.assertEqual(rules[0]["name"], "The Tide-Binding")
        self.assertIn("open the sea-gate", rules[0]["forbidden_actions"])

    def test_character_lookup(self) -> None:
        code, out = run(str(CLEAN), "--json", "character", "char-tomas-vale")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["character"]["id"], "char-tomas-vale")

    def test_relationships_for_character(self) -> None:
        code, out = run(str(CLEAN), "--json", "relationships", "char-tomas-vale")
        self.assertEqual(code, 0)
        rels = json.loads(out)["relationships"]
        self.assertTrue(any(r["relationship"] == "rel-elena-tomas" for r in rels))

    def test_search_spans_indexes(self) -> None:
        code, out = run(str(CLEAN), "--json", "search", "sea-gate")
        self.assertEqual(code, 0)
        self.assertGreaterEqual(json.loads(out)["count"], 1)

    def test_invalid_project_exits_2(self) -> None:
        code, out = run("/nonexistent-novelforge-dir", "who-knows", "x")
        self.assertEqual(code, 2)
        self.assertIn("indexes/", out)


if __name__ == "__main__":
    unittest.main()