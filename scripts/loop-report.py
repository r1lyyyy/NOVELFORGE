#!/usr/bin/env python3
"""Loop telemetry & drift dashboard for NOVELFORGE infinite writing loops.

Consolidates one agentic writing run into a single health report from data the
loop already persists — no re-reading of the whole manuscript into context:
  - outcomes from outlines/write-loop.json (iterations, gates, warnings, stops)
  - chapters completed vs chapters present on disk (lost-chapter detection)
  - per-chapter word counts and the length-inflation trend across the run
  - per-chapter anti-slop surface metrics from prose-audit.py (cadence CV,
    slop-phrase hits, antithesis tics, weak-intensifier rate)
  - drift signals: rising slop hits, falling sentence-length variance,
    length inflation or whiplash between consecutive chapters

Read-only, Python 3.10+ standard library only, no network calls.
Surface-pattern diagnostics aid literary review; they do NOT measure objective
quality and do NOT claim or guarantee evasion of automated AI detectors.
Exit codes: 0 report produced, 2 invalid project/loop state, 1 findings (with
--strict) or an inconsistent loop state.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load_prose_audit():
    """Import the sibling prose-audit module (hyphenated filename)."""
    path = REPO_ROOT / "scripts" / "prose-audit.py"
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("prose_audit", path)
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _load_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def _slope(values: list[float]) -> float:
    n = len(values)
    if n < 2:
        return 0.0
    xs = list(range(n))
    mx = sum(xs) / n
    my = sum(values) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, values))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den if den else 0.0


def chapter_files(project: Path, start_chapter: int | None) -> list[Path]:
    ch_dir = project / "manuscript" / "chapters"
    files = sorted(ch_dir.glob("*.md")) if ch_dir.is_dir() else []
    if start_chapter:
        kept = []
        for f in files:
            digits = "".join(ch for ch in f.stem if ch.isdigit())
            try:
                kept_done = int(digits) >= start_chapter
            except ValueError:
                kept_done = True
            if kept_done:
                kept.append(f)
        files = kept
    return files


def build_report(project: Path, loop: dict, prose_audit) -> dict:
    chapters = chapter_files(project, loop.get("start_chapter"))
    per_chapter: list[dict[str, object]] = []
    for f in chapters:
        rel = f.relative_to(project).as_posix() if project in f.parents else f.name
        entry: dict[str, object] = {"chapter": f.stem, "file": rel, "word_count": 0}
        if prose_audit is not None:
            findings, metrics = prose_audit.audit_prose_file(f, rel)
            entry["word_count"] = metrics.get("word_count", 0)
            entry["sentence_length_cv"] = metrics.get("sentence_length_cv", 0.0)
            entry["slop_phrase_hits"] = metrics.get("slop_phrase_hits", 0)
            entry["antithesis_hits"] = metrics.get("antithesis_hits", 0)
            entry["prose_warnings"] = len(findings)
            entry["prose_errors"] = sum(1 for x in findings if x.level == "ERROR")
        else:
            text = f.read_text(encoding="utf-8", errors="replace")
            entry["word_count"] = len(text.split())
        per_chapter.append(entry)

    findings: list[dict[str, str]] = []
    completed = [str(c) for c in (loop.get("chapters_completed") or [])]
    disk_names = {f.stem for f in chapters}
    missing = [c for c in completed if c not in disk_names and not any(c in n for n in disk_names)]
    for name in missing:
        findings.append({
            "level": "ERROR",
            "code": "loop-report:missing-chapter",
            "detail": f"chapter file for {name} (claimed by write-loop.json) is missing from manuscript/chapters/",
            "fix": "Check for a lost save; resync write-loop.json or restore the chapter from manuscript/archived/",
        })

    words = [float(e["word_count"] or 0) for e in per_chapter]
    slope = _slope(words)
    if len(words) >= 4 and slope > 60.0:
        findings.append({
            "level": "WARNING",
            "code": "loop-report:length-inflation",
            "detail": f"chapter length trending up ~{slope:.0f} words per chapter across {len(words)} chapters",
            "fix": "Re-check pacing-and-tension beat budget; unattended runs often bloat description. Consider tightening the last chapters.",
        })

    slop_hits = [float(e.get("slop_phrase_hits") or 0) for e in per_chapter]
    antithesis = [float(e.get("antithesis_hits") or 0) for e in per_chapter]
    if len(slop_hits) >= 3 and slop_hits[-1] > max(slop_hits[:-1], default=0) and slop_hits[-1] >= 2:
        findings.append({
            "level": "WARNING",
            "code": "loop-report:slop-regression",
            "detail": f"latest chapter has {int(slop_hits[-1])} stock-slop phrase hit(s), more than any earlier chapter in this run",
            "fix": "Run prose-audit.py + anti-slop-craft on the chapter before continuing the loop.",
        })
    if antithesis:
        total_ant = sum(antithesis)
        if total_ant >= 3:
            findings.append({
                "level": "WARNING",
                "code": "loop-report:antithesis-drift",
                "detail": f"{int(total_ant)} 'not X, but Y' antithesis tics across the run",
                "fix": "Run anti-ai-pattern-revision pass if the cadence converged on the template.",
            })

    cvs = [float(e.get("sentence_length_cv") or 0) for e in per_chapter if e.get("sentence_count", 1)]
    if len(cvs) >= 3 and cvs[-1] < 0.25 and sum(cvs[:-1]) / max(1, len(cvs) - 1) >= 0.25:
        findings.append({
            "level": "WARNING",
            "code": "loop-report:cadence-flattening",
            "detail": f"latest chapter sentence-length CV is {cvs[-1]:.2f} after a run averaging {sum(cvs[:-1]) / max(1, len(cvs) - 1):.2f}",
            "fix": "Voice convergence signal: re-read the chapter against the last one and vary sentence rhythms.",
        })

    for entry in per_chapter:
        if entry.get("prose_errors"):
            findings.append({
                "level": "WARNING",
                "code": "loop-report:prose-slop-saturation",
                "detail": f"{entry['chapter']} saturates generic AI-writing patterns (prose-audit ERROR)",
                "fix": "Structural rewrite with anti-slop-craft + anti-ai-pattern-revision before the loop continues.",
            })

    warnings = (loop.get("warnings") or [])
    gate_failures = (loop.get("gate_failures") or [])

    return {
        "tool": "loop-report",
        "schema": 1,
        "project": str(project),
        "loop_id": loop.get("loop_id"),
        "status": loop.get("status"),
        "iteration": loop.get("iteration"),
        "stop_target": loop.get("stop_target"),
        "guardrails": loop.get("guardrails"),
        "stop_reason": loop.get("stop_reason"),
        "run_summary": {
            "chapters_completed": len(completed),
            "chapters_on_disk_in_run": len(per_chapter),
            "total_words": int(sum(words)),
            "iteration_slope_words_per_chapter": round(slope, 1),
            "gate_failures": len(gate_failures),
            "warnings_logged": len(warnings),
            "assumptions_logged": len(loop.get("assumptions_log") or []),
            "authorization_pauses": sum(1 for g in gate_failures if "authorization" in str(g.get("gate", ""))),
        },
        "chapters": per_chapter,
        "findings": findings,
        "next_beat": loop.get("next_beat"),
    }


def _print_human(report: dict) -> None:
    s = report["run_summary"]
    print(f"Loop {report.get('loop_id') or '<unnamed>'}  status={report.get('status')}  iteration={report.get('iteration')}")
    print(f"stop_target={json.dumps(report.get('stop_target'), ensure_ascii=False)}  stop_reason={report.get('stop_reason')}")
    print(f"chapters completed: {s['chapters_completed']} (on disk in run: {s['chapters_on_disk_in_run']})  words: {s['total_words']}  drift: {s['iteration_slope_words_per_chapter']:+.0f} w/chapter")
    print(f"gates: {s['gate_failures']} failure(s)  warnings: {s['warnings_logged']}  assumptions: {s['assumptions_logged']}")
    print()
    print(f"{'chapter':<12}{'words':>8}{'cv':>7}{'slop':>6}{'ant':>5}{'warn':>6}")
    for ch in report["chapters"]:
        print(f"{str(ch['chapter']):<12}{int(ch['word_count'] or 0):>8}"
              f"{float(ch.get('sentence_length_cv') or 0):>7.2f}"
              f"{int(ch.get('slop_phrase_hits') or 0):>6}"
              f"{int(ch.get('antithesis_hits') or 0):>5}"
              f"{int(ch.get('prose_warnings') or 0):>6}")
    if report.get("next_beat"):
        print(f"\nNext beat: {report['next_beat']}")
    if report["findings"]:
        print()
        for f_ in report["findings"]:
            print(f"{f_['level']} [{f_['code']}] {f_['detail']}")
            print(f"  fix: {f_['fix']}")
    print(f"\nSummary: {s['chapters_completed']} chapter(s) reported, {len(report['findings'])} finding(s).")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="loop-report",
        description="Telemetry and drift dashboard for an infinite writing loop run.",
    )
    parser.add_argument("target", type=Path, help="Path to novel project directory")
    parser.add_argument("--loop-state", type=Path, default=None, help="Custom loop state file (default: outlines/write-loop.json)")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    parser.add_argument("--strict", action="store_true", help="Exit 1 when findings are reported")
    args = parser.parse_args(argv)

    root = args.target.resolve()
    if not root.is_dir() or not (root / "indexes").is_dir():
        print(f"ERROR: {root} does not contain a NOVELFORGE indexes/ directory.", file=sys.stderr)
        return 2

    state_path = args.loop_state or (root / "outlines" / "write-loop.json")
    if not state_path.is_file():
        print(f"ERROR: no loop state at {state_path}. Start an agentic run with workflow-infinite-writing "
              f"(or point --loop-state at an existing file).", file=sys.stderr)
        return 2
    loop = _load_json(state_path)
    if not loop:
        print(f"ERROR: {state_path} is not valid loop-state JSON.", file=sys.stderr)
        return 2

    prose_audit = _load_prose_audit()
    report = build_report(root, loop, prose_audit)

    inconsistent = any(f["level"] == "ERROR" for f in report["findings"])
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        _print_human(report)

    if inconsistent:
        return 1
    if args.strict and report["findings"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())