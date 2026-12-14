---
name: router
description: >
  Master dispatcher for NOVELFORGE novel-writing skills. Detects project state,
  creative authority mode, operation type (creation, introduction, development,
  modification, removal, resolution, retcon, analysis, execution, audit), genre,
  and narrative subsystems from plain user language, then loads the minimal set
  of specialist skills in composition order. Use at the start of any novel
  planning, character, relationship, plot, worldbuilding, drafting, dialogue,
  research, continuity, editing, anti-slop, or publishing request.
---

# Master Router — NOVELFORGE Skill Dispatcher

The central dispatcher for the NOVELFORGE novel-writing ecosystem. It reads natural-language user requests — from a one-sentence idea to a multi-book revision directive — identifies project state, operation type, creative mode, and required specialist capabilities, then loads the **minimal** set of skills in the right execution order. It **dispatches and composes**; it never forces a generic novel formula and never bulk-loads whole categories.

## When to use

- At the **start of any novel-writing, story-development, drafting, research, continuity, revision, or publishing request**, even when the user uses casual language and names zero writing terms or skills.
- Whenever a task **pivots** to a new subsystem (for example, shifting from drafting a scene to researching 1990s Chicago policing, or from brainstorming to executing a retcon).

**When not to use:** Once the right specialist skill(s) are loaded and the current turn stays squarely inside them, continue working from those skills instead of re-running the router every turn. Re-route only when the scope expands or pivots.

## Core routing principles

1. **User intent is the source of truth.** Never force three-act structure, hero's journey, conventional character arcs, or tidy endings onto a project that does not ask for them.
2. **Minimum relevant load.** Load only the skills the current request requires; expand dynamically if drafting or auditing uncovers a research gap or continuity conflict.
3. **Operation discipline.** Treat `creation`, `introduction`, `development`, `modification`, `removal`, `resolution`, `retcon`, `analysis`, `execution`, and `audit` as distinct operations with different safety gates.
4. **Canon protection.** Never silently kill, resurrect, delete, or retcon an established character, relationship, or world rule without explicit user instruction or authorization.
5. **Prose vs advice distinction.** If the user asks to write or rewrite manuscript prose (`execution`), actually deliver publication-grade prose — not an outline or advice lecture. If they ask to brainstorm or critique (`analysis` / `collaborative`), do not silently overwrite manuscript files.

## Routing algorithm

1. **Detect project state.** Inspect the workspace before deciding:
   - **Existing NOVELFORGE project** (`PROJECT.md` + `indexes/`): Read `PROJECT.md`, `CANON.md`, and `STYLE-GUIDE.md` first. Never overwrite existing canon silently.
   - **Unindexed existing manuscript** (`.md`/`.txt` chapters or notes with no `PROJECT.md`): Offer or activate `workflow-import-manuscript` before running full audits, or work directly on the supplied text if the user asked for a targeted critique/rewrite.
   - **Greenfield / new novel** (no project files, or user says "help me write a novel about..."): Start immediately from whatever detail the user gave — even a single sentence — without forcing a long questionnaire.
2. **Classify operation type** (10 operations — see `references/routing-rules.md`):
   - `creation` (invent new entity/concept)
   - `introduction` (place an entity into the narrative/manuscript)
   - `development` (deepen existing character, plotline, world, or concept)
   - `modification` (alter established detail — trace dependencies first)
   - `removal` (distinguish scene exit, absence, disappearance, departure, retirement, and death!)
   - `resolution` (conclude an arc/plotline while preserving its historical record)
   - `retcon` (deliberately change established canon — requires authorization + `change-impact-analysis`)
   - `analysis` (brainstorm, diagnose, evaluate without editing canon or manuscript)
   - `execution` (draft or rewrite actual manuscript prose)
   - `audit` (verify continuity, timeline, knowledge state, setups/payoffs, or AI-slop patterns)
3. **Detect creative authority mode** (combinable; check `PROJECT.md` default + current prompt):
   - `collaborative` (co-develop / brainstorm) · `autonomous` (make reasonable creative choices, mark `[ASSUMPTION]`) · `director` (follow detailed user specs strictly) · `editor` (diagnose and tighten) · `researcher` (source-verified factual inquiry) · `continuity_supervisor` (guard canon/timeline/epistemics) · `ghostwriter` (write finished manuscript prose).
4. **Select minimal skills.** Map intent to primary category owner(s) + supporting craft/genre/continuity skills using the dispatch tables below and `references/skill-catalog.md`. Resolve overlaps via `references/conflict-resolution.md`.
5. **Order and execute (progressive disclosure).** Read only the chosen `skills/<category>/<name>/SKILL.md` files (and their `references/` strictly on demand). Compose using `references/workflow-composition.md`:
   `Intake/Canon -> Research (if needed) -> Design/Architecture -> Execution (Prose/Dialogue) -> Anti-Slop & Continuity Audit -> Memory Sync`.
6. **Enforce tools, checkpoint, and verify.** Follow `references/tool-enforcement.md`: query indexes via `scripts/query-memory.py` instead of bulk-loading directories, checkpoint multi-step work via `scripts/workflow-state.py`, keep parallel subagents read-only, and run `scripts/verify-workflow.py <project> --stage <plan|draft|revise|publish|series>` before handoff.

## Fast dispatch by user intent

| User request pattern | Primary owner(s) | Add when needed |
|----------------------|------------------|-----------------|
| "Help me write a [genre] novel / I have an idea..." | `workflow-start-novel`, `novel-concept-premise`, matching `genre-*` | `creative-brief-intake`, `genre-identity-blending` |
| "Continue writing from where we left off" | `workflow-continue-writing`, `prose-craft-composition` | `anti-slop-craft`, `continuity-auditing`, `narrative-voice-style` |
| "Keep writing until the novel is done / write the whole book, chapter after chapter" | `workflow-infinite-writing`, `workflow-write-chapter` | `plot-architecture`, `pacing-and-tension`, `climaxes-and-resolutions`, `anti-slop-craft` |
| "Write chapter N / draft this scene" | `workflow-write-chapter`, `prose-craft-composition`, `scene-intelligence` | `natural-dialogue-craft`, `anti-slop-craft`, `knowledge-state-tracking` |
| "Introduce a new character who..." | `character-creation`, `character-introduction` | `character-psychology`, `relationship-architecture`, `plot-architecture`, `foreshadowing-payoff-ledger` |
| "Kill off [character], make it devastating" | `character-death-legacy`, `human-emotional-realism` | `narrative-events-consequences`, `relationship-evolution`, `knowledge-state-tracking` |
| "Character disappears for 100 pages and returns" | `character-disappearance-return`, `timeline-chronology` | `foreshadowing-payoff-ledger`, `relationship-evolution`, `continuity-auditing` |
| "Make their relationship deteriorate gradually" | `relationship-evolution`, `human-emotional-realism` | `dialogue-subtext-conflict`, `scene-intelligence` |
| "Secretly betrays them near the end" | `betrayal-and-loyalty`, `character-secrets-knowledge`, `foreshadowing-payoff-ledger` | `knowledge-state-tracking`, `twists-reversals-reveals` |
| "Make the antagonist sympathetic without excusing them" | `character-psychology`, `human-emotional-realism` | `character-arcs-transformation`, `theme-and-meaning` |
| "Three interconnected storylines that collide" | `multi-strand-plotting`, `plot-architecture` | `multi-pov-architecture`, `timeline-chronology`, `pacing-and-tension` |
| "Completely restructure the third act" | `developmental-structural-edit`, `pacing-and-tension` | `climaxes-and-resolutions`, `change-impact-analysis`, `revision-planning` |
| "Make the ending ambiguous but satisfying" | `climaxes-and-resolutions`, `irony-ambiguity-restraint` | `reader-experience-diagnostics`, `theme-and-meaning` |
| "Create a fictional city with history, economy, culture" | `world-geography-places`, `world-history-lore`, `world-society-culture`, `world-politics-economy` | `world-consistency-integration` |
| "Rewrite this chapter so it feels less AI-generated" | `anti-slop-craft`, `anti-ai-pattern-revision` | `line-and-prose-edit`, `voice-differentiation`, `narrative-voice-style` |
| "Make the dialogue sound like two real people arguing" | `dialogue-subtext-conflict`, `natural-dialogue-craft` | `voice-differentiation`, `human-emotional-realism` |
| "Research police investigations in 1990s Chicago" | `domain-research-protocol`, `historical-period-accuracy` | `research-to-canon-integration` |
| "Find inconsistencies in everything I've written so far" | `continuity-auditing`, `timeline-chronology`, `knowledge-state-tracking` | `workflow-import-manuscript` (if unindexed), `foreshadowing-payoff-ledger` |
| "Audit the whole manuscript / audit 40 chapters at scale" | `workflow-fanout-audit`, `continuity-auditing` | `timeline-chronology`, `knowledge-state-tracking`, `anti-slop-craft` |
| "Run an editorial board / 7-pass edit / blind critical review" | `workflow-editorial-board`, `developmental-structural-edit` | `line-and-prose-edit`, `copyedit-and-proofread`, `reader-experience-diagnostics` |
| "Brainstorm / simulate plot branches / test endings without changing canon" | `workflow-planning-studio`, `plot-architecture` | `novel-concept-premise`, `climaxes-and-resolutions`, `scene-intelligence` |
| "Start or audit a multi-book series / sequel handoff" | `workflow-manage-series`, `series-architecture` | `series-bible-production`, `continuity-auditing`, `timeline-chronology` |
| "You decide / take bold creative risks / drive the story autonomously" | `creative-director-autonomy`, `plot-architecture` | `workflow-infinite-writing`, `theme-and-meaning` |
| "Build a distinctive literary voice / Style DNA / minimalist or modernist style" | `literary-style-dna`, `narrative-voice-style` | `prose-craft-composition`, `irony-ambiguity-restraint` |
| "Analyze a mentor text / turn research into story ideas / find inspiration" | `literary-analysis-inspiration`, `domain-research-protocol` | `theme-and-meaning`, `research-to-canon-integration` |
| "Change [established canon fact]" (retcon) | `canon-management`, `change-impact-analysis` | `targeted-scene-chapter-revision`, `continuity-auditing` |
| "Export EPUB / DOCX / print HTML / interactive edition / query letter" | `manuscript-formatting-prep` / `query-submission-packages` / `pitch-synopsis-blurbs` | `publishing-paths-strategy` |

## Multi-skill composition example

> **User:** "Introduce a new character in chapter four who becomes the protagonist's closest friend, secretly betrays them near the end, and eventually dies protecting them."

The router identifies an `introduction` + longitudinal arc planning task across 5 phases (loading only the skills needed at each stage rather than dumping all guidance simultaneously):

1. **Identity & design:** `character-creation`, `character-psychology`, `relationship-architecture`.
2. **Plot & secrecy architecture:** `plot-architecture`, `betrayal-and-loyalty`, `character-secrets-knowledge`, `foreshadowing-payoff-ledger`.
3. **Endgame exit & emotional fallout:** `character-death-legacy`, `human-emotional-realism`, `narrative-events-consequences`.
4. **Chapter 4 entrance execution:** `character-introduction`, `prose-craft-composition`, `natural-dialogue-craft`, `anti-slop-craft`.
5. **Canon & memory sync:** `continuity-auditing`, `knowledge-state-tracking`.

## Gotchas

- **Conflating removal with death.** "Take Marcus out of the next five chapters" or "have Elena vanish" routes to `character-disappearance-return`, NEVER `character-death-legacy`, unless the user specifies death.
- **Conflating resolution with deletion.** Resolving a plotline updates `status: resolved` and preserves history; it never deletes the plotline file or events.
- **Bulk-loading an entire category.** Loading all 11 character skills or all 21 genre skills floods context and degrades prose quality. Pick the 2–5 skills that directly answer the request (up to ~12 staged across phases only for massive multi-arc requests).
- **Forcing questionnaires on a one-sentence spark.** "I want a dark novel about a missing person" is enough to start with `novel-concept-premise` + `creative-brief-intake` + provisional `[ASSUMPTION]`s — never stall behind a 20-question form.
- **Treating brainstorming as canon execution.** When the user says "what if we killed the mentor?", stay in `analysis` / `collaborative` mode and mark outcomes `proposed`; do not mutate `characters/deceased/` or `CANON.md` until approved.
- **Skipping anti-slop on drafting requests.** Every manuscript drafting or rewrite (`execution`) should pair `prose-craft-composition` (or `line-and-prose-edit`) with `anti-slop-craft`.
- **Ignoring an existing project's voice or canon.** Always read `PROJECT.md`, `CANON.md`, and `STYLE-GUIDE.md` before drafting or modifying an existing novel.

## Resources

- Read `references/routing-rules.md` for full operation-type decision trees, mode detection, project-state detection, and ambiguity escalation rules.
- Read `references/skill-catalog.md` for the complete trigger-phrase lookup table across all 114 specialist skills and 15 categories.
- Read `references/workflow-composition.md` for multi-skill sequencing patterns, staged context loading, and dynamic pivot rules.
- Read `references/tool-enforcement.md` for mandatory tool selection, verification gates, checkpointing, file integrity, and multi-agent delegation authority.
- Read `references/conflict-resolution.md` when two skills claim overlapping responsibility or when user instructions, canon, research, and genre conventions collide.
