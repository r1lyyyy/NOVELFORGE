---
name: continuity-auditing
description: >
  Runs full-manuscript and incremental chapter continuity audits across character
  identities, ages, birthdays, physical traits, active injuries, possessions,
  locations, travel feasibility, relationships, secrets, events, chronology,
  weather, plotlines, setups, and world rules. Use when checking a chapter or
  whole novel for plot holes, contradictions, forgotten injuries, or sync drift.
  Not for adjudicating canon authority rulings (use canon-management) or tracing
  proposed retcon ripples before editing (use change-impact-analysis).
---

# Continuity Auditing

Detects factual, structural, physical, relational, epistemic, and world-rule contradictions across a novel project before they harden into plot holes. This skill pairs deterministic Python verification (`scripts/continuity-audit.py`, `scripts/validate-project.py`, `scripts/reference-check.py`) with deep narrative reading across manuscript chapters and project memory, separating genuine errors from intentional narrative choices like flashbacks, disguises, unreliable narration, and `deliberately_ambiguous` facts.

## When to use

- After drafting or revising any chapter (incremental chapter audit).
- When the user asks to "find inconsistencies in everything I've written so far" or "check my novel for plot holes."
- Before completing a novel or starting a major structural revision pass.
- After importing an existing manuscript into NOVELFORGE memory to surface pre-existing contradictions.

**When not to use:** Hand off authority adjudication and decision logging to `$canon-management`, pure epistemic secret-ledger modeling to `$knowledge-state-tracking`, deep calendar/travel/track chronology building to `$timeline-chronology`, pre-edit retcon ripple forecasting to `$change-impact-analysis`, and craft/pacing critique to `$manuscript-audit-diagnostics`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `CANON.md`, all relevant `indexes/*.json` (`characters.json`, `relationships.json`, `plotlines.json`, `events.json`, `locations.json`, `timeline.json`, `knowledge.json`, `setups.json`, `world-rules.json`), plus the target chapter(s) and referenced Markdown entity records.
- **Write / update:**
  - `continuity/audit-YYYY-MM-DD.md` (or incremental audit note) recording findings, severities, and resolved items.
  - `PROJECT.md` ("Last continuity audit" date/scope).
  - **Read-only toward prose and canon during audit:** Never silently rewrite `manuscript/chapters/` or overwrite `CANON.md` to "fix" a contradiction discovered in an audit; report every conflict with citations and route fixes through `$canon-management` or `$workflow-revise-chapter`.

## Workflow

1. **Define audit scope.** Select either **Incremental** (one target chapter + immediate neighbors `ch-(N-1)` / `ch-(N+1)` + participating entities) or **Full Manuscript** (entire project indexes + chapter sweep). Never claim a full-manuscript audit if you only read one chapter.
2. **Run deterministic validation scripts (when Python is available).** Execute project schema validation, cross-reference checking, continuity auditing, and timeline checking first so machine-verifiable errors are captured with zero blind spots.
3. **Run qualitative narrative-vs-index cross-checks.** Automated scripts check indexed metadata; prose still hides unindexed contradictions (e.g., an eye color mentioned casually in dialogue, a character holding a mug with a splinted right hand, a rainy morning turning dry two paragraphs later without elapsed time). Scan drafted prose against entity records across all audit dimensions.
4. **Filter false positives rigorously.** Before flagging an issue, check whether the discrepancy is actually:
   - A marked flashback/flash-forward (`is_flashback: true` / `is_flashforward: true`).
   - An intentional disguise, alias, or in-universe lie recorded in `indexes/knowledge.json`.
   - An unreliable narrator's distortion documented in the character/POV record.
   - A protected `deliberately_ambiguous` entry in `CANON.md`.
5. **Classify severity and authority level.** Group every real finding by severity (`Critical` / `Major` / `Minor` / `Sync Drift`) and identify whether the clash is cross-level (clear authority winner) or same-level (requires user arbitration via `$canon-management`).
6. **Persist the audit report and recommend concrete fixes.** Save the structured findings under `continuity/`, update `PROJECT.md`'s audit timestamp, and present an actionable triage list rather than vague warnings.

## Continuity audit dimensions and severity tiers

| Severity | Failure class | Concrete examples |
|----------|---------------|-------------------|
| **Critical** | Impossible physical, existential, or epistemic breaks | `confirmed_dead` character speaking in a later non-flashback scene; character in two cities at the same `timeline_order`; POV acting on a secret before `learned_at_order`; unapproved `proposed` death written as active canon |
| **Major** | Narrative, biological, or world-rule contradictions | Age/birth-year arithmetic off across chapters; forgotten severe active injury (`active_injuries`) during strenuous action; established magic/tech `forbidden_actions` broken without cost or exception; impossible travel time; abrupt relationship tone whiplash without an intervening event |
| **Minor** | Surface detail or setting drift | Contradictory clothing, scar side (left vs right), weapon/possession vanishing between scenes, season/weather jump within one continuous afternoon, minor character name spelling drift |
| **Sync Drift** | Prose and project memory out of lockstep | Chapter introduces a character, injury, location, or clue not yet logged in `indexes/*.json`; Markdown profile disagrees with its JSON entry; `plotlines.json` `last_touched_chapter` stale beyond `dormant_threshold_chapters` |

### Core audit checks (incremental vs full)

- **Incremental chapter audit:** Inspect present characters' statuses, physical traits, active injuries, possessions, starting/ending locations, knowledge boundaries, relationship states from their prior appearance, chapter date/weather continuity from `ch-(N-1)`, world rules invoked, and new setups/events synced to `indexes/`.
- **Full manuscript audit:** Add longitudinal sweeps for dormant or orphaned plotlines, unpaid setups (`status: planted` past planned payoff or missing from climax), character age progression across elapsed months/years, recurring location spatial consistency, and cross-track timeline sync.

## Gotchas

- **Trusting JSON indexes without reading the actual chapter prose** -> `continuity-audit.py` passes cleanly while Chapter 6 calls Elena's hair blonde though her profile says black -> always read prose excerpts against entity traits, injuries, and possessions; scripts only catch indexed fields.
- **Flagging flashbacks or unreliable narrators as continuity errors** -> auditor treats a pre-death memory scene as a dead-character violation or a character's lie as a factual bug -> inspect `is_flashback`, POV reliability notes, and `indexes/knowledge.json` (`mistaken` / `concealing`) before raising a Critical alert.
- **Silently "fixing" contradictions during an audit** -> agent quietly edits Chapter 3's age or overwrites `characters.json` without asking -> audits are diagnostic; same-level conflicts must be escalated via `$canon-management`.
- **Ignoring absent-character injuries or off-page time** -> auditor only checks characters in the current scene and misses that a broken wrist healed in two days or a three-week absence produced zero off-page change -> check `active_injuries` healing windows and elapsed time on every returning character.
- **Treating `Sync Drift` as a story error (or ignoring it completely)** -> conflating un-updated JSON with a real plot hole wastes user time, while leaving indexes stale breaks future audits -> separate `Sync Drift` into its own cleanup section and reconcile indexes cleanly after verifying against prose.

## Verification

- **Automated (when Python is available):**
  ```bash
  python3 scripts/validate-project.py <project-dir> --strict
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Clean exit code is `0`; exit code `1` lists concrete rule violations with entity/chapter IDs (use `--json` for machine-readable triage).
- **Manual fallback checklist (no Python available):**
  - Check every character appearing in the target chapter(s) against `indexes/characters.json` (`status`, `introduction_order`, `death_order`, `age_at_story_start`, `physical_traits`, `active_injuries`, `possessions`, `current_location`).
  - Cross-check every secret referenced in dialogue or interiority against `indexes/knowledge.json` (`learned_at_order <= chapter.timeline_order`).
  - Verify spatial/temporal transitions against `indexes/locations.json` (`travel_times_hours`) and `indexes/timeline.json`.
  - Verify active relationships (`indexes/relationships.json`), plotline touches (`indexes/plotlines.json`), setups (`indexes/setups.json`), and world rules (`indexes/world-rules.json`).

## Resources

- Read `references/audit-dimensions-checklist.md` when running a full-manuscript audit or when executing the manual fallback without Python scripts.

## Related skills

- `$canon-management`: adjudicates authority and logs `decisions/dec-NNN.md` when an audit reveals a contradiction.
- `$knowledge-state-tracking`: deep epistemic audit for accidental character omniscience and mistaken beliefs.
- `$timeline-chronology`: deep verification of dates, elapsed time, travel feasibility, and multi-track ordering.
- `$change-impact-analysis`: traces downstream fallout once the user decides how to repair an audited contradiction.
- `$foreshadowing-payoff-ledger`: resolves unpaid setups and unplanted payoffs surfaced during full audits.
