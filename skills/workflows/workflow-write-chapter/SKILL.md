---
name: workflow-write-chapter
description: >
  Orchestrates end-to-end novel chapter drafting: selectively reads project
  memory, verifies chapter purpose, neighbors, cast states, injuries, knowledge
  boundaries, relationships, timeline, location, and active plotlines; drafts
  prose using prose-craft-composition and natural-dialogue-craft; runs anti-slop
  and continuity audits; syncs all Markdown records and indexes/*.json; and
  reports updates and open threads. Not for revising an existing chapter (use
  workflow-revise-chapter) or cross-session warmup (use workflow-continue-writing).
---

# Workflow: Write Chapter

Executes the complete, disciplined production pipeline for drafting a new novel chapter so every page lands with authentic literary voice while keeping long-horizon continuity airtight. This workflow enforces **selective context loading** (never dumping an entire 100,000-word novel directory into context), pairs publication-grade drafting with mandatory anti-slop and continuity gates, and leaves persistent project memory 100% synchronized when the chapter finishes.

## When to use

- When the user asks to write or draft the next chapter (e.g., "Write Chapter 4", "Draft the harbor confrontation chapter", "Write the opening chapter").
- When handed off from `$workflow-start-novel`, `$workflow-continue-writing`, or `$workflow-character-lifecycle` to execute a new `manuscript/chapters/ch-NNN.md`.

**When not to use:** Hand off editing or rewriting an already-drafted chapter to `$workflow-revise-chapter` (or `$targeted-scene-chapter-revision`), resuming across a session break when state hasn't been reconstructed yet to `$workflow-continue-writing`, pure brainstorming/outlining of beats without prose execution to `$scene-intelligence` / `$plot-architecture`, and non-project prose rewrites to `$prose-craft-composition` + `$anti-slop-craft`.

## Inputs and project memory

- **Read selectively (NEVER bulk-load the whole project directory):**
  1. Anchors: `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`.
  2. Immediate narrative neighborhood: `manuscript/chapters/ch-(N-1).md` (full text for emotional/sensory/voice carryover), plus `outlines/` or chapter card for `ch-N` if one exists.
  3. Filtered index slices: `indexes/timeline.json` (last 2–3 entries), `indexes/characters.json` (only participating + mentioned characters), `indexes/relationships.json` (pairs present), `indexes/knowledge.json` (facts touching participating characters at target `timeline_order`), `indexes/plotlines.json` (active/intersecting threads), `indexes/setups.json` (due payoffs or planned plants), `indexes/locations.json` (chapter setting + travel from prior location), `indexes/world-rules.json` (if speculative/procedural rules apply).
  4. Specific Markdown profiles (`characters/*/char-*.md`, `relationships/rel-*.md`, `world/*/`) ONLY for entities active in this chapter.
- **Write / update after drafting:**
  - `manuscript/chapters/ch-NNN.md` (structured YAML header + finished prose).
  - Updated entity Markdown records (`characters/`, `relationships/`, `plotlines/`, `events/evt-*.md`, `world/` if new places/rules emerged).
  - Synchronized `indexes/*.json` (`timeline.json`, `events.json`, `characters.json`, `relationships.json`, `plotlines.json`, `knowledge.json`, `setups.json`, `locations.json` as touched).
  - `timelines/master-timeline.md`, `PROJECT.md` (`current_chapter`, open `[ASSUMPTION]`s, audit status), and `revisions/change-log.md` if consequential status shifts occurred.

## Workflow

1. **Wave 1 — Selective context & pre-draft contract check.**
   - Read the selective context set above.
   - Verify **chapter purpose** (via `$scene-intelligence`): what shifts from start to finish (plot position, knowledge, relationship balance, emotional weather, atmosphere, or thematic pressure — quiet/atmospheric chapters are valid if purposeful).
   - Lock **hard continuity rails** before writing a sentence:
     - Exact POV character, tense, and voice signature (`STYLE-GUIDE.md` + `$narrative-voice-style`).
     - Exact `timeline_order`, `relative_time` / `date` (never invent dates in `relative` mode), elapsed hours & travel feasibility from `ch-(N-1)`, weather/light carryover.
     - Participating characters' `status`, `active_injuries`, `possessions`, `current_location`, and **epistemic whitelist** from `indexes/knowledge.json` (`learned_at_order <= timeline_order`).
     - Active relationship states and emotional carryover from their last on-page appearance.
   - If the chapter depends on unverified real-world/historical facts -> pivot dynamically to `$domain-research-protocol` / `$historical-period-accuracy` before drafting.
   - If the chapter requires an irreversible canon action (killing an established character, major retcon) not yet authorized -> HALT and confirm via `$canon-management`.
2. **Wave 2 — Publication-grade drafting.**
   - Compose the full chapter prose using `$prose-craft-composition`, `$natural-dialogue-craft` (plus `$dialogue-subtext-conflict` / `$group-conversation-staging` / `$description-atmosphere-tone` / matching `genre-*` skill only if active in this chapter).
   - Write complete, immersive prose in the project's established voice — never substitute beat summaries, placeholder brackets (`[insert argument here]`), or meta-commentary unless the user explicitly asked for an outline.
   - Honor physical continuity on the page: active injuries impede motion, missing items stay missing, unaware characters never telegraph secrets, and distinct characters keep distinct speech cadences (`$voice-differentiation`).
3. **Wave 3 — Craft & anti-slop pass (before finalizing).**
   - Review the drafted chapter through `$anti-slop-craft` (and `$anti-ai-pattern-revision` if uniform rhythm, stacked triads, forced profundity, or stock emotional phrasing crept in).
   - Run `python3 scripts/prose-audit.py <project-dir>/manuscript/chapters/ch-NNN.md` when Python is available to inspect measurable surface indicators (sentence-length variance, stock phrases, repetitive openings, adverb clusters, formulaic closings). Revise structurally where prose feels generic — without flattening the author's chosen `STYLE-GUIDE.md` register.
4. **Wave 4 — Incremental continuity & epistemic verification.**
   - Run `$continuity-auditing`, `$knowledge-state-tracking`, and `$timeline-chronology` checks against the drafted chapter: check every trait, injury, possession, location move, age mention, secret reference, travel window, and world rule.
   - Fix any objective continuity slip in the draft *before* committing records. If drafting revealed a genuine canon clash with an earlier chapter, halt and escalate via `$canon-management`.
5. **Wave 5 — Persistent memory synchronization.**
   - Write `manuscript/chapters/ch-NNN.md` with complete YAML frontmatter (`id`, `sequence_index`, `timeline_order`, `pov_character`, `tense`, `date`, `relative_time`, `primary_location`, `is_flashback`, `present_characters`, `plotlines_advanced`, `canon_status`).
   - Log new canonical events (`events/evt-*.md` + `indexes/events.json`), update character state (`last_appearance_chapter`, `current_location`, `active_injuries`, `possessions`, lifecycle transitions), update `indexes/relationships.json`, `indexes/knowledge.json` (new `learned_at_order` transitions), `indexes/setups.json` (new plants or payoffs), `indexes/plotlines.json` (`last_touched_chapter`), `indexes/timeline.json`, `timelines/master-timeline.md`, and `PROJECT.md`.
   - Run deterministic scripts (`validate-project.py`, `continuity-audit.py`, `timeline-check.py`) to confirm clean sync.
6. **Report cleanly to the user.** Present the chapter (or file location per user preference) followed by a compact, scannable **Post-Chapter Sync Brief**: canon facts added, provisional `[ASSUMPTION]`s introduced, relationship/knowledge/injury updates, script verification outcome, and open narrative threads for the next chapter.

## Key pipeline discipline rules

- **Staged skill loading:** Never load 15 skills simultaneously at Step 1. Load continuity/scene context in Wave 1, prose/dialogue/genre craft in Wave 2, and anti-slop/continuity auditors in Waves 3–4.
- **No silent irreversible twists:** Even in `autonomous` mode, never kill an established character, destroy a core setting, or invent a major unrequested betrayal without either prior user authorization or pausing to propose it first.
- **Keep prose and metadata separated:** Editorial notes, `[ASSUMPTION]` flags, and continuity summaries belong in the handoff brief and `PROJECT.md` — NEVER leaked inside the manuscript chapter prose body.

## Gotchas

- **Bulk-loading the entire novel folder before drafting** -> floods context with irrelevant distant characters and subplots, causing voice flattening and missed local details -> follow the selective read manifest strictly (anchors + `ch-(N-1)` + filtered index slices).
- **Forgetting to sync `indexes/*.json` after writing prose** -> Chapter 4 injures Elena's arm and reveals a secret, but `characters.json` and `knowledge.json` stay untouched, so Chapter 5 forgets the cast and leaks the secret -> never close a drafting turn before syncing all touched indexes and running `validate-project.py`.
- **Voice drift into generic LLM cadence** -> prose starts sounding smooth, symmetrical, and over-explained despite `STYLE-GUIDE.md` -> always run the Wave 3 `$anti-slop-craft` + `prose-audit.py` pass and check cadence directly against the last two pages of `ch-(N-1).md`.
- **Resolving tension prematurely with tidy chapter endings** -> ending every chapter on an aphoristic "everything was about to change" summary sentence -> verify the closing beat via `$scene-intelligence` and `$anti-slop-craft` so the chapter exits on concrete action, image, or unresolved weight.
- **Resetting emotional carryover at chapter boundaries** -> characters act emotionally reset on page 1 of Chapter 6 after a shattering Chapter 5 argument -> read the final scenes of `ch-(N-1).md` and participating `relationships/rel-*.md` immediately before drafting.

## Verification

- **Automated (when Python is available):**
  ```bash
  python3 scripts/prose-audit.py <project-dir>/manuscript/chapters/ch-NNN.md
  python3 scripts/validate-project.py <project-dir> --strict
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  ```
- **Manual fallback checklist:**
  - Chapter matches `STYLE-GUIDE.md` POV, tense, psychic distance, and voice of `ch-(N-1).md`.
  - Zero epistemic omniscience leaks; active injuries, possessions, location, weather, and relationship carryover hold throughout.
  - Anti-slop review checked for clichés, stacked triads, emotional labeling, uniform sentence rhythm, and tidy wrap-up closings.
  - All new events, setups, knowledge shifts, and character updates are persisted in `indexes/*.json` and `PROJECT.md`.

## Resources

- Read `references/chapter-pipeline-checklist.md` for the exact pre-draft selective read manifest and post-draft file-by-file memory synchronization table.

## Related skills

- `$prose-craft-composition`: owns sentence-level prose composition, rhythm, cadence, and literary economy during Wave 2.
- `$natural-dialogue-craft`: owns realistic spoken rhythm, subtext, and beats during Wave 2.
- `$anti-slop-craft`: owns Wave 3 stylistic authenticity auditing and structural de-slopping.
- `$continuity-auditing`: owns Wave 4 incremental verification of traits, injuries, world rules, and indexes.
- `$workflow-continue-writing`: handles cross-session state reconstruction before handing into this pipeline.
- `$workflow-revise-chapter`: handles surgical edits once a chapter already exists.
