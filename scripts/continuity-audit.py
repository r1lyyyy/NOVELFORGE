#!/usr/bin/env python3
"""Deterministic narrative continuity auditor for NOVELFORGE novel projects.

Detects:
  - Characters appearing before their introduction (outside flashbacks)
  - Confirmed-dead characters appearing alive after death (without flashback/resurrection)
  - Deleted historical files for confirmed-dead characters
  - Incorrect stated character ages vs birth_year and chapter/event year
  - Contradictory physical trait descriptions vs canonical profile
  - Forgotten active injuries ignored in subsequent scenes
  - Characters acting on secrets before learning them (accidental omniscience)
  - Character simultaneously present at two different locations at the same timeline_order
  - Relationship inconsistencies (unknown participants, active status with deceased member)
  - Contradictory historical/causal event ordering (cause after effect)
  - Forgotten / dormant plotlines and dangling plotline dependencies
  - Missing payoffs or unplanted payoffs in setups.json
  - World-rule violations (forbidden action invoked without authorized exception)
  - Adversarial canon conflicts (unapproved proposal treated as canon, file frontmatter mismatch)

Read-only, Python 3.10+ standard library only, no network calls.
Exit codes: 0 clean, 1 errors (or warnings with --strict), 2 usage/invalid project.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

YEAR_RE = re.compile(r"\b(\d{4})\b")


@dataclass
class Issue:
    level: str  # ERROR, WARNING, NOTE
    code: str
    file: str
    line: int | None
    message: str
    fix: str

    def as_dict(self) -> dict[str, object]:
        return {
            "code": self.code,
            "file": self.file,
            "line": self.line,
            "message": self.message,
            "fix": self.fix,
        }


def _load_json(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _parse_frontmatter(path: Path) -> dict[str, str]:
    if not path.is_file():
        return {}
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), None)
    if end is None:
        return {}
    out: dict[str, str] = {}
    for line in lines[1:end]:
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            out[m.group(1)] = m.group(2).strip().strip("\"'")
    return out


def _extract_year(date_val: object) -> int | None:
    if not isinstance(date_val, str):
        return None
    m = YEAR_RE.search(date_val)
    return int(m.group(1)) if m else None


def audit_continuity(project_dir: Path) -> tuple[list[Issue], int]:
    issues: list[Issue] = []
    idx_dir = project_dir / "indexes"

    chars_doc = _load_json(idx_dir / "characters.json") or {"characters": []}
    rels_doc = _load_json(idx_dir / "relationships.json") or {"relationships": []}
    plots_doc = _load_json(idx_dir / "plotlines.json") or {"plotlines": []}
    events_doc = _load_json(idx_dir / "events.json") or {"events": []}
    locs_doc = _load_json(idx_dir / "locations.json") or {"locations": []}
    timeline_doc = _load_json(idx_dir / "timeline.json") or {"chapters": []}
    knowledge_doc = _load_json(idx_dir / "knowledge.json") or {"facts": []}
    setups_doc = _load_json(idx_dir / "setups.json") or {"setups": []}
    rules_doc = _load_json(idx_dir / "world-rules.json") or {"rules": []}

    files_checked = sum(1 for p in idx_dir.glob("*.json")) if idx_dir.is_dir() else 0

    chars = {c["id"]: c for c in chars_doc.get("characters", []) if isinstance(c, dict) and "id" in c}
    events = {e["id"]: e for e in events_doc.get("events", []) if isinstance(e, dict) and "id" in e}
    plots = {p["id"]: p for p in plots_doc.get("plotlines", []) if isinstance(p, dict) and "id" in p}
    locs = {l["id"]: l for l in locs_doc.get("locations", []) if isinstance(l, dict) and "id" in l}
    facts = {f["id"]: f for f in knowledge_doc.get("facts", []) if isinstance(f, dict) and "id" in f}
    rules = {r["id"]: r for r in rules_doc.get("rules", []) if isinstance(r, dict) and "id" in r}
    chapters = [ch for ch in timeline_doc.get("chapters", []) if isinstance(ch, dict)]

    # 1. Character file preservation & frontmatter conflict checks (adversarial + death archival)
    for cid, ch_rec in chars.items():
        rel_file = ch_rec.get("file", "")
        fpath = project_dir / rel_file if rel_file else None
        if fpath and fpath.is_file():
            files_checked += 1
            fm = _parse_frontmatter(fpath)
            fm_status = fm.get("status")
            if fm_status and fm_status != ch_rec.get("status"):
                issues.append(
                    Issue(
                        "ERROR",
                        "file-index-contradiction",
                        rel_file,
                        None,
                        f"{cid}: frontmatter status {fm_status!r} contradicts indexes/characters.json status {ch_rec.get('status')!r}",
                        "Resolve same-level canon conflict with the user and synchronize both files.",
                    )
                )
            fm_canon = fm.get("canon_status")
            if fm_canon and fm_canon != ch_rec.get("canon_status"):
                issues.append(
                    Issue(
                        "ERROR",
                        "canon-status-conflict",
                        rel_file,
                        None,
                        f"{cid}: frontmatter canon_status {fm_canon!r} contradicts indexes/characters.json {ch_rec.get('canon_status')!r}",
                        "Arbitrate canon authority level and align canon_status across index and profile.",
                    )
                )
        elif ch_rec.get("status") == "confirmed_dead":
            issues.append(
                Issue(
                    "ERROR",
                    "deceased-record-deleted",
                    "indexes/characters.json",
                    None,
                    f"{cid}: confirmed_dead character's historical profile {rel_file!r} is missing/deleted",
                    "Restore the character profile under characters/deceased/ — never delete dead characters' records.",
                )
            )

    # Track simultaneous locations: (char_id, timeline_order) -> set of locations
    char_loc_at_order: dict[tuple[str, int | float], set[str]] = {}

    # 2. Audit every chapter in timeline.json
    for ch in chapters:
        ch_id = ch.get("chapter_id", "unknown-chapter")
        order = ch.get("timeline_order")
        is_fb = bool(ch.get("is_flashback", False))
        ch_year = _extract_year(ch.get("date"))
        ch_loc = ch.get("primary_location")
        present = ch.get("present_characters", []) or []

        if ch_loc and ch_loc not in locs:
            issues.append(
                Issue(
                    "ERROR",
                    "unknown-location",
                    "indexes/timeline.json",
                    None,
                    f"{ch_id}: primary_location {ch_loc!r} not found in indexes/locations.json",
                    f"Add {ch_loc} to indexes/locations.json or fix typo.",
                )
            )

        for cid in present:
            if cid not in chars:
                issues.append(
                    Issue(
                        "ERROR",
                        "unknown-character",
                        "indexes/timeline.json",
                        None,
                        f"{ch_id}: present character {cid!r} not found in indexes/characters.json",
                        f"Register {cid} in indexes/characters.json.",
                    )
                )
                continue
            crec = chars[cid]

            # Adversarial check: unapproved proposal appearing in canon chapter
            if ch.get("canon_status", "canon") == "canon" and crec.get("canon_status") == "proposed":
                issues.append(
                    Issue(
                        "ERROR",
                        "unapproved-proposal-in-canon",
                        "indexes/timeline.json",
                        None,
                        f"{ch_id}: canon chapter uses unapproved 'proposed' character {cid}",
                        f"Obtain user approval and promote {cid} to 'canon' (or mark chapter tentative).",
                    )
                )

            if isinstance(order, (int, float)) and not is_fb:
                intro_order = crec.get("introduction_order")
                if isinstance(intro_order, (int, float)) and order < intro_order:
                    issues.append(
                        Issue(
                            "ERROR",
                            "pre-introduction-appearance",
                            "indexes/timeline.json",
                            None,
                            f"{ch_id} (order {order}): {cid} appears before introduction_order ({intro_order})",
                            "Mark scene as flashback, adjust introduction_order, or remove premature appearance.",
                        )
                    )

                death_order = crec.get("death_order")
                res_order = crec.get("resurrection_order")
                if crec.get("status") == "confirmed_dead" and isinstance(death_order, (int, float)) and order > death_order:
                    issues.append(
                        Issue(
                            "ERROR",
                            "dead-character-alive",
                            "indexes/timeline.json",
                            None,
                            f"{ch_id} (order {order}): confirmed_dead character {cid} (died at order {death_order}) appears alive without flashback flag",
                            "Set is_flashback=true, remove appearance, or document authorized resurrection under world rules.",
                        )
                    )
                elif crec.get("status") == "resurrected" and isinstance(death_order, (int, float)) and isinstance(res_order, (int, float)):
                    if death_order < order < res_order:
                        issues.append(
                            Issue(
                                "ERROR",
                                "dead-character-alive",
                                "indexes/timeline.json",
                                None,
                                f"{ch_id} (order {order}): {cid} appears between death_order ({death_order}) and resurrection_order ({res_order})",
                                "Mark as flashback or fix timeline_order.",
                            )
                        )

            if isinstance(order, (int, float)) and ch_loc:
                char_loc_at_order.setdefault((cid, order), set()).add(ch_loc)

        # Age consistency check
        ages_stated = ch.get("character_ages_stated", {}) or {}
        if ch_year is not None and isinstance(ages_stated, dict):
            for cid, stated_age in ages_stated.items():
                crec = chars.get(cid)
                if not crec:
                    continue
                byear = crec.get("birth_year")
                if isinstance(byear, int) and isinstance(stated_age, int):
                    expected = ch_year - byear
                    if abs(stated_age - expected) > 1:
                        issues.append(
                            Issue(
                                "ERROR",
                                "age-mismatch",
                                "indexes/timeline.json",
                                None,
                                f"{ch_id} ({ch_year}): {cid} stated as age {stated_age}, but birth_year {byear} implies {expected} (+/-1)",
                                f"Reconcile stated age in {ch_id} or update birth_year with change-impact-analysis.",
                            )
                        )

        # Physical trait contradiction check
        traits_stated = ch.get("character_traits_stated", {}) or {}
        if isinstance(traits_stated, dict):
            for cid, obs in traits_stated.items():
                crec = chars.get(cid)
                if not crec or not isinstance(obs, dict):
                    continue
                canon_traits = crec.get("physical_traits", {}) or {}
                for trait_key, obs_val in obs.items():
                    canon_val = canon_traits.get(trait_key)
                    if canon_val is not None and str(canon_val).lower() != str(obs_val).lower():
                        issues.append(
                            Issue(
                                "ERROR",
                                "physical-trait-contradiction",
                                "indexes/timeline.json",
                                None,
                                f"{ch_id}: {cid} {trait_key}={obs_val!r} contradicts canonical profile {canon_val!r}",
                                f"Fix description in {ch_id} or record intentional disguise/change in canon.",
                            )
                        )

        # Forgotten active injury check
        ignored_inj = ch.get("injuries_ignored_check", {}) or {}
        if isinstance(ignored_inj, dict) and isinstance(order, (int, float)):
            for cid, acknowledged_list in ignored_inj.items():
                crec = chars.get(cid)
                if not crec:
                    continue
                for inj in crec.get("active_injuries", []) or []:
                    if not isinstance(inj, dict):
                        continue
                    inf_order = inj.get("inflicted_order", -1)
                    heal_order = inj.get("healed_order")
                    inj_id = inj.get("id", inj.get("description", "injury"))
                    is_active = order > inf_order and (heal_order is None or order < heal_order)
                    if is_active and inj_id not in (acknowledged_list or []):
                        issues.append(
                            Issue(
                                "WARNING",
                                "forgotten-injury",
                                "indexes/timeline.json",
                                None,
                                f"{ch_id} (order {order}): active injury {inj_id!r} on {cid} not accounted for in chapter",
                                f"Show physical effect of {inj_id!r} in {ch_id} or record healed_order.",
                            )
                        )

        # Knowledge omniscience check
        used_secrets = ch.get("referenced_secrets_used", []) or []
        for use in used_secrets:
            if not isinstance(use, dict):
                continue
            cid = use.get("character_id")
            fid = use.get("fact_id")
            fact = facts.get(fid)
            if not fact:
                issues.append(
                    Issue(
                        "WARNING",
                        "unknown-fact-id",
                        "indexes/timeline.json",
                        None,
                        f"{ch_id}: references unknown secret/fact {fid!r}",
                        f"Add {fid} to indexes/knowledge.json.",
                    )
                )
                continue
            cstate = (fact.get("character_states") or {}).get(cid)
            if not cstate:
                issues.append(
                    Issue(
                        "ERROR",
                        "knowledge-omniscience",
                        "indexes/timeline.json",
                        None,
                        f"{ch_id} (order {order}): {cid} acts on secret {fid!r} with no knowledge record",
                        f"Add a discovery scene/event for {cid} before {ch_id} or remove the knowledge leak.",
                    )
                )
            else:
                state = cstate.get("state")
                learned_at = cstate.get("learned_at_order")
                if state == "unaware":
                    issues.append(
                        Issue(
                            "ERROR",
                            "knowledge-omniscience",
                            "indexes/timeline.json",
                            None,
                            f"{ch_id} (order {order}): {cid} is 'unaware' of {fid!r} yet acts on it",
                            f"Remove the premature knowledge in {ch_id} or update {fid} discovery order.",
                        )
                    )
                elif isinstance(order, (int, float)) and isinstance(learned_at, (int, float)) and order < learned_at:
                    issues.append(
                        Issue(
                            "ERROR",
                            "knowledge-omniscience",
                            "indexes/timeline.json",
                            None,
                            f"{ch_id} (order {order}): {cid} acts on {fid!r} before learning it at order {learned_at}",
                            f"Remove the knowledge leak in {ch_id} or move discovery earlier.",
                        )
                    )

        # World rules check on chapters
        for inv in ch.get("world_rules_used", []) or []:
            if not isinstance(inv, dict):
                continue
            rid = inv.get("rule_id")
            action = inv.get("action", "")
            exception_ref = inv.get("authorized_exception")
            rule = rules.get(rid)
            if not rule:
                issues.append(
                    Issue("WARNING", "unknown-world-rule", "indexes/timeline.json", None, f"{ch_id}: references unknown rule {rid!r}", f"Add {rid} to indexes/world-rules.json.")
                )
                continue
            forbidden = [str(x).lower() for x in (rule.get("forbidden_actions") or [])]
            if str(action).lower() in forbidden and not exception_ref:
                issues.append(
                    Issue(
                        "ERROR",
                        "world-rule-violation",
                        "indexes/timeline.json",
                        None,
                        f"{ch_id}: action {action!r} violates forbidden_actions of world rule {rid!r}",
                        f"Revise {ch_id} to respect {rid} or add a documented exception to world/rules/.",
                    )
                )

    # 3. Audit events (causality, locations, dead/pre-intro participants, rule violations)
    for eid, ev in events.items():
        e_order = ev.get("timeline_order")
        is_fb = bool(ev.get("is_flashback", False))
        e_loc = ev.get("location")
        if e_loc and e_loc not in locs:
            issues.append(
                Issue("ERROR", "unknown-location", "indexes/events.json", None, f"{eid}: location {e_loc!r} not in indexes/locations.json", f"Add {e_loc} to indexes/locations.json.")
            )
        for cause_id in ev.get("causes", []) or []:
            cause_ev = events.get(cause_id)
            if not cause_ev:
                issues.append(
                    Issue("ERROR", "missing-cause-event", "indexes/events.json", None, f"{eid}: cause event {cause_id!r} does not exist", f"Create {cause_id} or fix cause reference.")
                )
            elif isinstance(e_order, (int, float)) and isinstance(cause_ev.get("timeline_order"), (int, float)):
                if cause_ev["timeline_order"] > e_order:
                    issues.append(
                        Issue(
                            "ERROR",
                            "causal-chronology-contradiction",
                            "indexes/events.json",
                            None,
                            f"{eid} (order {e_order}) lists cause {cause_id} which occurs LATER (order {cause_ev['timeline_order']})",
                            "Fix timeline_order or causal link between events.",
                        )
                    )
        for cid in ev.get("participants", []) or []:
            if cid not in chars:
                issues.append(Issue("ERROR", "unknown-character", "indexes/events.json", None, f"{eid}: unknown participant {cid!r}", f"Register {cid} in indexes/characters.json."))
                continue
            if isinstance(e_order, (int, float)) and e_loc and not is_fb:
                char_loc_at_order.setdefault((cid, e_order), set()).add(e_loc)
            crec = chars[cid]
            death_order = crec.get("death_order")
            if not is_fb and crec.get("status") == "confirmed_dead" and isinstance(e_order, (int, float)) and isinstance(death_order, (int, float)) and e_order > death_order:
                issues.append(
                    Issue(
                        "ERROR",
                        "dead-character-alive",
                        "indexes/events.json",
                        None,
                        f"{eid} (order {e_order}): confirmed_dead character {cid} participates after death_order ({death_order})",
                        "Mark event as flashback/posthumous or remove participant.",
                    )
                )

        for inv in ev.get("rule_invocations", []) or []:
            if not isinstance(inv, dict):
                continue
            rid = inv.get("rule_id")
            action = inv.get("action", "")
            rule = rules.get(rid)
            if rule and str(action).lower() in [str(x).lower() for x in (rule.get("forbidden_actions") or [])] and not inv.get("authorized_exception"):
                issues.append(
                    Issue(
                        "ERROR",
                        "world-rule-violation",
                        "indexes/events.json",
                        None,
                        f"{eid}: action {action!r} violates world rule {rid!r}",
                        f"Align event {eid} with {rid} or record an explicit exception.",
                    )
                )

    # 4. Simultaneous-location collision check
    for (cid, order), loc_set in sorted(char_loc_at_order.items()):
        if len(loc_set) > 1:
            issues.append(
                Issue(
                    "ERROR",
                    "simultaneous-location-conflict",
                    "indexes/events.json",
                    None,
                    f"{cid} is placed at multiple locations simultaneously at timeline_order {order}: {sorted(loc_set)}",
                    "Separate the timeline_order slots or correct the character's location.",
                )
            )

    # 5. Relationship integrity check
    for rel in rels_doc.get("relationships", []):
        if not isinstance(rel, dict):
            continue
        rid = rel.get("id", "unknown-rel")
        parts = rel.get("participants", []) or []
        if len(parts) < 2:
            issues.append(Issue("ERROR", "invalid-relationship", "indexes/relationships.json", None, f"{rid}: must have at least 2 participants", "Add participant char-* IDs."))
        for cid in parts:
            if cid not in chars:
                issues.append(Issue("ERROR", "unknown-character", "indexes/relationships.json", None, f"{rid}: participant {cid!r} not in indexes/characters.json", f"Register {cid} or fix ID."))
            elif chars[cid].get("status") == "confirmed_dead" and rel.get("current_status") in ("active", "developing", "romantic", "allied"):
                issues.append(
                    Issue(
                        "WARNING",
                        "relationship-deceased-active",
                        "indexes/relationships.json",
                        None,
                        f"{rid}: current_status is {rel.get('current_status')!r} even though participant {cid} is confirmed_dead",
                        "Update relationship status to 'severed_by_death' or 'posthumous_legacy' while retaining historical_statuses.",
                    )
                )

    # 6. Plotlines: dependencies and forgotten/dormant check
    max_seq = max((ch.get("sequence_index", 0) for ch in chapters if isinstance(ch.get("sequence_index"), int)), default=0)
    chap_seq = {ch.get("chapter_id"): ch.get("sequence_index") for ch in chapters}
    for pid, pl in plots.items():
        for dep_p in pl.get("depends_on_plotlines", []) or []:
            if dep_p not in plots:
                issues.append(Issue("ERROR", "dangling-plot-dependency", "indexes/plotlines.json", None, f"{pid}: depends_on_plotlines references missing {dep_p!r}", "Create plotline or fix dependency ID."))
        for dep_e in pl.get("depends_on_events", []) or []:
            if dep_e not in events:
                issues.append(Issue("ERROR", "dangling-event-dependency", "indexes/plotlines.json", None, f"{pid}: depends_on_events references missing {dep_e!r}", "Create event or fix dependency ID."))
        st = pl.get("status")
        if st in ("active", "developing", "introduced", "dormant", "intersecting", "complicated"):
            last_ch = pl.get("last_touched_chapter")
            threshold = pl.get("dormant_threshold_chapters", 5)
            if last_ch in chap_seq and isinstance(chap_seq[last_ch], int) and isinstance(threshold, int):
                gap = max_seq - chap_seq[last_ch]
                if gap >= threshold:
                    issues.append(
                        Issue(
                            "WARNING",
                            "forgotten-plotline",
                            "indexes/plotlines.json",
                            None,
                            f"{pid} ({st}): untouched for {gap} chapter(s) since {last_ch} (threshold {threshold})",
                            "Re-engage plotline in upcoming chapter, mark 'suspended' with reason, or resolve/abandon explicitly.",
                        )
                    )

    # 7. Setups / payoffs ledger audit
    for su in setups_doc.get("setups", []):
        if not isinstance(su, dict):
            continue
        sid = su.get("id", "unknown-setup")
        st = su.get("status")
        p_ord = su.get("planted_order")
        pay_ord = su.get("payoff_order")
        if st == "paid_off":
            if p_ord is None and not su.get("planted_chapter"):
                issues.append(
                    Issue("ERROR", "unplanted-payoff", "indexes/setups.json", None, f"{sid}: marked paid_off without planted_chapter or planted_order", "Seed the setup earlier or remove payoff claim.")
                )
            elif isinstance(p_ord, (int, float)) and isinstance(pay_ord, (int, float)) and pay_ord < p_ord:
                issues.append(
                    Issue("ERROR", "payoff-before-setup", "indexes/setups.json", None, f"{sid}: payoff_order ({pay_ord}) precedes planted_order ({p_ord})", "Fix chronological order of setup and payoff.")
                )
        elif st in ("planted", "reinforced") and su.get("required_by_order") is not None:
            req = su["required_by_order"]
            max_ord = max((ch.get("timeline_order", 0) for ch in chapters if isinstance(ch.get("timeline_order"), (int, float))), default=0)
            if isinstance(req, (int, float)) and max_ord >= req:
                issues.append(
                    Issue("WARNING", "missing-payoff", "indexes/setups.json", None, f"{sid}: setup planted at {su.get('planted_chapter')} remains unpaid past required_by_order {req}", "Pay off setup, subvert deliberately, or extend deadline.")
                )

    return issues, files_checked


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run deterministic narrative continuity audit on a NOVELFORGE project.")
    parser.add_argument("target", type=Path, help="Path to novel project directory")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    parser.add_argument("--strict", action="store_true", help="Fail on warnings too")
    parser.add_argument("--max-issues", type=int, default=0, help="Cap reported issues (0 = unlimited)")
    args = parser.parse_args(argv)

    root = args.target.resolve()
    if not root.is_dir() or not (root / "indexes").is_dir():
        print(f"ERROR: {root} does not contain a NOVELFORGE indexes/ directory.", file=sys.stderr)
        return 2

    issues, files_checked = audit_continuity(root)
    errors = [i for i in issues if i.level == "ERROR"]
    warnings = [i for i in issues if i.level == "WARNING"]
    notes = [i for i in issues if i.level == "NOTE"]

    ordered = errors + warnings + notes
    limit = args.max_issues if args.max_issues > 0 else len(ordered)
    shown = ordered[:limit]
    truncated = len(ordered) > limit

    if args.json:
        print(
            json.dumps(
                {
                    "tool": "continuity-audit",
                    "schema": 1,
                    "root": str(root),
                    "files_checked": files_checked,
                    "error_count": len(errors),
                    "warning_count": len(warnings),
                    "note_count": len(notes),
                    "errors": [i.as_dict() for i in shown if i.level == "ERROR"],
                    "warnings": [i.as_dict() for i in shown if i.level == "WARNING"],
                    "notes": [i.as_dict() for i in shown if i.level == "NOTE"],
                    "truncated": truncated,
                },
                indent=2,
            )
        )
    else:
        for i in shown:
            loc = f"{i.file}:{i.line}" if i.line else i.file
            print(f"{i.level} {loc}: [{i.code}] {i.message}")
            print(f"  fix: {i.fix}")
        if truncated:
            print(f"... truncated ({len(ordered) - len(shown)} more issue(s))")
        print(f"Summary: {files_checked} files checked, {len(errors)} error(s), {len(warnings)} warning(s).")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
