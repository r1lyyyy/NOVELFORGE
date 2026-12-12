#!/usr/bin/env python3
"""Project-calibrated prose baseline for NOVELFORGE novels.

Where prose-audit.py compares prose against generic AI-slop patterns, this tool
learns each novel's own statistical fingerprint from its established chapters
and detects *deviation from that author's own voice*:
  - sentence-length mean and coefficient of variation
  - dialogue-line share, paragraph length, lexical richness (type-token ratio)
  - adverb density, exclamation/semicolon/dash habits per 1000 words
  - sentence-opener distribution, scene-break density, chapter length profile

Two modes:
  learn   compute the fingerprint from manuscript chapters and store it at
          <project>/continuity/prose-baseline.json
  check   compare chapters against the stored baseline and report drift
          warnings (default: only chapters NOT already in the baseline)

Diagnostic aid for literary revision, like prose-audit.py it does NOT measure
objective literary quality and does NOT claim or guarantee evasion of automated
AI detectors. Intentional style choices may legitimately deviate; investigate
each warning rather than "fixing" it mechanically.

Read-only except writing the baseline file in `learn` mode. Python 3.10+
standard library only, no network calls.
Exit codes: 0 clean/success, 1 issues found (or warnings with --strict),
2 invalid project/usage or missing baseline.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

WORD_RE = re.compile(r"[a-z0-9']+")
SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])")
SCENE_BREAK_RE = re.compile(r"^\s*(#{0,3}\s*)?(\*\s*\*\s*\*|-{3,}|·\s*·\s*·)\s*$")
DASH_RE = re.compile(r"[—–]")

# Metrics compared with a relative tolerance (fraction of baseline value).
RELATIVE_METRICS = {
    "mean_words_per_sentence": 0.5,
    "dialogue_line_share": 0.5,
    "mean_words_per_paragraph": 0.5,
    "type_token_ratio": 0.5,
    "adverbs_per_1000w": 0.5,
    "exclamations_per_1000w": 0.75,
    "semicolons_per_1000w": 0.75,
    "dashes_per_1000w": 0.5,
}
# Metrics compared with an absolute tolerance.
ABSOLUTE_METRICS = {
    "sentence_length_cv": 0.5,
}
DEFAULT_TOLERANCE = 1.0
BASELINE_PATH = ("continuity", "prose-baseline.json")
# When a baseline metric is exactly 0 (no dialogue at all, no adverbs, etc.) relative
# deviation is undefined; flag only when the chapter exceeds this absolute floor.
ZERO_BASELINE_FLOORS = {
    "mean_words_per_sentence": 3.0,
    "dialogue_line_share": 0.1,
    "mean_words_per_paragraph": 50.0,
    "type_token_ratio": 0.05,
    "adverbs_per_1000w": 5.0,
    "exclamations_per_1000w": 5.0,
    "semicolons_per_1000w": 5.0,
    "dashes_per_1000w": 5.0,
}


def _strip_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        end = next((i for i, l in enumerate(lines[1:], 1) if l.strip() == "---"), None)
        if end is not None:
            return "\n".join(lines[end + 1 :])
    return text


def _mean(xs: list[float]) -> float:
    return sum(xs) / len(xs) if xs else 0.0


def _stdev(xs: list[float]) -> float:
    if len(xs) < 2:
        return 0.0
    m = _mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def compute_chapter_metrics(path: Path, rel_name: str) -> dict[str, object]:
    """Compute one chapter's fingerprint metrics."""
    body = _strip_frontmatter(path.read_text(encoding="utf-8", errors="replace"))
    lines = body.splitlines()
    prose_lines = [l for l in lines if l.strip() and not l.lstrip().startswith(("#", "<!--", ">", "|", "---"))]
    content = [l.strip() for l in prose_lines]
    text = "\n".join(content)
    words = WORD_RE.findall(text.lower())
    word_count = len(words)

    dialogue_lines = sum(1 for l in content if l.startswith(('"', "\u201c")))
    dialogue_share = dialogue_lines / len(content) if content else 0.0

    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    paragraph_words = [len(WORD_RE.findall(p)) for p in paragraphs]

    sentences = [s.strip() for s in SENT_SPLIT_RE.split(text) if len(WORD_RE.findall(s)) >= 2]
    sent_lengths = [len(WORD_RE.findall(s)) for s in sentences]
    mean_sent = _mean([float(x) for x in sent_lengths])
    cv = (_stdev([float(x) for x in sent_lengths]) / mean_sent) if mean_sent > 0 else 0.0

    unique = len(set(words))
    ttr = unique / word_count if word_count else 0.0
    adverbs = sum(1 for w in words if w.endswith("ly") and len(w) > 4)

    per_k = 1000.0 / word_count if word_count else 0.0
    openers = Counter(WORD_RE.findall(s.lower())[0] for s in sentences if WORD_RE.findall(s.lower()))

    scene_breaks = sum(1 for l in lines if SCENE_BREAK_RE.match(l))

    return {
        "file": rel_name,
        "word_count": word_count,
        "sentence_count": len(sent_lengths),
        "mean_words_per_sentence": round(mean_sent, 2),
        "sentence_length_cv": round(cv, 3),
        "dialogue_line_share": round(dialogue_share, 4),
        "mean_words_per_paragraph": round(_mean([float(x) for x in paragraph_words]), 2),
        "type_token_ratio": round(ttr, 4),
        "adverbs_per_1000w": round(adverbs * per_k, 3),
        "exclamations_per_1000w": round(text.count("!") * per_k, 3),
        "semicolons_per_1000w": round(text.count(";") * per_k, 3),
        "dashes_per_1000w": round(len(DASH_RE.findall(text)) * per_k, 3),
        "scene_breaks": scene_breaks,
        "sentence_openers": dict(openers.most_common(8)),
    }


def _chapter_files(project: Path) -> list[Path]:
    ch_dir = project / "manuscript" / "chapters"
    if not ch_dir.is_dir():
        return []
    return sorted(ch_dir.glob("*.md"))


def _match_chapters(project: Path, specs: list[str]) -> list[Path]:
    """Resolve --chapter specs (chapter ids, file names, or paths) or exit 2 on typos."""
    ch_dir = project / "manuscript" / "chapters"
    files = _chapter_files(project)
    chosen: list[Path] = []
    for spec in specs:
        direct = Path(spec).resolve() if ("/" in spec or spec.endswith(".md")) else None
        matches = [f for f in files if f.stem == spec or f.name == spec or (f.resolve() == direct if direct else False)]
        if not matches:
            print(f"ERROR: chapter {spec!r} not found under {ch_dir}", file=sys.stderr)
            sys.exit(2)
        chosen.extend(matches)
    seen: set[Path] = set()
    return [f for f in chosen if not (f in seen or seen.add(f))]


def build_baseline(project: Path, files: list[Path]) -> dict[str, object]:
    metrics: list[dict[str, object]] = []
    for f in files:
        rel = f.relative_to(project).as_posix() if project in f.parents else f.name
        metrics.append(compute_chapter_metrics(f, rel))
    included = [m["file"] for m in metrics]
    keys = [k for m in metrics for k in m if k not in ("file", "sentence_openers")]
    summary: dict[str, object] = {}
    for key in sorted(set(keys)):
        values = [float(m[key]) for m in metrics if key in m and isinstance(m[key], (int, float))]  # type: ignore[arg-type]
        if values:
            summary[key] = {"mean": round(_mean(values), 4), "stdev": round(_stdev(values), 4), "n": len(values)}
    opener_totals: Counter[str] = Counter()
    for m in metrics:
        opener_totals.update(m.get("sentence_openers") or {})
    return {
        "tool": "prose-baseline",
        "schema": 1,
        "project": project.name,
        "chapters_included": included,
        "chapter_metrics": metrics,
        "baseline": summary,
        "sentence_openers": dict(opener_totals.most_common(15)),
        "note": "Intentional stylistic deviations are legitimate; warnings mark drift to investigate, not errors to force-fix.",
    }


def check_baseline(project: Path, baseline: dict[str, object], files: list[Path], tolerance: float) -> list[dict[str, object]]:
    base = baseline.get("baseline") or {}
    findings: list[dict[str, object]] = []
    for f in files:
        rel = f.relative_to(project).as_posix() if project in f.parents else f.name
        m = compute_chapter_metrics(f, rel)
        for metric, rel_tol in RELATIVE_METRICS.items():
            if metric not in base or metric not in m:
                continue
            ref = float(base[metric]["mean"])  # type: ignore[index]
            got = float(m[metric])  # type: ignore[arg-type]
            if ref == 0.0:
                floor = ZERO_BASELINE_FLOORS.get(metric, 0.0)
                if floor and got > floor * tolerance:
                    findings.append(
                        {
                            "level": "WARNING",
                            "code": f"baseline-drift:{metric}",
                            "file": rel,
                            "metric": metric,
                            "baseline": 0.0,
                            "chapter": round(got, 4),
                            "message": f"{metric} is {got:.3g} but this novel's baseline has none (floor {floor:.3g})",
                            "fix": "A brand-new habit (adverbs, dialogue, exclamations) on one chapter — confirm it is an intentional STYLE-GUIDE.md shift, not drift.",
                        }
                    )
                continue
            deviation = abs(got - ref) / abs(ref)
            if deviation > rel_tol * tolerance:
                findings.append(
                    {
                        "level": "WARNING",
                        "code": f"baseline-drift:{metric}",
                        "file": rel,
                        "metric": metric,
                        "baseline": round(ref, 4),
                        "chapter": round(got, 4),
                        "deviation": round(deviation, 3),
                        "message": f"{metric} deviates {deviation:.0%} from this novel's baseline "
                        f"(baseline {ref:.3g}, this chapter {got:.3g})",
                        "fix": "Verify the shift is intentional STYLE-GUIDE.md voice; if unintentional, revise toward the author's established cadence.",
                    }
                )
        for metric, abs_tol in ABSOLUTE_METRICS.items():
            if metric not in base or metric not in m:
                continue
            ref = float(base[metric]["mean"])  # type: ignore[index]
            got = float(m[metric])  # type: ignore[arg-type]
            gap = abs(got - ref)
            if gap > abs_tol * tolerance:
                findings.append(
                    {
                        "level": "WARNING",
                        "code": f"baseline-drift:{metric}",
                        "file": rel,
                        "metric": metric,
                        "baseline": round(ref, 4),
                        "chapter": round(got, 4),
                        "message": f"{metric} gap of {gap:.2f} vs baseline ({ref:.2f} -> {got:.2f})",
                        "fix": "Check sentence-length variety against the project's established cadence before restructuring.",
                    }
                )
    return findings


def _chapter_id(path: Path) -> str:
    return path.stem


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="prose-baseline",
        description="Learn and check a novel's own prose fingerprint (learn / check).",
    )
    parser.add_argument("target", type=Path, help="Path to novel project directory")
    sub = parser.add_subparsers(dest="mode", required=True)

    p_learn = sub.add_parser("learn", help="Compute the baseline from manuscript chapters")
    p_learn.add_argument("--chapter", action="append", default=None, help="Chapter id or path (repeatable); default: all chapters")
    p_learn.add_argument("--json", action="store_true", help="Emit structured JSON")
    p_learn.add_argument("--force", action="store_true", help="Overwrite an existing baseline")

    p_check = sub.add_parser("check", help="Check chapters against the stored baseline")
    p_check.add_argument("--chapter", action="append", default=None, help="Chapter id or path (repeatable); default: chapters not in baseline")
    p_check.add_argument("--all", action="store_true", help="Also check chapters already in the baseline")
    p_check.add_argument("--tolerance", type=float, default=DEFAULT_TOLERANCE,
                         help="Tolerance multiplier over baseline tolerances (default 2.0)")
    p_check.add_argument("--baseline", type=Path, default=None, help="Custom baseline file path")
    p_check.add_argument("--json", action="store_true", help="Emit structured JSON")
    p_check.add_argument("--strict", action="store_true", help="Exit 1 on warnings")

    args = parser.parse_args(argv)
    json_mode = getattr(args, "json", False)
    strict = getattr(args, "strict", False)

    root = args.target.resolve()
    if not root.is_dir() or not (root / "indexes").is_dir():
        print(f"ERROR: {root} does not contain a NOVELFORGE indexes/ directory.", file=sys.stderr)
        return 2

    ch_dir = root / "manuscript" / "chapters"
    all_files = _chapter_files(root)
    if not all_files:
        print(f"ERROR: no manuscript/chapters/*.md found under {root}", file=sys.stderr)
        return 2

    baseline_path = getattr(args, "baseline", None) or root.joinpath(*BASELINE_PATH)

    if args.mode == "learn":
        files = _match_chapters(root, args.chapter) if args.chapter else all_files
        if baseline_path.is_file() and not args.force:
            print(f"ERROR: baseline already exists at {baseline_path}. Re-run with --force to recompute.", file=sys.stderr)
            return 2
        data = build_baseline(root, files)
        baseline_path.parent.mkdir(parents=True, exist_ok=True)
        baseline_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        if json_mode:
            print(json.dumps({"tool": "prose-baseline", "mode": "learn", "baseline_path": str(baseline_path),
                              "chapters": data["chapters_included"], "metrics": data["baseline"]}, indent=2, ensure_ascii=False))
        else:
            print(f"Learned baseline from {len(files)} chapter(s) -> {baseline_path}")
            for key, ref in data["baseline"].items():  # type: ignore[union-attr]
                print(f"  {key}: mean={ref['mean']} (sd {ref['stdev']})")  # type: ignore[index]
        return 0

    # check mode
    if not baseline_path.is_file():
        print(f"ERROR: no baseline at {baseline_path}. Run `prose-baseline.py {args.target} learn` first.", file=sys.stderr)
        return 2
    try:
        baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: baseline is not valid JSON: {exc}", file=sys.stderr)
        return 2

    included = set(baseline.get("chapters_included") or [])
    if args.chapter:
        files = _match_chapters(root, args.chapter)
    elif args.all:
        files = all_files
    else:
        files = [f for f in all_files if (f.relative_to(root).as_posix() if root in f.parents else f.name) not in included]
    if not files:
        if json_mode:
            print(json.dumps({"tool": "prose-baseline", "mode": "check", "chapters_checked": 0, "warnings": []}, indent=2))
        else:
            print("No new chapters to check.")
        return 0

    findings = check_baseline(root, baseline, files, args.tolerance)
    if json_mode:
        print(json.dumps(
            {
                "tool": "prose-baseline",
                "mode": "check",
                "baseline_path": str(baseline_path),
                "chapters_checked": [f.name for f in files],
                "warning_count": len(findings),
                "warnings": findings,
                "note": baseline.get("note"),
            },
            indent=2,
            ensure_ascii=False,
        ))
    else:
        for f in findings:
            print(f"{f['level']} {f['file']}: [{f['code']}] {f['message']}")  # type: ignore[index]
            print(f"  fix: {f['fix']}")  # type: ignore[index]
        print(f"Summary: {len(files)} chapter(s) checked against baseline, {len(findings)} warning(s).")
        print("Note: intentional style deviations are legitimate — investigate before revising.")

    if findings and strict:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())