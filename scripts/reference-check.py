#!/usr/bin/env python3
"""Check local Markdown links and entity cross-references in NOVELFORGE repo or a novel project.

Read-only, Python 3.10+ standard library only, no network calls.
Exit codes: 0 clean, 1 errors (or warnings with --strict), 2 invalid path.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
ENTITY_ID_RE = re.compile(r"\b(?:char|rel|plot|evt|loc|org|rule|sec|setup)-[a-z0-9]+(?:-[a-z0-9]+)*\b")
EXCLUDED_DIRS = frozenset({".git", "__pycache__", ".venv", "venv", "node_modules", ".tmp"})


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


def _strip_fences(text: str) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    fence: str | None = None
    for idx, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        marker = "```" if stripped.startswith("```") else "~~~" if stripped.startswith("~~~") else None
        if marker:
            fence = None if fence == marker else marker if fence is None else fence
            continue
        if fence is None:
            out.append((idx, line))
    return out


def _local_target(raw: str) -> str | None:
    t = raw.strip().strip("<>").split("#", 1)[0].split("?", 1)[0]
    if not t or t.startswith(("http://", "https://", "mailto:", "#")):
        return None
    if "/" not in t and not t.startswith(".") and Path(t).suffix == "":
        return None
    return t


def _collect_project_ids(root: Path) -> set[str]:
    known: set[str] = set()
    idx_dir = root / "indexes"
    if not idx_dir.is_dir():
        return known
    mapping = {
        "characters.json": ("characters", "id"),
        "relationships.json": ("relationships", "id"),
        "plotlines.json": ("plotlines", "id"),
        "events.json": ("events", "id"),
        "locations.json": ("locations", "id"),
        "timeline.json": ("chapters", "chapter_id"),
        "knowledge.json": ("facts", "id"),
        "setups.json": ("setups", "id"),
        "world-rules.json": ("rules", "id"),
    }
    for fname, (key, id_field) in mapping.items():
        p = idx_dir / fname
        if not p.is_file():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for item in data.get(key, []):
            if isinstance(item, dict) and isinstance(item.get(id_field), str):
                known.add(item[id_field])
    return known


def check_references(root: Path) -> tuple[list[Issue], int]:
    issues: list[Issue] = []
    is_novel_project = (root / "indexes").is_dir() and (root / "PROJECT.md").is_file()
    known_ids = _collect_project_ids(root) if is_novel_project else set()
    files_checked = 0

    for md in sorted(root.rglob("*.md")):
        rel_parts = md.relative_to(root).parts
        if any(p in EXCLUDED_DIRS for p in rel_parts):
            continue
        if not is_novel_project and rel_parts[0] in ("templates", "tests"):
            continue
        files_checked += 1
        rel = md.relative_to(root).as_posix()
        text = md.read_text(encoding="utf-8")
        for line_no, line in _strip_fences(text):
            cleaned = re.sub(r"`[^`]*`", "", line)
            for target in MD_LINK_RE.findall(cleaned):
                link = _local_target(target)
                if link is None:
                    continue
                resolved = (md.parent / link).resolve()
                if not resolved.exists():
                    issues.append(
                        Issue("ERROR", "broken-link", rel, line_no, f"Local link does not resolve: {target!r}", f"Fix or remove broken link {target!r} in {rel}.")
                    )
            if is_novel_project and known_ids:
                for eid in ENTITY_ID_RE.findall(line):
                    if eid.startswith("org-"):
                        continue  # optional org records may live only in world/organisations/
                    if eid not in known_ids:
                        issues.append(
                            Issue("WARNING", "unindexed-entity-ref", rel, line_no, f"Entity ID {eid!r} referenced in {rel} is not in indexes/*.json", f"Register {eid} in the corresponding indexes/*.json file or fix typo.")
                        )
    return issues, files_checked


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check Markdown links and entity cross-references.")
    parser.add_argument("target", type=Path, nargs="?", default=Path(__file__).resolve().parent.parent, help="Repository or novel project root")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    parser.add_argument("--max-issues", type=int, default=0, help="Limit reported issues")
    args = parser.parse_args(argv)

    root = args.target.resolve()
    if not root.is_dir():
        print(f"ERROR: target directory does not exist: {root}", file=sys.stderr)
        return 2

    issues, files_checked = check_references(root)
    errors = [i for i in issues if i.level == "ERROR"]
    warnings = [i for i in issues if i.level == "WARNING"]
    ordered = errors + warnings
    limit = args.max_issues if args.max_issues > 0 else len(ordered)
    shown = ordered[:limit]

    if args.json:
        print(
            json.dumps(
                {
                    "tool": "reference-check",
                    "schema": 1,
                    "root": str(root),
                    "files_checked": files_checked,
                    "error_count": len(errors),
                    "warning_count": len(warnings),
                    "errors": [i.as_dict() for i in shown if i.level == "ERROR"],
                    "warnings": [i.as_dict() for i in shown if i.level == "WARNING"],
                    "truncated": len(ordered) > limit,
                },
                indent=2,
            )
        )
    else:
        for i in shown:
            loc = f"{i.file}:{i.line}" if i.line else i.file
            print(f"{i.level} {loc}: [{i.code}] {i.message}")
            print(f"  fix: {i.fix}")
        print(f"Summary: {files_checked} Markdown file(s) checked, {len(errors)} error(s), {len(warnings)} warning(s).")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
