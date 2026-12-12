---
name: workflow-start-novel
description: >
  Orchestrates starting a brand-new novel end to end from any spark — a single
  sentence, a partial premise, or a full creative brief. Interprets user intent
  and creative authority mode, builds only the foundations actually needed,
  scaffolds the persistent project directory (via scripts/init-project.py or
  manual creation), seeds initial records, optionally sketches structure, and
  moves into drafting when appropriate. Not for ingesting an existing draft (use
  workflow-import-manuscript) or resuming a project (use workflow-continue-writing).
---

# Workflow: Start Novel

Takes a writer smoothly from *any* starting point — one mood-driven sentence, a messy half-page pitch, or a ten-page bible — to an initialized, canon-clean NOVELFORGE novel project ready for planning or Chapter 1 drafting. This workflow prevents two opposite failure modes: stalling a writer behind an exhausting 20-question intake questionnaire, and jumping blindly into prose without locking core creative intent, voice boundaries, and persistent memory.

## When to use

- When the user wants to start a new novel from scratch ("help me write a dark crime novel about...", "I have an idea for a fantasy trilogy", or supplying a multi-page creative brief).
- When no NOVELFORGE project directory (`PROJECT.md` + `indexes/`) exists yet for the story and the user is not importing an already-drafted manuscript.

**When not to use:** Hand off importing existing manuscript prose or unorganized draft chapters to `$workflow-import-manuscript`, resuming an already-initialized novel to `$workflow-continue-writing`, deep standalone premise brainstorming without project setup to `$novel-concept-premise`, and drafting subsequent chapters in an active project to `$workflow-write-chapter`.

## Inputs and project memory

- **Read first:** The user's prompt, any attached notes or brief files, and the workspace directory to confirm no conflicting project directory already exists.
- **Write / update (creating the new novel directory `<novel-slug>/`):**
  - Core anchors: `PROJECT.md`, `CREATIVE-BRIEF.md` (preserving user's original intent verbatim alongside structured takeaways), `CANON.md`, `STYLE-GUIDE.md`, `STORY-BIBLE.md`.
  - Initial directories & synchronized `indexes/*.json` (scaffolded deterministically via `scripts/init-project.py` or created manually to match `shared/project-schema/project-layout.md`).
  - Only the starter entity files warranted by the user's input (`characters/active/char-*.md`, `relationships/rel-*.md`, `plotlines/plot-*.md`, `world/*/`, `timelines/master-timeline.md`, optional `outlines/`).
  - `manuscript/chapters/ch-001.md` **only** if the user asked to start drafting immediately or approves moving into Chapter 1.

## Workflow

1. **Interpret user intent without interrogation.** Invoke `$creative-brief-intake` (for rich/messy notes) or `$novel-concept-premise` (for a short spark). Extract four signals immediately:
   - **Hard user constraints (Level 1 canon):** Genre/subgenres, POV/tense if stated, premise, tone, taboo/anti-tropes, length/series ambition, explicit ambiguities.
   - **Creative authority mode:** Infer `collaborative`, `autonomous`, `director`, `ghostwriter`, etc. (default `collaborative` if discussing, `autonomous` + `ghostwriter` if user says "just start writing Chapter 1").
   - **Chronology mode:** Default `relative` unless the user specifies calendar years or historical dates (`absolute` / `hybrid`).
   - **Blocking vs non-blocking gaps:** Ask at most 1–3 crisp questions ONLY when an ambiguity would fundamentally derail tone, POV, or premise; otherwise make smart provisional choices tagged `[ASSUMPTION]` (`tentative_canon`).
2. **Develop only the foundations the story currently needs.** Load only the minimal relevant skills:
   - Genre contract & blending -> `$genre-identity-blending` + 1–2 matching `genre-*` skills.
   - Thematic tension (if foregrounded) -> `$theme-and-meaning`.
   - Scope or series architecture (if trilogy/series or pacing plan requested) -> `$novel-roadmap-scope` / `$series-architecture`.
   - Never impose three-act structure, hero's journey, or exhaustive worldbuilding bibles if the user is a discovery writer (`pantser`) or wants an experimental/literary form.
3. **Scaffold the persistent novel project.**
   - **Automated (when Python is available):** Run `python3 scripts/init-project.py <target-dir> --title "<Title>" --genre "<primary-genre>"` (verify CLI flags with `--help` first).
   - **Manual fallback:** Create the full directory layout (`manuscript/{chapters,scenes,archived}`, `characters/{active,absent,deceased,archive}`, `relationships`, `plotlines`, `events`, `world/{geography,history,culture,politics,organisations,rules}`, `timelines`, `research`, `continuity`, `outlines`, `revisions`, `decisions`, `indexes`) and seed empty valid JSON indexes (`schema_version: "1.0.0"`).
4. **Populate core anchors and initial records.**
   - Save the user's raw brief cleanly in `CREATIVE-BRIEF.md` (never silently rewrite their vision).
   - Lock established facts in `CANON.md` and register any intentional unknowns under `deliberately_ambiguous`.
   - Set `STYLE-GUIDE.md` (POV, tense, psychic distance, diction, anti-slop discipline) matching the user's stated taste and genre register.
   - Create starter characters (`$character-creation`), core relationships (`$relationship-architecture`), primary plotline(s) (`$plot-architecture`), and essential setting/rules (`world/`) — clearly tagging established user details `canon` and agent-filled gaps `tentative_canon` (`[ASSUMPTION]`) listed in `PROJECT.md`.
5. **Handle optional structure cleanly.** Only create `outlines/` if the user requested an outline or roadmap (`$narrative-frameworks` or `$nonlinear-experimental-structure`). For discovery writers, create only a light opening-situation anchor so drafting stays alive.
6. **Transition cleanly to next step.**
   - If the user asked to draft right away -> hand directly into `$workflow-write-chapter` for `ch-001.md`.
   - If the user is in `collaborative` mode -> present the scaffolded foundation, list `[ASSUMPTION]` items for quick confirmation, and offer clear next moves (refine cast/world, sketch rough roadmap, or write Chapter 1).

## Entry-state decision rules

| Starting input | Mode & pacing rule | Foundation depth before Chapter 1 |
|----------------|--------------------|-----------------------------------|
| **One-sentence spark** ("a noir mystery on a melting Arctic station") | Propose 1 focused interpretation (or 2 contrasting tonal angles if genuinely open); do not demand 20 answers | Lean: `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, protagonist + 1–2 key cast, core setting, central hook |
| **Detailed brief / notes** (1–10 pages of characters, lore, plot) | Respect every stated fact as Level 1 `canon`; never overwrite or "improve away" user specifics | Comprehensive indexing of supplied cast, relationships, world rules, and explicit open questions |
| **"Just start writing Chapter 1"** | Switch to `autonomous` + `ghostwriter`; scaffold lean project first so Chapter 1 already has persistent memory | Minimal viable canon + clear `[ASSUMPTION]` list in `PROJECT.md`, then invoke `$workflow-write-chapter` immediately |
| **Series / trilogy pitch** | Add `$series-architecture`; separate Volume 1 scope from multi-book arc threads | Project folder for Book 1 plus explicit series-level arc anchors in `STORY-BIBLE.md` and `CANON.md` |

## Gotchas

- **Questionnaire paralysis on a one-sentence idea** -> asking 15 intake questions kills creative energy before a single file or paragraph exists -> build momentum from what the user gave, flag 2–4 clean `[ASSUMPTION]`s, and let the user steer by reacting to concrete material.
- **Overwriting `CREATIVE-BRIEF.md` with AI reinterpretation** -> losing the author's original phrasing blurs what the user wanted versus what the agent invented -> preserve original user intent verbatim in `CREATIVE-BRIEF.md` and separate agent proposals cleanly.
- **Forcing three-act outlines on discovery or experimental writers** -> generating a rigid 15-beat sheet when the user asked for a quiet character study or wants to discover the plot by writing -> treat `outlines/` as strictly optional.
- **Silently locking provisional assumptions as `canon`** -> tagging agent-invented character names, calendar years, or backstories `canon` tricks future sessions into treating guesses as immutable law -> mark all agent-filled gaps `tentative_canon` (`[ASSUMPTION]`) until confirmed.
- **Drafting Chapter 1 before scaffolding `STYLE-GUIDE.md` and `indexes/`** -> leaves the project unindexed from day one -> scaffold the lightweight directory and starter indexes *before* handing off to `$workflow-write-chapter`.

## Verification

- **Automated (when Python is available):**
  ```bash
  python3 scripts/validate-project.py <project-dir> --strict
  ```
  Confirm exit code `0`: all required top-level files exist, all 9 JSON indexes parse with valid schemas and controlled enums, and every indexed `file` path resolves.
- **Manual fallback checklist:**
  - `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `STYLE-GUIDE.md`, and `STORY-BIBLE.md` all exist and agree on POV, tense, genre, and `chronology_mode`.
  - User-supplied facts are `canon`; agent-filled starter choices are `tentative_canon` and listed in `PROJECT.md`.
  - No unsolicited calendar dates were invented if the user left dates unspecified (`chronology_mode: relative`).
  - Stable IDs (`char-*`, `rel-*`, `plot-*`, `loc-*`) follow lowercase kebab-case conventions.

## Resources

- Read `references/intake-to-scaffold-branches.md` for detailed branching recipes across four common starting scenarios (one-sentence spark, medium pitch, large bible, and immediate Chapter 1 drafting).

## Related skills

- `$creative-brief-intake`: parses messy briefs and separates hard canon from provisional assumptions.
- `$novel-concept-premise`: sharpens a raw premise, central tension, and story promise.
- `$workflow-write-chapter`: receives the handoff when moving from setup into drafting Chapter 1.
- `$workflow-import-manuscript`: handles the alternate entry path when the user already has drafted chapters.
- `$canon-management`: governs `CANON.md` anchors and `deliberately_ambiguous` protections from day one.
