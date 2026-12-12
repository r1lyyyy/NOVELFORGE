# Loop State Schema (`outlines/write-loop.json`)

The agentic writing loop's persistent state. One file per run, created at Step 0 and updated at the END of every iteration BEFORE the next chapter is drafted. A cold session (new context window, new day, new agent) must be able to resume the run from this file plus the standard reconstruction set alone.

## Field reference

```json
{
  "loop_id": "loop-2026-12-12-1430",
  "status": "running",
  "created": "2026-12-12",
  "updated": "2026-12-12",
  "iteration": 7,
  "start_chapter": 12,
  "chapters_completed": [12, 13, 14, 15, 16, 17, 18],
  "stop_target": {
    "type": "story_complete",
    "chapter_count": null,
    "word_count": null
  },
  "guardrails": {
    "max_iterations": 50,
    "max_revision_rounds": 3,
    "deep_audit_interval": 5,
    "pulse_interval": 10
  },
  "authorization_pre_approved": [],
  "arc_plan_ref": "outlines/arc-endgame.md",
  "next_beat": "Tomas confronts the harbor manifest forgery; Wren's debt plotline must surface",
  "gate_failures": [],
  "warnings": [],
  "assumptions_log": [],
  "stop_reason": null
}
```

- `status`: `running` | `paused` | `halted` | `complete`. Only `running` iterations may draft.
- `iteration`: loop passes finished (1-based). Increments after gates and state sync.
- `chapters_completed`: chapter numbers fully written, gated, and synced this run.
- `stop_target.type`: `story_complete` (default) | `chapter_count` | `word_count`.
- `authorization_pre_approved`: canon actions the user approved for this run, e.g. `"kill char-wren-oakes in the climax"`. Anything absent from this list pauses the loop.
- `next_beat`: one-line handoff for the next iteration — written for a stranger.
- `gate_failures` / `warnings`: structured entries `{iteration, chapter, gate, detail}` used by the exit report.
- `assumptions_log`: `[ASSUMPTION]` items the loop invented autonomously, mirroring `PROJECT.md`.
- `stop_reason`: one of the six stop conditions, set when `status` leaves `running`.

## Stop-condition semantics

| Condition | Evaluated against | Resulting status |
|-----------|-------------------|------------------|
| `story_complete` | `indexes/plotlines.json` (all resolved or consciously resting) + `indexes/setups.json` (all paid) + climax and denouement chapters exist | `complete` |
| `target_reached` | `chapters_completed` length or total word count vs `stop_target` | `complete` |
| `safety_cap` | `iteration >= guardrails.max_iterations` | `paused` (report remaining work) |
| `gate_failure` | same chapter failed gates after `max_revision_rounds` | `halted` (diagnosis required) |
| `authorization_pause` | next beat requires an irreversible canon action not in `authorization_pre_approved` | `paused` (proposal logged) |
| `user_interrupt` | user asked to stop | `paused` (stop-time note written) |

## Per-iteration update order

1. Draft chapter via the `workflow-write-chapter` pipeline (all five waves).
2. Run the four gates; revise within `max_revision_rounds` if needed.
3. Sync memory (`indexes/*.json`, entity records, `PROJECT.md`, `timelines/`).
4. Append gate outcomes and warnings to `write-loop.json`; set `next_beat`.
5. Only then increment `iteration` and evaluate stop conditions.
6. Never start drafting the next chapter while `write-loop.json` is stale for the current one.
