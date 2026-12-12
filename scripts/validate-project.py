#!/usr/bin/env python3
"""Validate a NOVELFORGE novel project directory, JSON indexes, enums, and file links.

Read-only, Python 3.10+ standard library only, no network calls.
Exit codes: 0 clean, 1 errors (or warnings with --strict), 2 invalid path/usage.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ID_RE = re.compile(r"^[a-z]+-[a-z0-9]+(?:-[a-z0-9]+)*$")

CHARACTER_STATUSES = frozenset(
    {
        "planned",
        "unintroduced",
        "introduced",
        "active",
        "missing",
        "absent",
        "captured",
        "injured",
        "presumed_dead",
        "confirmed_dead",
        "resurrected",
        "retired",
        "departed",
        "unknown",
    }
)
PLOTLINE_STATUSES = frozenset(
    {
        "proposed",
        "planned",
        "introduced",
        "active",
        "developing",
        "intersecting",
        "complicated",
        "suspended",
        "dormant",
        "resolved",
        "abandoned",
        "reopened",
    }
)
CANON_STATUSES = frozenset(
    {
        "canon",
        "tentative_canon",
        "proposed",
        "retconned",
        "superseded",
        "unknown",
        "deliberately_ambiguous",
    }
)
KNOWLEDGE_STATES = frozenset({"knows", "suspects", "mistaken", "unaware", "concealing"})
SETUP_STATUSES = frozenset({"planted", "reinforced", "paid_off", "subverted", "abandoned"})

ACTIVE_CHAR_STATUSES = frozenset({"planned", "unintroduced", "introduced", "active", "injured", "resurrected"})
ABSENT_CHAR_STATUSES = frozenset({"missing", "absent", "captured", "presumed_dead", "retired", "departed", "unknown"})

REQUIRED_TOP_FILES = ("PROJECT.md", "CREATIVE-BRIEF.md", "CANON.md", "STYLE-GUIDE.md", "STORY-BIBLE.md")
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
INDEX_SPECS = {
    "characters.json": ("characters", "char-", ("id", "name", "status", "canon_status", "file")),
    "relationships.json": ("relationships", "rel-", ("id", "participants", "type", "current_status", "canon_status", "file")),
    "plotlines.json": ("plotlines", "plot-", ("id", "title", "kind", "status", "canon_status", "file")),
    "events.json": ("events", "evt-", ("id", "title", "timeline_order", "canon_status", "file")),
    "locations.json": ("locations", "loc-", ("id", "name", "type", "canon_status", "file")),
    "timeline.json": ("chapters", "ch-", ("chapter_id", "sequence_index", "timeline_order")),
    "knowledge.json": ("facts", "sec-", ("id", "summary", "truth_status", "canon_status", "character_states")),
    "setups.json": ("setups", "setup-", ("id", "description", "status", "canon_status")),
    "world-rules.json": ("rules", "rule-", ("id", "name", "domain", "canon_status", "file")),
}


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


def validate_project(project_dir: Path) -> tuple[list[Issue], int]:
    issues: list[Issue] = []
    files_checked = 0

    for fname in REQUIRED_TOP_FILES:
        fpath = project_dir / fname
        files_checked += 1
        if not fpath.is_file():
            issues.append(
                Issue("ERROR", "missing-core-file", fname, None, f"Missing required project file {fname}", f"Create {fname} from templates/novel-project/{fname}")
            )

    for rel_dir in REQUIRED_DIRS:
        if not (project_dir / rel_dir).is_dir():
            issues.append(
                Issue("WARNING", "missing-dir", rel_dir, None, f"Missing recommended directory {rel_dir}/", f"Create directory {rel_dir}/")
            )

    indexes_dir = project_dir / "indexes"
    for idx_name, (list_key, prefix, req_fields) in INDEX_SPECS.items():
        idx_path = indexes_dir / idx_name
        rel_idx = f"indexes/{idx_name}"
        files_checked += 1
        if not idx_path.is_file():
            issues.append(
                Issue("ERROR", "missing-index", rel_idx, None, f"Missing required index file {rel_idx}", f"Create {rel_idx} using templates/novel-project/indexes/{idx_name}")
            )
            continue
        try:
            data = json.loads(idx_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            issues.append(Issue("ERROR", "invalid-json", rel_idx, None, f"Malformed JSON: {exc}", f"Fix JSON syntax in {rel_idx}"))
            continue

        if "schema_version" not in data:
            issues.append(Issue("WARNING", "missing-schema-version", rel_idx, None, "Missing 'schema_version'", 'Add "schema_version": "1.0.0"'))
        items = data.get(list_key)
        if not isinstance(items, list):
            issues.append(Issue("ERROR", "bad-root-list", rel_idx, None, f"Root key {list_key!r} must be a JSON list", f"Set {list_key!r} to a list of records"))
            continue

        seen_ids: set[str] = set()
        id_key = "chapter_id" if idx_name == "timeline.json" else "id"
        for i, item in enumerate(items):
            if not isinstance(item, dict):
                issues.append(Issue("ERROR", "bad-record", rel_idx, None, f"Item #{i} is not an object", "Replace with a JSON object"))
                continue
            for rf in req_fields:
                if rf not in item:
                    issues.append(
                        Issue("ERROR", "missing-field", rel_idx, None, f"Item #{i} ({item.get(id_key, '?')}) missing required field {rf!r}", f"Add {rf!r} to item #{i}")
                    )
            rec_id = item.get(id_key)
            if isinstance(rec_id, str):
                if not ID_RE.fullmatch(rec_id) or not rec_id.startswith(prefix):
                    issues.append(
                        Issue("ERROR", "invalid-id", rel_idx, None, f"ID {rec_id!r} must be kebab-case starting with {prefix!r}", f"Rename ID to start with {prefix}")
                    )
                if rec_id in seen_ids:
                    issues.append(Issue("ERROR", "duplicate-id", rel_idx, None, f"Duplicate ID {rec_id!r}", "Deduplicate or merge duplicate records"))
                seen_ids.add(rec_id)

            canon_status = item.get("canon_status")
            if canon_status is not None and canon_status not in CANON_STATUSES:
                issues.append(
                    Issue("ERROR", "invalid-canon-status", rel_idx, None, f"{rec_id}: invalid canon_status {canon_status!r}", f"Use one of {sorted(CANON_STATUSES)}")
                )

            # File existence check
            file_ref = item.get("file")
            if isinstance(file_ref, str) and file_ref:
                target = (project_dir / file_ref).resolve()
                if not target.is_file():
                    issues.append(
                        Issue("ERROR", "missing-entity-file", rel_idx, None, f"{rec_id}: referenced file {file_ref!r} does not exist", f"Create {file_ref} or update 'file' path")
                    )

            # Specific enum + directory rules
            if idx_name == "characters.json":
                st = item.get("status")
                if st not in CHARACTER_STATUSES:
                    issues.append(Issue("ERROR", "invalid-character-status", rel_idx, None, f"{rec_id}: invalid status {st!r}", f"Use one of {sorted(CHARACTER_STATUSES)}"))
                elif isinstance(file_ref, str) and item.get("canon_status") not in ("retconned", "superseded"):
                    if st == "confirmed_dead" and not file_ref.startswith("characters/deceased/"):
                        issues.append(
                            Issue("WARNING", "deceased-folder-mismatch", rel_idx, None, f"{rec_id}: confirmed_dead character stored at {file_ref!r} instead of characters/deceased/", "Move profile to characters/deceased/ and update index path")
                        )
                    elif st in ABSENT_CHAR_STATUSES and not file_ref.startswith("characters/absent/"):
                        issues.append(
                            Issue("WARNING", "absent-folder-mismatch", rel_idx, None, f"{rec_id}: {st} character stored at {file_ref!r} instead of characters/absent/", "Move profile to characters/absent/ and update index path")
                        )
                    elif st in ACTIVE_CHAR_STATUSES and not file_ref.startswith("characters/active/"):
                        issues.append(
                            Issue("WARNING", "active-folder-mismatch", rel_idx, None, f"{rec_id}: {st} character stored at {file_ref!r} instead of characters/active/", "Move profile to characters/active/ and update index path")
                        )
            elif idx_name == "plotlines.json":
                st = item.get("status")
                if st not in PLOTLINE_STATUSES:
                    issues.append(Issue("ERROR", "invalid-plotline-status", rel_idx, None, f"{rec_id}: invalid status {st!r}", f"Use one of {sorted(PLOTLINE_STATUSES)}"))
            elif idx_name == "setups.json":
                st = item.get("status")
                if st not in SETUP_STATUSES:
                    issues.append(Issue("ERROR", "invalid-setup-status", rel_idx, None, f"{rec_id}: invalid status {st!r}", f"Use one of {sorted(SETUP_STATUSES)}"))
            elif idx_name == "knowledge.json":
                cstates = item.get("character_states", {})
                if isinstance(cstates, dict):
                    for cid, entry in cstates.items():
                        st = entry.get("state") if isinstance(entry, dict) else None
                        if st not in KNOWLEDGE_STATES:
                            issues.append(
                                Issue("ERROR", "invalid-knowledge-state", rel_idx, None, f"{rec_id}/{cid}: invalid epistemic state {st!r}", f"Use one of {sorted(KNOWLEDGE_STATES)}")
                            )

    return issues, files_checked


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a NOVELFORGE novel project directory and JSON indexes.")
    parser.add_argument("target", type=Path, help="Path to the novel project root directory")
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    parser.add_argument("--max-issues", type=int, default=0, help="Limit printed issues (0 = unlimited)")
    args = parser.parse_args(argv)

    root = args.target.resolve()
    if not root.is_dir() or not ((root / "PROJECT.md").is_file() or (root / "indexes").is_dir()):
        print(f"ERROR: {root} is not a NOVELFORGE novel project directory (missing PROJECT.md and indexes/).", file=sys.stderr)
        return 2

    issues, files_checked = validate_project(root)
    errors = [i for i in issues if i.level == "ERROR"]
    warnings = [i for i in issues if i.level == "WARNING"]

    limit = args.max_issues if args.max_issues > 0 else len(issues)
    ordered = errors + warnings
    shown = ordered[:limit]
    truncated = len(ordered) > limit

    if args.json:
        payload = {
            "tool": "validate-project",
            "schema": 1,
            "root": str(root),
            "files_checked": files_checked,
            "error_count": len(errors),
            "warning_count": len(warnings),
            "errors": [i.as_dict() for i in shown if i.level == "ERROR"],
            "warnings": [i.as_dict() for i in shown if i.level == "WARNING"],
            "truncated": truncated,
        }
        print(json.dumps(payload, indent=2))
    else:
        for i in shown:
            loc = f"{i.file}:{i.line}" if i.line else i.file
            print(f"{i.level} {loc}: [{i.code}] {i.message}")
            print(f"  fix: {i.fix}")
        if truncated:
            print(f"... truncated ({len(ordered) - len(shown)} more issue(s))")
        print(f"Summary: {files_checked} core/index files checked, {len(errors)} error(s), {len(warnings)} warning(s).")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
