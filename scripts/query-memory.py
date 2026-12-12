#!/usr/bin/env python3
"""Deterministic query interface over NOVELFORGE project memory indexes.

Answers common questions directly from the 9 JSON indexes without pulling an
entire novel directory into an agent's context window or a human's terminal:
  - who-knows <query>        who knows/suspects a fact, and since which order
  - unresolved-setups        setups planted but never paid off
  - open-plotlines           plotlines that never reached a terminal status
  - events [--chapter|--character|--location]   chronological event lookup
  - character <id>           one character's canonical state
  - where-is <id>            current location and latest on-page chapter
  - who-was-with <id>        co-present characters across timeline chapters
  - last-seen [--since N]    every character's last on-page chapter
  - timeline [--chapter N]   chronology listing
  - relationships <id>       a character's relationship records
  - rules                    world rules and their statuses
  - locations                places and travel-time edges
  - search <text>            full-text search across every index

Read-only, Python 3.10+ standard library only, no network calls.
Exit codes: 0 query succeeded, 2 invalid project or usage.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

WORD_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9-]+)*")
STOPWORDS = frozenset(
    {"the", "and", "for", "with", "that", "this", "from", "who", "what", "when", "does",
     "did", "know", "about", "into", "there", "their", "they", "them", "her", "his", "she",
     "him", "not", "was", "were", "has", "have", "had", "any", "all", "out", "off", "you"}
)
INDEX_KEYS = {
    "characters": "characters",
    "knowledge": "facts",
    "setups": "setups",
    "plotlines": "plotlines",
    "events": "events",
    "timeline": "chapters",
    "locations": "locations",
    "relationships": "relationships",
    "world-rules": "rules",
}


def _load_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def _records(doc: dict, key: str) -> list[dict]:
    items = doc.get(key, [])
    return [x for x in items if isinstance(x, dict)] if isinstance(items, list) else []


def load_project(project_dir: Path) -> dict[str, list[dict]]:
    """Load every index as a flat record list, keyed by short name."""
    idx_dir = project_dir / "indexes"
    out: dict[str, list[dict]] = {}
    for name, key in INDEX_KEYS.items():
        doc = _load_json(idx_dir / f"{name}.json")
        out[name] = _records(doc, key)
    return out


def _tokens(text: str) -> set[str]:
    return {w for w in WORD_RE.findall(str(text).lower()) if len(w) >= 3 and w not in STOPWORDS}


def _fact_text(fact: dict) -> str:
    parts = [str(fact.get("id", "")), str(fact.get("summary", "")), str(fact.get("title", ""))]
    return " ".join(parts)


def _order(value: object) -> int | None:
    try:
        return int(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None


def _fmt_order(value: object) -> str:
    o = _order(value)
    return str(o) if o is not None else "-"


def cmd_who_knows(db: dict[str, list[dict]], query: str, by_order: int | None, character: str | None) -> dict:
    """Match facts by free-text query; report each character's epistemic state."""
    q_tokens = _tokens(query)
    results: list[dict] = []
    for fact in db["knowledge"]:
        fact_tokens = _tokens(_fact_text(fact))
        if not q_tokens or not (q_tokens & fact_tokens):
            continue
        states = fact.get("character_states") or {}
        if not isinstance(states, dict):
            continue
        readers: list[dict] = []
        for cid, st in states.items():
            if character and cid != character:
                continue
            learned = _order((st or {}).get("learned_at_order"))
            if by_order is not None:
                known_now = learned is not None and learned <= by_order
                if not known_now:
                    continue
            readers.append(
                {
                    "character": cid,
                    "state": (st or {}).get("state", "unknown"),
                    "learned_at_order": learned,
                    "learned_source": (st or {}).get("learned_source"),
                }
            )
        results.append(
            {
                "fact": fact.get("id"),
                "summary": fact.get("summary"),
                "truth_status": fact.get("truth_status"),
                "canon_status": fact.get("canon_status"),
                "readers": sorted(readers, key=lambda r: (-(r["learned_at_order"] or 0), r["character"])),
            }
        )
    return {"query": {"text": query, "by_order": by_order, "character": character}, "results": results}


def cmd_unresolved_setups(db: dict[str, list[dict]]) -> dict:
    unpaid = [
        {
            "setup": s.get("id"),
            "description": s.get("description"),
            "status": s.get("status"),
            "planted_chapter": s.get("planted_chapter"),
            "planted_order": s.get("planted_order"),
            "payoff_order": s.get("payoff_order"),
            "canon_status": s.get("canon_status"),
        }
        for s in db["setups"]
        if str(s.get("status", "")) not in ("paid_off", "abandoned", "cut")
    ]
    return {"unresolved_setups": unpaid, "count": len(unpaid)}


def cmd_open_plotlines(db: dict[str, list[dict]]) -> dict:
    openers = [
        {
            "plotline": p.get("id"),
            "title": p.get("title"),
            "kind": p.get("kind"),
            "status": p.get("status"),
            "canon_status": p.get("canon_status"),
            "file": p.get("file"),
        }
        for p in db["plotlines"]
        if str(p.get("status", "")) not in ("resolved", "abandoned", "merged")
    ]
    return {"open_plotlines": openers, "count": len(openers)}


def cmd_events(db: dict[str, list[dict]], chapter: str | None, character: str | None, location: str | None) -> dict:
    chapter_orders = {
        str(ch.get("chapter_id")): _order(ch.get("timeline_order"))
        for ch in db["timeline"]
        if isinstance(ch, dict)
    }
    events = []
    for e in db["events"]:
        if chapter:
            order = chapter_orders.get(chapter)
            event_order = _order(e.get("timeline_order"))
            if not (order is not None and event_order == order) and not e.get("chapter_id") == chapter and not e.get("chapter") == chapter:
                continue
        if character and character not in (e.get("participants") or []):
            continue
        if location and e.get("location") != location:
            continue
        events.append(
            {
                "event": e.get("id"),
                "title": e.get("title"),
                "timeline_order": e.get("timeline_order"),
                "chapter": e.get("chapter_id") or e.get("chapter") or chapter,
                "location": e.get("location"),
                "participants": e.get("participants") or [],
                "canon_status": e.get("canon_status"),
            }
        )
    events.sort(key=lambda e: _order(e["timeline_order"]) or 0)
    return {"events": events, "count": len(events)}


def cmd_character(db: dict[str, list[dict]], char_id: str) -> dict:
    for c in db["characters"]:
        if c.get("id") == char_id:
            return {"character": c}
    return {"character": None, "error": f"unknown character id: {char_id}"}


def cmd_where_is(db: dict[str, list[dict]], char_id: str) -> dict:
    chapters = [ch for ch in db["timeline"] if isinstance(ch, dict)]
    appearances = [ch for ch in chapters if char_id in (ch.get("present_characters") or [])]
    last = appearances[-1] if appearances else None
    fallback = next((c for c in db["characters"] if c.get("id") == char_id), None)
    loc = (last or {}).get("primary_location") or (fallback or {}).get("current_location")
    loc_name = next((l.get("name") for l in db["locations"] if l.get("id") == loc), loc)
    return {
        "character": char_id,
        "current_location": loc,
        "location_name": loc_name,
        "last_chapter": (last or {}).get("chapter_id"),
        "last_timeline_order": (last or {}).get("timeline_order"),
        "appearances": len(appearances),
    }


def cmd_who_was_with(db: dict[str, list[dict]], char_id: str) -> dict:
    chapters = [ch for ch in db["timeline"] if isinstance(ch, dict)]
    costars: dict[str, list[str]] = {}
    for ch in chapters:
        if char_id in (ch.get("present_characters") or []):
            for other in ch.get("present_characters") or []:
                if other != char_id:
                    costars.setdefault(other, []).append(str(ch.get("chapter_id")))
    return {
        "character": char_id,
        "co_present": [
            {"character": cid, "chapters": sorted(chapters_list)}
            for cid, chapters_list in sorted(costars.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        ],
    }


def cmd_last_seen(db: dict[str, list[dict]], since: int | None) -> dict:
    chapters = [ch for ch in db["timeline"] if isinstance(ch, dict)]
    max_order = max((_order(ch.get("timeline_order")) or 0 for ch in chapters), default=0)
    rows: list[dict] = []
    for c in db["characters"]:
        cid = c.get("id")
        apps = [ch for ch in chapters if cid in (ch.get("present_characters") or [])]
        last = apps[-1] if apps else None
        last_order = _order((last or {}).get("timeline_order"))
        gap = (max_order - last_order) if last_order is not None else None
        if since is not None and (gap is None or gap < since):
            continue
        rows.append(
            {
                "character": cid,
                "status": c.get("status"),
                "last_chapter": (last or {}).get("chapter_id") or c.get("last_appearance_chapter"),
                "last_timeline_order": last_order,
                "chapters_since_last": gap,
            }
        )
    rows.sort(key=lambda r: (-(r["chapters_since_last"] or 0), str(r["character"])))
    return {"max_timeline_order": max_order, "characters": rows, "count": len(rows)}


def cmd_timeline(db: dict[str, list[dict]], chapter: str | None) -> dict:
    chapters = [ch for ch in db["timeline"] if isinstance(ch, dict)]
    if chapter:
        chapters = [ch for ch in chapters if str(ch.get("chapter_id")) == chapter]
    rows = sorted(chapters, key=lambda ch: _order(ch.get("timeline_order")) or 0)
    return {
        "chapters": [
            {
                "chapter_id": ch.get("chapter_id"),
                "timeline_order": ch.get("timeline_order"),
                "date": ch.get("date"),
                "relative_time": ch.get("relative_time"),
                "primary_location": ch.get("primary_location"),
                "present_characters": ch.get("present_characters") or [],
            }
            for ch in rows
        ],
        "count": len(rows),
    }


def cmd_relationships(db: dict[str, list[dict]], char_id: str) -> dict:
    rels = [r for r in db["relationships"] if char_id in (r.get("participants") or [])]
    return {
        "character": char_id,
        "relationships": [
            {
                "relationship": r.get("id"),
                "participants": r.get("participants") or [],
                "type": r.get("type"),
                "current_status": r.get("current_status"),
                "canon_status": r.get("canon_status"),
                "file": r.get("file"),
            }
            for r in rels
        ],
        "count": len(rels),
    }


def cmd_rules(db: dict[str, list[dict]]) -> dict:
    return {
        "rules": [
            {"rule": r.get("id"), "name": r.get("name"), "summary": r.get("summary") or r.get("name") or r.get("description"),
             "domain": r.get("domain"), "status": r.get("status"), "canon_status": r.get("canon_status"),
             "forbidden_actions": r.get("forbidden_actions") or []}
            for r in db["world-rules"]
        ],
        "count": len(db["world-rules"]),
    }


def cmd_locations(db: dict[str, list[dict]]) -> dict:
    return {
        "locations": [
            {"location": l.get("id"), "name": l.get("name"), "type": l.get("type"), "travel_times_hours": l.get("travel_times_hours") or {}}
            for l in db["locations"]
        ],
        "count": len(db["locations"]),
    }


def cmd_search(db: dict[str, list[dict]], text: str) -> dict:
    needle = str(text).lower()
    hits: list[dict] = []
    names = {"characters": "character", "knowledge": "fact", "setups": "setup", "plotlines": "plotline",
             "events": "event", "timeline": "chapter", "locations": "location",
             "relationships": "relationship", "world-rules": "rule"}
    for kind, records in db.items():
        for rec in records:
            if needle in json.dumps(rec, ensure_ascii=False).lower():
                hits.append({"index": names.get(kind, kind), "id": rec.get("id"), "record": rec})
    return {"query": text, "hits": hits, "count": len(hits)}


HANDLERS = {
    "who-knows": cmd_who_knows,
    "unresolved-setups": cmd_unresolved_setups,
    "open-plotlines": cmd_open_plotlines,
    "events": cmd_events,
    "character": cmd_character,
    "where-is": cmd_where_is,
    "who-was-with": cmd_who_was_with,
    "last-seen": cmd_last_seen,
    "timeline": cmd_timeline,
    "relationships": cmd_relationships,
    "rules": cmd_rules,
    "locations": cmd_locations,
    "search": cmd_search,
}


def _print_table(payload: dict) -> None:
    for key in ("results", "unresolved_setups", "open_plotlines", "events", "relationships", "rules",
                "locations", "co_present", "chapters", "characters", "hits"):
        if key not in payload or not isinstance(payload[key], list):
            continue
        rows = payload[key]
        print(f"{key}: {len(rows)} entr{'y' if len(rows) == 1 else 'ies'}")
        for row in rows:
            if not isinstance(row, dict):
                print(f"  {row}")
                continue
            head = row.get("fact") or row.get("setup") or row.get("plotline") or row.get("event") \
                or row.get("relationship") or row.get("rule") or row.get("location") \
                or row.get("chapter_id") or row.get("character") or row.get("id") or "-"
            detail = row.get("summary") or row.get("description") or row.get("title") or row.get("name") \
                or row.get("state") or row.get("status") or ""
            if row.get("chapters") and not detail:
                detail = "chapters: " + ", ".join(row["chapters"])
            if row.get("date") and not detail:
                detail = f'{row["date"]} @ {row.get("primary_location")}'
            print(f"  {head}  {detail}")
            if key == "results":
                for reader in row.get("readers", []):
                    print(f"      {reader['character']}: {reader['state']} (learned at {_fmt_order(reader['learned_at_order'])})")
        return
    if "current_location" in payload:
        print(f"{payload['character']}: at {payload.get('location_name') or payload.get('current_location')} "
              f"(last seen {payload.get('last_chapter')}, order {_fmt_order(payload.get('last_timeline_order'))})")
        return
    if isinstance(payload.get("character"), dict):
        c = payload["character"]
        print(f"{c.get('id')}  {c.get('name')}  status={c.get('status')}  birth_year={c.get('birth_year')}")
        return
    print(json.dumps(payload, indent=2, ensure_ascii=False))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="query-memory",
        description="Query NOVELFORGE project memory indexes deterministically.",
    )
    parser.add_argument("target", type=Path, help="Path to novel project directory")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("who-knows", help="Who knows or suspects a fact")
    p.add_argument("query", help="Free-text fact description or keywords")
    p.add_argument("--by-order", type=int, default=None, help="Only states learned at or before this timeline order")
    p.add_argument("--character", default=None, help="Restrict to one character id")

    sub.add_parser("unresolved-setups", help="Setups never paid off")
    sub.add_parser("open-plotlines", help="Plotlines not yet resolved")
    sub.add_parser("rules", help="World rules")
    sub.add_parser("locations", help="Locations and travel times")

    p = sub.add_parser("events", help="Events by chapter, character, or location")
    p.add_argument("--chapter", default=None)
    p.add_argument("--character", default=None)
    p.add_argument("--location", default=None)

    for name, helptext in (
        ("character", "Character state by id"),
        ("where-is", "Character location and last chapter"),
        ("who-was-with", "Co-present characters"),
        ("relationships", "Relationship records for a character"),
    ):
        p = sub.add_parser(name, help=helptext)
        p.add_argument("id", help="Character id (e.g. char-elena-maris)")

    p = sub.add_parser("last-seen", help="Last on-page chapter per character")
    p.add_argument("--since", type=int, default=None, help="Only characters absent this many orders or more")

    p = sub.add_parser("timeline", help="Chronology listing")
    p.add_argument("--chapter", default=None, help="Restrict to one chapter id")

    p = sub.add_parser("search", help="Full-text search across all indexes")
    p.add_argument("text", help="Text to search for")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = args.target.resolve()
    if not root.is_dir() or not (root / "indexes").is_dir():
        print(f"ERROR: {root} does not contain a NOVELFORGE indexes/ directory.", file=sys.stderr)
        return 2

    db = load_project(root)
    handler = HANDLERS[args.command]

    if args.command == "who-knows":
        payload = handler(db, args.query, args.by_order, args.character)
    elif args.command == "events":
        payload = handler(db, args.chapter, args.character, args.location)
    elif args.command in ("character", "where-is", "who-was-with", "relationships"):
        payload = handler(db, args.id)
    elif args.command == "last-seen":
        payload = handler(db, args.since)
    elif args.command == "timeline":
        payload = handler(db, args.chapter)
    elif args.command == "search":
        payload = handler(db, args.text)
    else:
        payload = handler(db)

    report = {"tool": "query-memory", "schema": 1, "project": str(root), "command": args.command, **payload}
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        _print_table(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())