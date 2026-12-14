#!/usr/bin/env python3
"""Research dossier, citation, and epistemic-marker auditor for NOVELFORGE projects.

Checks:
  - research/res-*.md frontmatter (id, topic, epistemic_tier) and source citations for Tier 1-3 claims
  - Unresolved [VERIFY] and [INFERENCE] markers in manuscript/chapters/*.md and research/
  - Chapter frontmatter research_refs pointing to missing dossiers in research/

Read-only, Python 3.10+ standard library only, no network calls.
Exit codes: 0 clean, 1 errors (or warnings with --strict), 2 invalid project directory.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

VERIFY_RE = re.compile(r"\[VERIFY(?::[^\]]*)?\]")
INFERENCE_RE = re.compile(r"\[INFERENCE(?::[^\]]*)?\]")
URL_RE = re.compile(r"https?://\S+")
SOURCE_HEADING_RE = re.compile(r"^#{1,3}\s+Sources?\b", re.IGNORECASE | re.MULTILINE)


@dataclass
class ResearchIssue:
    level: str  # ERROR | WARNING
    code: str
    file: str
    line: int | None
    message: str
    fix: str

    def as_dict(self) -> dict[str, object]:
        return {
            "level": self.level,
            "code": self.code,
            "file": self.file,
            "line": self.line,
            "message": self.message,
            "fix": self.fix,
        }


def _parse_frontmatter(text: str) -> tuple[dict[str, str], int]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, 0
    end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), None)
    if end is None:
        return {}, 0
    out: dict[str, str] = {}
    for line in lines[1:end]:
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            out[m.group(1)] = m.group(2).strip().strip("\"'")
    return out, end + 1


def audit_research(project_dir: Path) -> tuple[list[ResearchIssue], dict[str, object]]:
    if not (project_dir / "PROJECT.md").is_file() and not (project_dir / "indexes").is_dir():
        raise ValueError(f"Not a NOVELFORGE project directory: {project_dir}")

    issues: list[ResearchIssue] = []
    res_dir = project_dir / "research"
    ch_dir = project_dir / "manuscript" / "chapters"

    dossiers = sorted(res_dir.glob("res-*.md")) if res_dir.is_dir() else []
    dossier_ids: set[str] = set()
    verify_count = 0
    inference_count = 0

    for dpath in dossiers:
        rel = dpath.relative_to(project_dir).as_posix()
        text = dpath.read_text(encoding="utf-8", errors="replace")
        fm, body_start = _parse_frontmatter(text)
        did = fm.get("id") or dpath.stem
        dossier_ids.add(did)
        dossier_ids.add(dpath.stem)

        for req in ("id", "topic", "epistemic_tier"):
            if not fm.get(req):
                issues.append(
                    ResearchIssue(
                        level="WARNING",
                        code="RESEARCH_MISSING_META",
                        file=rel,
                        line=1,
                        message=f"Research dossier {rel} is missing frontmatter field {req!r}.",
                        fix=f"Add '{req}: ...' to the YAML frontmatter.",
                    )
                )

        tier_raw = fm.get("epistemic_tier", "")
        tier_num = int(m.group(1)) if (m := re.search(r"(\d)", tier_raw)) else None
        has_sources = bool(URL_RE.search(text) or SOURCE_HEADING_RE.search(text) or fm.get("sources"))
        if tier_num in (1, 2, 3) and not has_sources:
            issues.append(
                ResearchIssue(
                    level="ERROR",
                    code="RESEARCH_UNSUPPORTED_TIER",
                    file=rel,
                    line=1,
                    message=f"Dossier {rel} claims Tier {tier_num} epistemic confidence but contains no URL or Sources section.",
                    fix="Add primary/secondary source URLs or downgrade epistemic_tier and mark [VERIFY].",
                )
            )

        for idx, line in enumerate(text.splitlines(), 1):
            if VERIFY_RE.search(line):
                verify_count += 1
                issues.append(
                    ResearchIssue(
                        level="WARNING",
                        code="UNRESOLVED_VERIFY_MARKER",
                        file=rel,
                        line=idx,
                        message=f"Unresolved [VERIFY] marker in research dossier: {line.strip()[:90]}",
                        fix="Verify against an authoritative source and replace [VERIFY] with a cited fact.",
                    )
                )
            if INFERENCE_RE.search(line):
                inference_count += 1

    chapters = sorted(ch_dir.glob("*.md")) if ch_dir.is_dir() else []
    for cpath in chapters:
        rel = cpath.relative_to(project_dir).as_posix()
        text = cpath.read_text(encoding="utf-8", errors="replace")
        fm, _ = _parse_frontmatter(text)
        canon_status = fm.get("canon_status", "canon")

        refs_raw = fm.get("research_refs", "")
        if refs_raw:
            for ref in re.findall(r"res-[a-z0-9-]+", refs_raw):
                if ref not in dossier_ids:
                    issues.append(
                        ResearchIssue(
                            level="ERROR",
                            code="MISSING_RESEARCH_DOSSIER",
                            file=rel,
                            line=1,
                            message=f"Chapter references {ref!r} in research_refs, but research/{ref}.md does not exist.",
                            fix=f"Create research/{ref}.md or fix the research_refs entry.",
                        )
                    )

        for idx, line in enumerate(text.splitlines(), 1):
            if VERIFY_RE.search(line):
                verify_count += 1
                issues.append(
                    ResearchIssue(
                        level="ERROR" if canon_status == "canon" else "WARNING",
                        code="CHAPTER_UNRESOLVED_VERIFY",
                        file=rel,
                        line=idx,
                        message=f"Unresolved [VERIFY] marker in chapter ({canon_status}): {line.strip()[:90]}",
                        fix="Verify the fact before locking the chapter as canon or exporting.",
                    )
                )
            if INFERENCE_RE.search(line):
                inference_count += 1

    summary = {
        "dossiers_checked": len(dossiers),
        "chapters_checked": len(chapters),
        "verify_markers": verify_count,
        "inference_markers": inference_count,
        "error_count": sum(1 for i in issues if i.level == "ERROR"),
        "warning_count": sum(1 for i in issues if i.level == "WARNING"),
    }
    return issues, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit research dossiers, citations, and [VERIFY] markers.")
    parser.add_argument("project_dir", type=Path, help="Path to NOVELFORGE novel project")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as errors")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    args = parser.parse_args(argv)

    try:
        issues, summary = audit_research(args.project_dir.resolve())
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(
            json.dumps(
                {"tool": "research-audit", "schema": 1, **summary, "issues": [i.as_dict() for i in issues]},
                indent=2,
            )
        )
    else:
        print(
            f"Research audit: {summary['dossiers_checked']} dossier(s), {summary['chapters_checked']} chapter(s), "
            f"{summary['verify_markers']} [VERIFY], {summary['inference_markers']} [INFERENCE] -> "
            f"{summary['error_count']} error(s), {summary['warning_count']} warning(s)."
        )
        for issue in issues:
            loc = f"{issue.file}:{issue.line}" if issue.line else issue.file
            print(f"  [{issue.level}] {issue.code} ({loc}): {issue.message}")

    if summary["error_count"] > 0 or (args.strict and summary["warning_count"] > 0):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
