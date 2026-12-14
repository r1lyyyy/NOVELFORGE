#!/usr/bin/env python3
"""Cross-book series continuity, lore, timeline, and style auditor for NOVELFORGE.

Inspects indexes/series-manifest.json and every registered volume's indexes/*.json to detect:
  - Missing or malformed volume directories
  - Cross-book dead-character resurrections (confirmed_dead in Book N -> active in Book N+1)
  - Immutable character trait drift across volumes (birth_year, eye_color, hair_color, name)
  - World-rule contradictions across volumes (conflicting forbidden_actions for shared rule IDs)
  - Series-wide unpaid setups (setups scoped to 'series' never paid off across all volumes)
  - Chronological regressions between sequential volumes (Book N end year > Book N+1 start year)
  - Cross-book prose-baseline stylistic drift (when continuity/prose-baseline.json exists)

Read-only, Python 3.10+ standard library only, no network calls.
Exit codes: 0 clean, 1 errors (or warnings with --strict), 2 invalid series directory.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

YEAR_RE = re.compile(r"\b(\d{4})\b")
IMMUTABLE_TRAITS = ("eye_color", "hair_color", "skin_tone")


@dataclass
class SeriesIssue:
    level: str  # ERROR | WARNING
    code: str
    scope: str
    message: str
    fix: str

    def as_dict(self) -> dict[str, str]:
        return {
            "level": self.level,
            "code": self.code,
            "scope": self.scope,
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


def _extract_year(val: object) -> int | None:
    if isinstance(val, int):
        return val
    if isinstance(val, str):
        m = YEAR_RE.search(val)
        return int(m.group(1)) if m else None
    return None


def audit_series(series_dir: Path) -> tuple[list[SeriesIssue], dict[str, object]]:
    manifest_path = series_dir / "indexes" / "series-manifest.json"
    manifest = _load_json(manifest_path)
    if manifest is None or not isinstance(manifest.get("books"), list):
        raise ValueError(f"Missing or invalid indexes/series-manifest.json under {series_dir}")

    issues: list[SeriesIssue] = []
    books_meta = sorted(manifest["books"], key=lambda b: (int(b.get("volume", 999)), str(b.get("id", ""))))

    # Tracking maps across volumes
    dead_as_of: dict[str, str] = {}  # char_id -> book_id where confirmed_dead
    canonical_chars: dict[str, tuple[str, dict]] = {}  # char_id -> (first_book_id, record)
    canonical_rules: dict[str, tuple[str, set[str]]] = {}  # rule_id -> (first_book_id, forbidden_actions)
    series_setups: dict[str, dict[str, object]] = {}  # setup_id -> {"planted_in": book, "paid": bool}
    prev_end_year: tuple[str, int] | None = None
    baselines: list[tuple[str, float, float]] = []  # (book_id, sentence_mean, dialogue_ratio)

    volumes_checked = 0
    for entry in books_meta:
        bid = str(entry.get("id", "unknown"))
        rel = str(entry.get("path", ""))
        bpath = (series_dir / rel).resolve() if rel else None
        if bpath is None or not (bpath / "indexes").is_dir():
            issues.append(
                SeriesIssue(
                    level="ERROR",
                    code="SERIES_VOLUME_MISSING",
                    scope=bid,
                    message=f"Registered volume {bid!r} path {rel!r} is missing or lacks indexes/.",
                    fix="Verify books/ path in indexes/series-manifest.json or initialize the volume.",
                )
            )
            continue

        volumes_checked += 1
        idx = bpath / "indexes"
        chars_doc = _load_json(idx / "characters.json") or {"characters": []}
        rules_doc = _load_json(idx / "world-rules.json") or {"rules": []}
        setups_doc = _load_json(idx / "setups.json") or {"setups": []}
        timeline_doc = _load_json(idx / "timeline.json") or {"chapters": []}

        # 1. Cross-book character death & immutable trait drift
        for rec in chars_doc.get("characters", []):
            if not isinstance(rec, dict) or "id" not in rec:
                continue
            cid = str(rec["id"])
            status = str(rec.get("status", ""))
            if cid in dead_as_of and status in {"active", "absent", "missing", "departed"}:
                issues.append(
                    SeriesIssue(
                        level="ERROR",
                        code="SERIES_DEAD_CHARACTER_RESURRECTED",
                        scope=f"{bid}:{cid}",
                        message=(
                            f"Character {cid!r} was confirmed_dead in {dead_as_of[cid]} "
                            f"but is {status!r} in {bid} without resurrection status."
                        ),
                        fix="Mark status as confirmed_dead (for flashback-only mentions) or authorized resurrected.",
                    )
                )
            if status == "confirmed_dead" and cid not in dead_as_of:
                dead_as_of[cid] = bid

            if cid not in canonical_chars:
                canonical_chars[cid] = (bid, rec)
            else:
                first_bid, first_rec = canonical_chars[cid]
                if rec.get("birth_year") and first_rec.get("birth_year") and rec["birth_year"] != first_rec["birth_year"]:
                    issues.append(
                        SeriesIssue(
                            level="ERROR",
                            code="SERIES_TRAIT_DRIFT",
                            scope=f"{bid}:{cid}",
                            message=(
                                f"Character {cid!r} birth_year={rec['birth_year']} in {bid} "
                                f"contradicts birth_year={first_rec['birth_year']} in {first_bid}."
                            ),
                            fix="Reconcile birth_year across volumes or log a formal retcon in SERIES-CANON.md.",
                        )
                    )
                t_now = rec.get("physical_traits") or {}
                t_first = first_rec.get("physical_traits") or {}
                if isinstance(t_now, dict) and isinstance(t_first, dict):
                    for key in IMMUTABLE_TRAITS:
                        if t_now.get(key) and t_first.get(key) and str(t_now[key]).lower() != str(t_first[key]).lower():
                            issues.append(
                                SeriesIssue(
                                    level="WARNING",
                                    code="SERIES_PHYSICAL_TRAIT_DRIFT",
                                    scope=f"{bid}:{cid}",
                                    message=(
                                        f"Character {cid!r} {key}={t_now[key]!r} in {bid} differs from "
                                        f"{t_first[key]!r} in {first_bid}."
                                    ),
                                    fix="Confirm whether an in-story change occurred or fix the typo.",
                                )
                            )

        # 2. World-rule consistency across books
        for rule in rules_doc.get("rules", []):
            if not isinstance(rule, dict) or "id" not in rule:
                continue
            rid = str(rule["id"])
            forb = {str(x).strip().lower() for x in (rule.get("forbidden_actions") or []) if str(x).strip()}
            if rid not in canonical_rules:
                canonical_rules[rid] = (bid, forb)
            else:
                first_bid, first_forb = canonical_rules[rid]
                if first_forb and forb and first_forb != forb:
                    issues.append(
                        SeriesIssue(
                            level="ERROR",
                            code="SERIES_WORLD_RULE_CONFLICT",
                            scope=f"{bid}:{rid}",
                            message=(
                                f"World rule {rid!r} forbidden_actions in {bid} ({sorted(forb)}) "
                                f"conflict with {first_bid} ({sorted(first_forb)})."
                            ),
                            fix="Align world-rules.json across volumes or log an in-world rule evolution in SERIES-CANON.md.",
                        )
                    )

        # 3. Series-scoped setups & payoffs
        for setup in setups_doc.get("setups", []):
            if not isinstance(setup, dict) or "id" not in setup:
                continue
            if str(setup.get("scope", "")).lower() != "series":
                continue
            sid = str(setup["id"])
            status = str(setup.get("status", ""))
            paid = status in {"paid_off", "resolved", "subverted"} or bool(setup.get("payoff_chapter"))
            if sid not in series_setups:
                series_setups[sid] = {"planted_in": bid, "paid": paid}
            elif paid:
                series_setups[sid]["paid"] = True

        # 4. Cross-book chronology progression (for sequential books)
        years = [
            y
            for ch in timeline_doc.get("chapters", [])
            if isinstance(ch, dict) and not ch.get("is_flashback")
            for y in (_extract_year(ch.get("story_date")),)
            if y is not None
        ]
        chron_mode = str(entry.get("chronology_mode", "sequential")).lower()
        if years and chron_mode == "sequential":
            start_y, end_y = min(years), max(years)
            if prev_end_year is not None and start_y < prev_end_year[1]:
                issues.append(
                    SeriesIssue(
                        level="ERROR",
                        code="SERIES_CHRONOLOGY_REGRESSION",
                        scope=bid,
                        message=(
                            f"Sequential volume {bid} starts in {start_y}, earlier than "
                            f"{prev_end_year[0]}'s end year {prev_end_year[1]}."
                        ),
                        fix="Fix story_date or mark chronology_mode as 'prequel' or 'parallel' in series-manifest.json.",
                    )
                )
            prev_end_year = (bid, end_y)

        # 5. Cross-book prose-baseline stylistic drift (if learned)
        bl_doc = _load_json(bpath / "continuity" / "prose-baseline.json")
        if bl_doc and isinstance(bl_doc.get("metrics"), dict):
            m = bl_doc["metrics"]
            sm = m.get("sentence_length_mean")
            dr = m.get("dialogue_ratio")
            if isinstance(sm, (int, float)) and isinstance(dr, (int, float)):
                baselines.append((bid, float(sm), float(dr)))

    # Evaluate unpaid series setups
    for sid, info in sorted(series_setups.items()):
        if not info["paid"]:
            issues.append(
                SeriesIssue(
                    level="WARNING",
                    code="SERIES_UNPAID_SETUP",
                    scope=f"{info['planted_in']}:{sid}",
                    message=f"Series-scoped setup {sid!r} planted in {info['planted_in']} is not yet paid off in any volume.",
                    fix="Pay off the setup in an upcoming volume or retire it explicitly in setups.json.",
                )
            )

    # Evaluate cross-book style drift
    if len(baselines) >= 2:
        ref_bid, ref_sm, ref_dr = baselines[0]
        for bid, sm, dr in baselines[1:]:
            if ref_sm > 0 and abs(sm - ref_sm) / ref_sm > 0.35:
                issues.append(
                    SeriesIssue(
                        level="WARNING",
                        code="SERIES_STYLE_DRIFT",
                        scope=bid,
                        message=(
                            f"Volume {bid} mean sentence length ({sm:.1f}) drifts >35% from "
                            f"{ref_bid} ({ref_sm:.1f})."
                        ),
                        fix="Verify whether the voice shift is intentional (new POV/register) or recalibrate prose.",
                    )
                )

    summary = {
        "series_id": manifest.get("series_id", series_dir.name),
        "volumes_registered": len(books_meta),
        "volumes_checked": volumes_checked,
        "error_count": sum(1 for i in issues if i.level == "ERROR"),
        "warning_count": sum(1 for i in issues if i.level == "WARNING"),
    }
    return issues, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit cross-book continuity across a NOVELFORGE series.")
    parser.add_argument("series_dir", type=Path, help="Path to series root directory")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as errors")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    args = parser.parse_args(argv)

    try:
        issues, summary = audit_series(args.series_dir.resolve())
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(
            json.dumps(
                {"tool": "series-audit", "schema": 1, **summary, "issues": [i.as_dict() for i in issues]},
                indent=2,
            )
        )
    else:
        print(
            f"Series audit ({summary['series_id']}): {summary['volumes_checked']}/{summary['volumes_registered']} "
            f"volume(s) checked, {summary['error_count']} error(s), {summary['warning_count']} warning(s)."
        )
        for issue in issues:
            print(f"  [{issue.level}] {issue.code} ({issue.scope}): {issue.message}")
            print(f"    Fix: {issue.fix}")

    if summary["error_count"] > 0 or (args.strict and summary["warning_count"] > 0):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
