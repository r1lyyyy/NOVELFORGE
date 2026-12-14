#!/usr/bin/env python3
"""Unified stage-aware verification gate for NOVELFORGE workflows.

Runs the exact deterministic auditors required for a workflow stage and returns a single
pass/fail verdict so agents never skip required checks before handoff.

Stages:
  plan     validate-project + outline-sync
  draft    validate-project + continuity-audit + timeline-check + prose-audit + research-audit (+ prose-baseline if learned)
  revise   validate-project + continuity-audit + timeline-check + prose-audit + research-audit + outline-sync
  publish  all draft/revise checks in strict mode
  series   series-audit on a multi-book series root

Read-only, Python 3.10+ standard library only, no network calls.
Exit codes: 0 all stage checks passed, 1 one or more checks failed, 2 invalid usage/path.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent


def _run_tool(script: str, args: list[str]) -> dict[str, object]:
    cmd = [sys.executable, str(SCRIPTS_DIR / script), *args]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return {
        "script": script,
        "exit_code": proc.returncode,
        "passed": proc.returncode == 0,
        "stdout": proc.stdout.strip(),
        "stderr": proc.stderr.strip(),
    }


def run_stage_gate(target: Path, stage: str, strict: bool = False) -> dict[str, object]:
    target = target.resolve()
    if stage == "series":
        if not (target / "indexes" / "series-manifest.json").is_file():
            raise ValueError(f"Not a NOVELFORGE series directory: {target}")
        flags = ["--strict"] if strict else []
        checks = [_run_tool("series-audit.py", [str(target), *flags])]
    else:
        if not (target / "PROJECT.md").is_file() and not (target / "indexes").is_dir():
            raise ValueError(f"Not a NOVELFORGE project directory: {target}")
        eff_strict = strict or stage == "publish"
        sflag = ["--strict"] if eff_strict else []
        checks: list[dict[str, object]] = []
        checks.append(_run_tool("validate-project.py", [str(target), *sflag]))

        if stage == "plan":
            checks.append(_run_tool("outline-sync.py", [str(target), *sflag]))
        elif stage in ("draft", "revise", "publish"):
            checks.append(_run_tool("continuity-audit.py", [str(target), *sflag]))
            checks.append(_run_tool("timeline-check.py", [str(target), *sflag]))
            chapters_dir = target / "manuscript" / "chapters"
            if chapters_dir.is_dir() and any(chapters_dir.glob("*.md")):
                checks.append(_run_tool("prose-audit.py", [str(chapters_dir)]))
                if (target / "continuity" / "prose-baseline.json").is_file():
                    checks.append(_run_tool("prose-baseline.py", [str(target), "check", *sflag]))
            checks.append(_run_tool("research-audit.py", [str(target), *sflag]))
            if stage in ("revise", "publish"):
                checks.append(_run_tool("outline-sync.py", [str(target), *sflag]))

    failed = [c for c in checks if not c["passed"]]
    return {
        "tool": "verify-workflow",
        "schema": 1,
        "stage": stage,
        "target": str(target),
        "passed": len(failed) == 0,
        "checks_run": len(checks),
        "checks_failed": len(failed),
        "results": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run NOVELFORGE stage-aware deterministic verification gate.")
    parser.add_argument("target", type=Path, help="Path to novel project (or series root for --stage series)")
    parser.add_argument(
        "--stage",
        choices=("plan", "draft", "revise", "publish", "series"),
        default="draft",
        help="Workflow stage to verify (default: draft)",
    )
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures across all stage checks")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON report")
    args = parser.parse_args(argv)

    try:
        report = run_stage_gate(args.target, stage=args.stage, strict=args.strict)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        status = "PASSED" if report["passed"] else "FAILED"
        print(
            f"Workflow gate [{report['stage']}]: {status} "
            f"({report['checks_run'] - report['checks_failed']}/{report['checks_run']} checks passed)."
        )
        for res in report["results"]:
            mark = "OK" if res["passed"] else f"FAIL({res['exit_code']})"
            first_line = (str(res["stdout"]) or str(res["stderr"])).splitlines()[0] if (res["stdout"] or res["stderr"]) else ""
            print(f"  [{mark}] {res['script']}: {first_line}")

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
