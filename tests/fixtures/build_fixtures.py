#!/usr/bin/env python3
"""Generate NOVELFORGE narrative regression fixtures (idempotent).

Creates two minimal novel projects under tests/fixtures/projects/:
  - harbor-light-clean/      : fully valid; every auditor must report zero errors.
  - harbor-light-violations/ : identical skeleton with seeded narrative violations
                               that the deterministic auditors must detect.

Regenerate after schema changes:  python3 tests/fixtures/build_fixtures.py
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

FIXTURES = Path(__file__).resolve().parent / "projects"

TOP_FILES = {
    "PROJECT.md": "# Harbor Light — Novel Project\n\nWorking title: Harbor Light. Genre: literary mystery.\n",
    "CREATIVE-BRIEF.md": "# Creative Brief\n\nA lighthouse keeper's daughter returns home in 1999.\n",
    "CANON.md": "# Canon\n\nAll facts below are established canon.\n",
    "STYLE-GUIDE.md": "# Style Guide\n\nClose third person, past tense, restrained register.\n",
    "STORY-BIBLE.md": "# Story Bible\n\nSee PROJECT.md and indexes/ for living records.\n",
}

REQUIRED_DIRS = (
    "manuscript/chapters",
    "characters/active",
    "characters/absent",
    "characters/deceased",
    "relationships",
    "plotlines",
    "events",
    "world",
    "timelines",
    "research",
    "continuity",
    "revisions",
    "decisions",
    "indexes",
)

CHAR_FILES = {
    "characters/deceased/char-elena-maris.md": (
        "---\nname: Elena Maris\nstatus: confirmed_dead\ncanon_status: canon\ndeath_chapter: ch-03\ndeath_order: 3\ndeath_type: accidental\n---\n\n# Elena Maris\n\nThe keeper's daughter. Grey eyes.\n"
    ),
    "characters/active/char-tomas-vale.md": (
        "---\nname: Tomas Vale\nstatus: active\ncanon_status: canon\n---\n\n# Tomas Vale\n\nThe ferryman.\n"
    ),
    "characters/active/char-ghost-plan.md": (
        "---\nname: The Grey Passenger\nstatus: planned\ncanon_status: proposed\n---\n\n# The Grey Passenger\n\nA proposed figure; not yet approved by the user.\n"
    ),
}


def write_json(path: Path, doc: dict) -> None:
    doc.setdefault("schema_version", "1.0.0")
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def skeleton(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    for name, text in TOP_FILES.items():
        (root / name).write_text(text, encoding="utf-8")
    for d in REQUIRED_DIRS:
        (root / d).mkdir(parents=True, exist_ok=True)
    (root / "manuscript" / "chapters" / "ch-01.md").write_text(
        "# Chapter One\n\nElena stood at the rail.\n", encoding="utf-8"
    )
    (root / "world" / "rules").mkdir(parents=True, exist_ok=True)
    (root / "world" / "rules" / "rule-tide-binding.md").write_text(
        "---\nname: rule-tide-binding\ncanon_status: canon\n---\n\n# The Tide-Binding\n\nThe sea-gate may never be opened by mortal hands.\n",
        encoding="utf-8",
    )


def build_clean() -> None:
    root = FIXTURES / "harbor-light-clean"
    if root.exists():
        shutil.rmtree(root)
    skeleton(root)
    for rel, text in CHAR_FILES.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    write_json(root / "indexes" / "characters.json", {
        "characters": [
            {"id": "char-elena-maris", "name": "Elena Maris", "status": "confirmed_dead", "canon_status": "canon", "file": "characters/deceased/char-elena-maris.md", "birth_year": 1980, "introduction_order": 1, "death_order": 3, "physical_traits": {"eyes": "grey"}, "active_injuries": []},
            {"id": "char-tomas-vale", "name": "Tomas Vale", "status": "active", "canon_status": "canon", "file": "characters/active/char-tomas-vale.md", "introduction_order": 1, "active_injuries": []},
        ]
    })
    write_json(root / "indexes" / "relationships.json", {
        "relationships": [
            {"id": "rel-elena-tomas", "participants": ["char-elena-maris", "char-tomas-vale"], "type": "friendship", "current_status": "severed_by_death", "canon_status": "canon", "file": "relationships/rel-elena-tomas.md"}
        ]
    })
    (root / "relationships" / "rel-elena-tomas.md").write_text("---\ncanon_status: canon\n---\n\n# Elena & Tomas\n\nChildhood friends.\n", encoding="utf-8")
    write_json(root / "indexes" / "plotlines.json", {
        "plotlines": [
            {"id": "plot-light-keeper", "title": "The Keeper's Secret", "kind": "main", "status": "resolved", "canon_status": "canon", "file": "plotlines/plot-light-keeper.md"}
        ]
    })
    (root / "plotlines" / "plot-light-keeper.md").write_text("---\ncanon_status: canon\nstatus: resolved\n---\n\n# The Keeper's Secret\n\nResolved in chapter two.\n", encoding="utf-8")
    write_json(root / "indexes" / "events.json", {
        "events": [
            {"id": "evt-storm", "title": "The Storm", "timeline_order": 2, "canon_status": "canon", "file": "events/evt-storm.md", "location": "loc-inland", "participants": ["char-tomas-vale"], "date": "1999-05-01T18:00:00"}
        ]
    })
    (root / "events" / "evt-storm.md").write_text("---\ncanon_status: canon\n---\n\n# The Storm\n\nA storm closes the harbor.\n", encoding="utf-8")
    write_json(root / "indexes" / "locations.json", {
        "locations": [
            {"id": "loc-harbor", "name": "Harbor Row", "type": "district", "canon_status": "canon", "file": "world/geography/loc-harbor.md", "travel_times_hours": {"loc-inland": 6}},
            {"id": "loc-inland", "name": "Inland Chapel", "type": "building", "canon_status": "canon", "file": "world/geography/loc-inland.md", "travel_times_hours": {"loc-harbor": 6}},
        ]
    })
    geo = root / "world" / "geography"
    geo.mkdir(parents=True, exist_ok=True)
    (geo / "loc-harbor.md").write_text("# Harbor Row\n\nThe working docks.\n", encoding="utf-8")
    (geo / "loc-inland.md").write_text("# Inland Chapel\n\nA roofless chapel.\n", encoding="utf-8")
    write_json(root / "indexes" / "timeline.json", {
        "chronology_mode": "absolute",
        "chapters": [
            {"chapter_id": "ch-01", "sequence_index": 1, "timeline_order": 1, "date": "1999-05-01T08:00:00", "primary_location": "loc-harbor", "present_characters": ["char-elena-maris", "char-tomas-vale"], "character_ages_stated": {"char-elena-maris": 19}, "injuries_ignored_check": {}},
            {"chapter_id": "ch-02", "sequence_index": 2, "timeline_order": 2, "date": "1999-05-01T18:00:00", "primary_location": "loc-inland", "present_characters": ["char-tomas-vale"], "elapsed_hours_from_prev": 10, "injuries_ignored_check": {}},
        ],
    })
    (root / "timelines" / "master-timeline.md").write_text("# Master Timeline\n\n1999-05-01 — the return.\n", encoding="utf-8")
    write_json(root / "indexes" / "knowledge.json", {
        "facts": [
            {"id": "sec-heirloom", "summary": "The keeper's logbook hides a deed.", "truth_status": "true", "canon_status": "canon", "character_states": {"char-elena-maris": {"state": "knows", "learned_at_order": 1, "learned_source": "witnessed"}, "char-tomas-vale": {"state": "unaware"}}}
        ]
    })
    write_json(root / "indexes" / "setups.json", {
        "setups": [
            {"id": "setup-logbook", "description": "The logbook's hidden deed", "status": "paid_off", "canon_status": "canon", "planted_chapter": "ch-01", "planted_order": 1, "payoff_order": 2}
        ]
    })
    write_json(root / "indexes" / "world-rules.json", {
        "rules": [
            {"id": "rule-tide-binding", "name": "The Tide-Binding", "domain": "magic", "canon_status": "canon", "file": "world/rules/rule-tide-binding.md", "forbidden_actions": ["open the sea-gate"]}
        ]
    })


def build_violations() -> None:
    root = FIXTURES / "harbor-light-violations"
    if root.exists():
        shutil.rmtree(root)
    skeleton(root)
    for rel, text in CHAR_FILES.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    # char-wren-oakes: index says confirmed_dead, file frontmatter says active (adversarial same-level conflict)
    wren = root / "characters" / "deceased" / "char-wren-oakes.md"
    wren.parent.mkdir(parents=True, exist_ok=True)
    wren.write_text("---\nname: Wren Oakes\nstatus: active\ncanon_status: canon\n---\n\n# Wren Oakes\n\nThe harbormaster.\n", encoding="utf-8")
    # char-viktor-hane: index says confirmed_dead, file deliberately missing (deleted-history adversarial)

    write_json(root / "indexes" / "characters.json", {
        "characters": [
            {"id": "char-elena-maris", "name": "Elena Maris", "status": "confirmed_dead", "canon_status": "canon", "file": "characters/deceased/char-elena-maris.md", "birth_year": 1980, "introduction_order": 1, "death_order": 3, "physical_traits": {"eyes": "grey"}, "active_injuries": [{"id": "broken-wrist", "description": "broken wrist", "inflicted_order": 1, "healed_order": None}]},
            {"id": "char-tomas-vale", "name": "Tomas Vale", "status": "active", "canon_status": "canon", "file": "characters/active/char-tomas-vale.md", "introduction_order": 3, "active_injuries": []},
            {"id": "char-ghost-plan", "name": "The Grey Passenger", "status": "planned", "canon_status": "proposed", "file": "characters/active/char-ghost-plan.md", "active_injuries": []},
            {"id": "char-wren-oakes", "name": "Wren Oakes", "status": "confirmed_dead", "canon_status": "canon", "file": "characters/deceased/char-wren-oakes.md", "death_order": 2, "active_injuries": []},
            {"id": "char-viktor-hane", "name": "Viktor Hane", "status": "confirmed_dead", "canon_status": "canon", "file": "characters/deceased/char-viktor-hane.md", "death_order": 2, "active_injuries": []},
        ]
    })
    write_json(root / "indexes" / "relationships.json", {
        "relationships": [
            {"id": "rel-elena-tomas", "participants": ["char-elena-maris", "char-tomas-vale"], "type": "friendship", "current_status": "active", "canon_status": "canon", "file": "relationships/rel-elena-tomas.md"}
        ]
    })
    (root / "relationships" / "rel-elena-tomas.md").write_text("---\ncanon_status: canon\n---\n\n# Elena & Tomas\n\nChildhood friends.\n", encoding="utf-8")
    write_json(root / "indexes" / "plotlines.json", {
        "plotlines": [
            {"id": "plot-tide-war", "title": "The Tide War", "kind": "main", "status": "active", "canon_status": "canon", "file": "plotlines/plot-tide-war.md", "depends_on_plotlines": ["plot-missing-line"], "last_touched_chapter": "ch-01", "dormant_threshold_chapters": 2}
        ]
    })
    (root / "plotlines" / "plot-tide-war.md").write_text("---\ncanon_status: canon\nstatus: active\n---\n\n# The Tide War\n\nActive thread.\n", encoding="utf-8")
    write_json(root / "indexes" / "events.json", {
        "events": [
            {"id": "evt-summoning", "title": "The Summoning", "timeline_order": 5, "canon_status": "canon", "file": "events/evt-summoning.md", "location": "loc-inland", "participants": ["char-tomas-vale"], "date": "1999-05-03T00:00:00", "causes": ["evt-aftershock"], "rule_invocations": [{"rule_id": "rule-tide-binding", "action": "open the sea-gate"}]},
            {"id": "evt-aftershock", "title": "The Aftershock", "timeline_order": 6, "canon_status": "canon", "file": "events/evt-aftershock.md", "participants": ["char-elena-maris"], "date": "1999-05-01T00:00:00"},
            {"id": "evt-rowing", "title": "The Night Rowing", "timeline_order": 3, "canon_status": "canon", "file": "events/evt-rowing.md", "location": "loc-harbor", "participants": ["char-elena-maris"], "date": "1999-05-02T09:00:00"},
        ]
    })
    (root / "events" / "evt-summoning.md").write_text("---\ncanon_status: canon\n---\n\n# The Summoning\n\nThe gate opens.\n", encoding="utf-8")
    (root / "events" / "evt-aftershock.md").write_text("---\ncanon_status: canon\n---\n\n# The Aftershock\n\nAfter the gate.\n", encoding="utf-8")
    (root / "events" / "evt-rowing.md").write_text("---\ncanon_status: canon\n---\n\n# The Night Rowing\n\nA rowboat, unseen.\n", encoding="utf-8")
    write_json(root / "indexes" / "locations.json", {
        "locations": [
            {"id": "loc-harbor", "name": "Harbor Row", "type": "district", "canon_status": "canon", "file": "world/geography/loc-harbor.md", "travel_times_hours": {"loc-inland": 10}},
            {"id": "loc-inland", "name": "Inland Chapel", "type": "building", "canon_status": "canon", "file": "world/geography/loc-inland.md", "travel_times_hours": {"loc-harbor": 10}},
        ]
    })
    geo = root / "world" / "geography"
    geo.mkdir(parents=True, exist_ok=True)
    (geo / "loc-harbor.md").write_text("# Harbor Row\n\nThe working docks.\n", encoding="utf-8")
    (geo / "loc-inland.md").write_text("# Inland Chapel\n\nA roofless chapel.\n", encoding="utf-8")
    write_json(root / "indexes" / "timeline.json", {
        "chronology_mode": "absolute",
        "chapters": [
            {"chapter_id": "ch-01", "sequence_index": 1, "timeline_order": 1, "date": "1999-05-01T08:00:00", "primary_location": "loc-harbor", "present_characters": ["char-elena-maris", "char-tomas-vale"], "character_ages_stated": {"char-elena-maris": 19}, "injuries_ignored_check": {}},
            {"chapter_id": "ch-02", "sequence_index": 2, "timeline_order": 2, "date": "1999-05-01T12:00:00", "primary_location": "loc-inland", "present_characters": ["char-elena-maris", "char-tomas-vale", "char-ghost-plan"], "elapsed_hours_from_prev": 4, "character_ages_stated": {"char-elena-maris": 30}, "injuries_ignored_check": {}},
            {"chapter_id": "ch-03", "sequence_index": 3, "timeline_order": 3, "date": "1999-05-02T09:00:00", "primary_location": "loc-inland", "present_characters": ["char-elena-maris"], "character_traits_stated": {"char-elena-maris": {"eyes": "green"}}, "injuries_ignored_check": {"char-elena-maris": []}, "referenced_secrets_used": [{"character_id": "char-elena-maris", "fact_id": "sec-heirloom"}]},
            {"chapter_id": "ch-04", "sequence_index": 4, "timeline_order": 4, "date": "1999-05-02T15:00:00", "primary_location": "loc-inland", "present_characters": ["char-elena-maris"], "injuries_ignored_check": {"char-elena-maris": ["broken-wrist"]}},
        ],
    })
    (root / "timelines" / "master-timeline.md").write_text("# Master Timeline\n\n1999-05-01 — the return.\n", encoding="utf-8")
    write_json(root / "indexes" / "knowledge.json", {
        "facts": [
            {"id": "sec-heirloom", "summary": "The keeper's logbook hides a deed.", "truth_status": "true", "canon_status": "canon", "character_states": {"char-elena-maris": {"state": "knows", "learned_at_order": 5, "learned_source": "witnessed"}, "char-tomas-vale": {"state": "unaware"}}}
        ]
    })
    write_json(root / "indexes" / "setups.json", {
        "setups": [
            {"id": "setup-lighthouse-key", "description": "The lighthouse key passed at the dock", "status": "planted", "canon_status": "canon", "planted_chapter": "ch-01", "planted_order": 1, "required_by_order": 3},
            {"id": "setup-logbook", "description": "The logbook's hidden deed", "status": "paid_off", "canon_status": "canon", "planted_chapter": "ch-01", "planted_order": 1, "payoff_order": 2}
        ]
    })
    write_json(root / "indexes" / "world-rules.json", {
        "rules": [
            {"id": "rule-tide-binding", "name": "The Tide-Binding", "domain": "magic", "canon_status": "canon", "file": "world/rules/rule-tide-binding.md", "forbidden_actions": ["open the sea-gate"]}
        ]
    })


if __name__ == "__main__":
    build_clean()
    build_violations()
    print("fixtures written to", FIXTURES)
