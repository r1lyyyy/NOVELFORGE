#!/usr/bin/env python3
"""Outline-to-manuscript progress, POV balance, and drift reporter for NOVELFORGE.

Compares planned chapters in outlines/chapters.json (or indexes/timeline.json) against
drafted files in manuscript/chapters/*.md to report:
  - Planned vs drafted vs missing vs unplanned chapters
  - Total & per-chapter word counts and progress toward --target-words (or PROJECT.md target)
  - POV character distribution across drafted chapters
  - Drift warnings when drafted chapters are missing from the outline/timeline index

Read-only, Python 3.10+ standard library only, no network calls.
Exit codes: 0 clean, 1 drift/errors under --strict (or missing required files), 2 invalid project.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

WORD_RE = re.compile(r"\b[A-Za-z0-9']+\b")


def _strip_frontmatter(text: str) -> tuple[str, dict[str, str]]:
    lines = text.splitlines()
    meta: dict[str, str] = {}
    if lines and lines[0].strip() == "---":
        end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), None)
        if end is not None:
            for line in lines[1:end]:
                m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
                if m:
                    meta[m.group(1)] = m.group(2).strip().strip("\"'")
            return "\n".join(lines[end + 1 :]), meta
    return text, meta


def _load_json(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def analyze_outline_sync(project_dir: Path, target_words: int | None = None) -> dict[str, object]:
    if not (project_dir / "PROJECT.md").is_file() and not (project_dir / "indexes").is_dir():
        raise ValueError(f"Not a NOVELFORGE project directory: {project_dir}")

    # Determine target word count from CLI or PROJECT.md frontmatter
    if target_words is None and (project_dir / "PROJECT.md").is_file():
        _, pmeta = _strip_frontmatter((project_dir / "PROJECT.md").read_text(encoding="utf-8", errors="replace"))
        raw_t = pmeta.get("target_words", "")
        if raw_t.isdigit():
            target_words = int(raw_t)

    # Planned chapters from outlines/chapters.json (preferred) or indexes/timeline.json
    outline_doc = _load_json(project_dir / "outlines" / "chapters.json")
    timeline_doc = _load_json(project_dir / "indexes" / "timeline.json")
    source_name = "outlines/chapters.json" if outline_doc else "indexes/timeline.json"
    planned_raw = (outline_doc or timeline_doc or {}).get("chapters", [])
    planned_ids: list[str] = []
    planned_files: set[str] = set()
    for ch in planned_raw:
        if not isinstance(ch, dict):
            continue
        cid = str(ch.get("id") or ch.get("chapter_id") or "")
        cfile = str(ch.get("file") or "")
        if cid:
            planned_ids.append(cid)
        if cfile:
            planned_files.add(Path(cfile).name)

    # Drafted chapters on disk
    ch_dir = project_dir / "manuscript" / "chapters"
    draft_files = sorted(ch_dir.glob("*.md")) if ch_dir.is_dir() else []
    drafted: list[dict[str, object]] = []
    pov_counts: Counter[str] = Counter()
    total_words = 0
    draft_stems: set[str] = set()
    draft_names: set[str] = set()

    for path in draft_files:
        body, meta = _strip_frontmatter(path.read_text(encoding="utf-8", errors="replace"))
        words = len(WORD_RE.findall(body))
        total_words += words
        pov = meta.get("pov_character") or meta.get("pov") or "unspecified"
        pov_counts[pov] += 1
        cid = meta.get("id") or path.stem
        draft_stems.add(cid)
        draft_stems.add(path.stem)
        draft_names.add(path.name)
        drafted.append(
            {
                "id": cid,
                "file": path.name,
                "words": words,
                "pov": pov,
                "status": meta.get("canon_status", "canon"),
            }
        )

    missing_from_disk = [
        cid for cid in planned_ids if cid not in draft_stems and f"{cid}.md" not in draft_names
    ]
    unplanned_on_disk = [
        d["file"]
        for d in drafted
        if planned_ids and d["id"] not in planned_ids and d["file"] not in planned_files
    ]

    warnings: list[str] = []
    if unplanned_on_disk:
        warnings.append(
            f"Drafted chapter(s) missing from {source_name}: {', '.join(str(x) for x in unplanned_on_disk)}"
        )
    if missing_from_disk and drafted:
        warnings.append(
            f"Planned chapter(s) not yet drafted on disk: {', '.join(missing_from_disk)}"
        )

    progress_pct = round((total_words / target_words) * 100, 1) if target_words and target_words > 0 else None
    return {
        "tool": "outline-sync",
        "schema": 1,
        "plan_source": source_name,
        "planned_count": len(planned_ids),
        "drafted_count": len(drafted),
        "total_words": total_words,
        "target_words": target_words,
        "progress_pct": progress_pct,
        "pov_distribution": dict(pov_counts),
        "missing_from_disk": missing_from_disk,
        "unplanned_on_disk": unplanned_on_disk,
        "warnings": warnings,
        "chapters": drafted,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report outline-to-manuscript sync, word progress, and POV balance.")
    parser.add_argument("project_dir", type=Path, help="Path to NOVELFORGE novel project")
    parser.add_argument("--target-words", type=int, default=None, help="Override target manuscript word count")
    parser.add_argument("--strict", action="store_true", help="Exit 1 when outline/manuscript drift warnings exist")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    args = parser.parse_args(argv)

    try:
        report = analyze_outline_sync(args.project_dir.resolve(), target_words=args.target_words)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        pct = f" ({report['progress_pct']}% of {report['target_words']:,})" if report["progress_pct"] is not None else ""
        print(
            f"Outline sync ({report['plan_source']}): {report['drafted_count']} drafted / "
            f"{report['planned_count']} planned, {report['total_words']:,} words{pct}."
        )
        if report["pov_distribution"]:
            pov_str = ", ".join(f"{k}={v}" for k, v in sorted(report["pov_distribution"].items()))
            print(f"  POV balance: {pov_str}")
        for w in report["warnings"]:
            print(f"  [WARNING] {w}")

    if args.strict and report["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
