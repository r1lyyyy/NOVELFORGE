#!/usr/bin/env python3
"""Deterministic timeline, chronology, and travel-time auditor for NOVELFORGE projects.

Checks:
  - Chapter sequence ordering vs timeline_order (unmarked backwards/forwards jumps)
  - Absolute date alignment with timeline_order
  - Impossible travel timelines using indexes/locations.json travel_times_hours matrix
  - Elapsed-hour plausibility between consecutive appearances of a character
  - Relative vs absolute chronology mode consistency

Read-only, Python 3.10+ standard library only, no network calls.
Exit codes: 0 clean, 1 errors (or warnings with --strict), 2 invalid path/usage.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


@dataclass
class Issue:
    level: str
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


def _parse_iso(val: object) -> datetime | None:
    if not isinstance(val, str) or not val.strip():
        return None
    s = val.strip().replace("Z", "")
    for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def _load_json(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _min_travel_hours(locs: dict[str, dict], src: str, dst: str) -> float | None:
    if src == dst:
        return 0.0
    s_rec = locs.get(src, {})
    d_rec = locs.get(dst, {})
    t1 = (s_rec.get("travel_times_hours") or {}).get(dst)
    t2 = (d_rec.get("travel_times_hours") or {}).get(src)
    vals = [float(v) for v in (t1, t2) if isinstance(v, (int, float))]
    return min(vals) if vals else None


def check_timeline(project_dir: Path) -> tuple[list[Issue], int]:
    issues: list[Issue] = []
    idx = project_dir / "indexes"
    tl_doc = _load_json(idx / "timeline.json")
    locs_doc = _load_json(idx / "locations.json") or {"locations": []}
    events_doc = _load_json(idx / "events.json") or {"events": []}

    if tl_doc is None:
        return [Issue("ERROR", "missing-timeline", "indexes/timeline.json", None, "Missing or invalid indexes/timeline.json", "Create valid indexes/timeline.json.")], 0

    files_checked = sum(1 for name in ("timeline.json", "locations.json", "events.json") if (idx / name).is_file())
    mode = tl_doc.get("chronology_mode", "relative")
    chapters = sorted(
        [c for c in tl_doc.get("chapters", []) if isinstance(c, dict)],
        key=lambda c: c.get("sequence_index", 0),
    )
    locs = {l["id"]: l for l in locs_doc.get("locations", []) if isinstance(l, dict) and "id" in l}

    # 1. Chapter reading-order vs timeline_order consistency
    prev_non_fb_order: float | None = None
    prev_non_fb_id: str | None = None
    seen_seqs: set[int] = set()
    dated_records: list[tuple[float, datetime, str]] = []

    for ch in chapters:
        cid = ch.get("chapter_id", "unknown")
        seq = ch.get("sequence_index")
        order = ch.get("timeline_order")
        is_fb = bool(ch.get("is_flashback", False))
        is_ff = bool(ch.get("is_flashforward", False))
        dt = _parse_iso(ch.get("date"))

        if isinstance(seq, int):
            if seq in seen_seqs:
                issues.append(Issue("ERROR", "duplicate-sequence-index", "indexes/timeline.json", None, f"{cid}: duplicate sequence_index {seq}", "Assign unique monotonic sequence_index per chapter."))
            seen_seqs.add(seq)

        if mode == "relative" and dt is not None:
            issues.append(
                Issue("WARNING", "unrequested-absolute-date", "indexes/timeline.json", None, f"{cid}: sets exact calendar date {ch.get('date')!r} while chronology_mode is 'relative'", "Keep dates relative or switch chronology_mode to 'hybrid'/'absolute' if user approved exact dates.")
            )
        if mode == "absolute" and dt is None and ch.get("canon_status", "canon") != "deliberately_ambiguous":
            issues.append(
                Issue("WARNING", "missing-absolute-date", "indexes/timeline.json", None, f"{cid}: missing date in 'absolute' chronology_mode", "Add ISO date or mark canon_status 'deliberately_ambiguous'.")
            )

        if isinstance(order, (int, float)):
            if not is_fb and not is_ff:
                if prev_non_fb_order is not None and order < prev_non_fb_order:
                    issues.append(
                        Issue(
                            "ERROR",
                            "chronology-reversal",
                            "indexes/timeline.json",
                            None,
                            f"{cid} (timeline_order {order}) goes backwards after {prev_non_fb_id} ({prev_non_fb_order}) without is_flashback=true",
                            "Set is_flashback=true if intentional nonlinear jump, or fix timeline_order.",
                        )
                    )
                prev_non_fb_order = order
                prev_non_fb_id = cid
            if dt is not None:
                dated_records.append((float(order), dt, cid))

    # 2. Check date monotonicity across timeline_order (chapters + events)
    for ev in events_doc.get("events", []):
        if not isinstance(ev, dict):
            continue
        dt = _parse_iso(ev.get("date"))
        ord_val = ev.get("timeline_order")
        if dt is not None and isinstance(ord_val, (int, float)):
            dated_records.append((float(ord_val), dt, ev.get("id", "evt")))

    dated_records.sort(key=lambda r: r[0])
    for i in range(1, len(dated_records)):
        ord_prev, dt_prev, id_prev = dated_records[i - 1]
        ord_curr, dt_curr, id_curr = dated_records[i]
        if ord_curr > ord_prev and dt_curr < dt_prev:
            issues.append(
                Issue(
                    "ERROR",
                    "date-order-contradiction",
                    "indexes/timeline.json",
                    None,
                    f"{id_curr} (order {ord_curr}, date {dt_curr.isoformat()}) has an earlier calendar date than {id_prev} (order {ord_prev}, date {dt_prev.isoformat()})",
                    "Reconcile calendar dates or timeline_order values.",
                )
            )

    # 3. Character travel-time feasibility across chronological timeline_order
    # Build per-character sightings sorted by timeline_order: (order, dt, elapsed_from_prev_ch, loc, source_id)
    sightings: dict[str, list[tuple[float, datetime | None, float | None, str, str]]] = {}
    for ch in chapters:
        order = ch.get("timeline_order")
        loc = ch.get("primary_location")
        if not isinstance(order, (int, float)) or not loc:
            continue
        dt = _parse_iso(ch.get("date"))
        elapsed = ch.get("elapsed_hours_from_prev")
        elapsed_f = float(elapsed) if isinstance(elapsed, (int, float)) else None
        for cid in ch.get("present_characters", []) or []:
            sightings.setdefault(cid, []).append((float(order), dt, elapsed_f, loc, ch.get("chapter_id", "ch")))

    for ev in events_doc.get("events", []):
        if not isinstance(ev, dict):
            continue
        order = ev.get("timeline_order")
        loc = ev.get("location")
        if not isinstance(order, (int, float)) or not loc:
            continue
        dt = _parse_iso(ev.get("date"))
        for cid in ev.get("participants", []) or []:
            sightings.setdefault(cid, []).append((float(order), dt, None, loc, ev.get("id", "evt")))

    for cid, pts in sorted(sightings.items()):
        pts.sort(key=lambda x: x[0])
        for i in range(1, len(pts)):
            o1, dt1, _, loc1, src1 = pts[i - 1]
            o2, dt2, el2, loc2, src2 = pts[i]
            if loc1 == loc2:
                continue
            min_hrs = _min_travel_hours(locs, loc1, loc2)
            if min_hrs is None:
                continue
            avail_hrs: float | None = None
            if dt1 is not None and dt2 is not None:
                avail_hrs = (dt2 - dt1).total_seconds() / 3600.0
            elif el2 is not None and o2 > o1:
                avail_hrs = el2
            if avail_hrs is not None and avail_hrs < min_hrs:
                issues.append(
                    Issue(
                        "ERROR",
                        "impossible-travel-time",
                        "indexes/timeline.json",
                        None,
                        f"{cid} moves from {loc1} ({src1}) to {loc2} ({src2}) in {avail_hrs:.1f}h, but minimum travel time is {min_hrs:.1f}h",
                        f"Increase elapsed time between {src1} and {src2}, adjust transport/location, or fix character presence.",
                    )
                )

    return issues, files_checked


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit NOVELFORGE timeline chronology and travel-time feasibility.")
    parser.add_argument("target", type=Path, help="Path to novel project directory")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    parser.add_argument("--max-issues", type=int, default=0, help="Limit reported issues (0 = unlimited)")
    args = parser.parse_args(argv)

    root = args.target.resolve()
    if not root.is_dir() or not (root / "indexes").is_dir():
        print(f"ERROR: {root} does not contain a NOVELFORGE indexes/ directory.", file=sys.stderr)
        return 2

    issues, files_checked = check_timeline(root)
    errors = [i for i in issues if i.level == "ERROR"]
    warnings = [i for i in issues if i.level == "WARNING"]
    ordered = errors + warnings
    limit = args.max_issues if args.max_issues > 0 else len(ordered)
    shown = ordered[:limit]
    truncated = len(ordered) > limit

    if args.json:
        print(
            json.dumps(
                {
                    "tool": "timeline-check",
                    "schema": 1,
                    "root": str(root),
                    "files_checked": files_checked,
                    "error_count": len(errors),
                    "warning_count": len(warnings),
                    "errors": [i.as_dict() for i in shown if i.level == "ERROR"],
                    "warnings": [i.as_dict() for i in shown if i.level == "WARNING"],
                    "truncated": truncated,
                },
                indent=2,
            )
        )
    else:
        for i in shown:
            print(f"{i.level} {i.file}: [{i.code}] {i.message}")
            print(f"  fix: {i.fix}")
        if truncated:
            print(f"... truncated ({len(ordered) - len(shown)} more issue(s))")
        print(f"Summary: {files_checked} timeline/index files checked, {len(errors)} error(s), {len(warnings)} warning(s).")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
