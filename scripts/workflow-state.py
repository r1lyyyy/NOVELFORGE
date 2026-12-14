#!/usr/bin/env python3
"""Persistent workflow task-state tracker and session-recovery CLI for NOVELFORGE.

Maintains a machine-readable task state record in outlines/workflow-state.json so long-running
drafting, editing, research, and publishing workflows survive interruptions without losing
decisions or repeating completed work.

Subcommands:
  init        Start a new tracked workflow task with initial pending steps
  checkpoint  Mark steps completed, set in-progress/blocked/next-action, record checkpoint
  status      Render human-readable (or --json) task state summary for session recovery
  complete    Mark the workflow task completed

Python 3.10+ standard library only, no network calls.
Exit codes: 0 success, 1 missing state on status/checkpoint, 2 invalid usage/project.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _state_path(project_dir: Path, custom_path: Path | None = None) -> Path:
    if custom_path is not None:
        return custom_path
    return project_dir / "outlines" / "workflow-state.json"


def _validate_project(project_dir: Path) -> None:
    if not (project_dir / "PROJECT.md").is_file() and not (project_dir / "indexes").is_dir():
        raise ValueError(f"Not a NOVELFORGE project directory: {project_dir}")


def init_state(
    project_dir: Path,
    task: str,
    steps: list[str],
    next_action: str = "",
    state_file: Path | None = None,
) -> dict[str, object]:
    _validate_project(project_dir)
    path = _state_path(project_dir, state_file)
    path.parent.mkdir(parents=True, exist_ok=True)
    now = _now_iso()
    state: dict[str, object] = {
        "schema": 1,
        "task": task,
        "status": "In Progress",
        "created_at": now,
        "updated_at": now,
        "completed": [],
        "in_progress": [steps[0]] if steps else [],
        "pending": steps[1:] if len(steps) > 1 else [],
        "blocked": [],
        "last_checkpoint": "Initialized workflow state",
        "next_action": next_action or (steps[0] if steps else "Define next step"),
        "history": [{"at": now, "event": "init", "note": task}],
    }
    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    return state


def update_checkpoint(
    project_dir: Path,
    complete_items: list[str] | None = None,
    in_progress: list[str] | None = None,
    add_pending: list[str] | None = None,
    blocked: list[str] | None = None,
    checkpoint_note: str | None = None,
    next_action: str | None = None,
    status: str | None = None,
    state_file: Path | None = None,
) -> dict[str, object]:
    _validate_project(project_dir)
    path = _state_path(project_dir, state_file)
    if not path.is_file():
        raise FileNotFoundError(f"No workflow state found at {path}")
    state = json.loads(path.read_text(encoding="utf-8"))
    now = _now_iso()

    completed = list(state.get("completed", []))
    cur_in_prog = list(state.get("in_progress", []))
    pending = list(state.get("pending", []))

    for item in complete_items or []:
        if item not in completed:
            completed.append(item)
        cur_in_prog = [x for x in cur_in_prog if x != item]
        pending = [x for x in pending if x != item]

    if add_pending:
        for item in add_pending:
            if item not in pending and item not in completed and item not in cur_in_prog:
                pending.append(item)

    if in_progress is not None:
        cur_in_prog = list(in_progress)
        for item in cur_in_prog:
            pending = [x for x in pending if x != item]
    elif not cur_in_prog and pending and status != "Completed":
        cur_in_prog = [pending.pop(0)]

    state["completed"] = completed
    state["in_progress"] = cur_in_prog
    state["pending"] = pending
    if blocked is not None:
        state["blocked"] = list(blocked)
    if checkpoint_note:
        state["last_checkpoint"] = checkpoint_note
    if next_action is not None:
        state["next_action"] = next_action
    elif cur_in_prog:
        state["next_action"] = f"Continue: {cur_in_prog[0]}"
    elif not pending and not cur_in_prog:
        state["next_action"] = "None (ready to close)"

    if status:
        state["status"] = status
    elif state.get("blocked"):
        state["status"] = "Blocked"
    elif not pending and not cur_in_prog:
        state["status"] = "Completed"
    else:
        state["status"] = "In Progress"

    state["updated_at"] = now
    history = list(state.get("history", []))
    history.append({"at": now, "event": "checkpoint", "note": checkpoint_note or state["status"]})
    state["history"] = history[-50:]

    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    return state


def render_state_text(state: dict[str, object]) -> str:
    def _bullets(items: object) -> list[str]:
        seq = items if isinstance(items, list) and items else ["None"]
        return [f"- {x}" for x in seq]

    lines = [
        f"TASK: {state.get('task', '')}",
        f"STATUS: {state.get('status', '')}",
        "",
        "COMPLETED:",
        *_bullets(state.get("completed")),
        "",
        "IN PROGRESS:",
        *_bullets(state.get("in_progress")),
        "",
        "PENDING:",
        *_bullets(state.get("pending")),
        "",
        "BLOCKED:",
        *_bullets(state.get("blocked")),
        "",
        "LAST CHECKPOINT:",
        f"- {state.get('last_checkpoint', 'None')}",
        "",
        "NEXT ACTION:",
        f"- {state.get('next_action', 'None')}",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Manage persistent NOVELFORGE workflow task state and checkpoints.")
    parser.add_argument("project_dir", type=Path, help="Path to NOVELFORGE novel project")
    parser.add_argument("--state-file", type=Path, default=None, help="Custom workflow-state.json path")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")

    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Initialize a new workflow task state")
    p_init.add_argument("--task", required=True, help="Task name (e.g. 'Full Manuscript Copyedit')")
    p_init.add_argument("--step", action="append", default=[], help="Ordered step (repeatable)")
    p_init.add_argument("--next-action", default="", help="Explicit initial next action")

    p_cp = sub.add_parser("checkpoint", help="Record a checkpoint and update step lists")
    p_cp.add_argument("--complete", action="append", default=[], help="Step(s) completed")
    p_cp.add_argument("--in-progress", action="append", default=None, help="Replace in-progress step(s)")
    p_cp.add_argument("--add-pending", action="append", default=[], help="Append new pending step(s)")
    p_cp.add_argument("--block", action="append", default=None, help="Set blocked reason(s); pass empty to clear")
    p_cp.add_argument("--note", default=None, help="Checkpoint summary")
    p_cp.add_argument("--next-action", default=None, help="Next concrete action")

    sub.add_parser("status", help="Display current workflow state")

    p_done = sub.add_parser("complete", help="Mark the workflow task completed")
    p_done.add_argument("--note", default="Workflow completed and verified", help="Final checkpoint note")

    args = parser.parse_args(argv)
    proj = args.project_dir.resolve()

    try:
        if args.cmd == "init":
            state = init_state(proj, args.task, args.step, next_action=args.next_action, state_file=args.state_file)
        elif args.cmd == "checkpoint":
            blocked = [b for b in args.block if b.strip()] if args.block is not None else None
            state = update_checkpoint(
                proj,
                complete_items=args.complete,
                in_progress=args.in_progress,
                add_pending=args.add_pending,
                blocked=blocked,
                checkpoint_note=args.note,
                next_action=args.next_action,
                state_file=args.state_file,
            )
        elif args.cmd == "complete":
            state = update_checkpoint(
                proj,
                in_progress=[],
                blocked=[],
                checkpoint_note=args.note,
                next_action="None",
                status="Completed",
                state_file=args.state_file,
            )
        else:
            _validate_project(proj)
            path = _state_path(proj, args.state_file)
            if not path.is_file():
                print(f"ERROR: no workflow state at {path}", file=sys.stderr)
                return 1
            state = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(state, indent=2))
    else:
        print(render_state_text(state))
    return 0


if __name__ == "__main__":
    sys.exit(main())
