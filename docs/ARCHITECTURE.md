# NOVELFORGE Architecture

## Contents

- [Design philosophy](#design-philosophy)
- [System layers](#system-layers)
- [Progressive disclosure and routing](#progressive-disclosure-and-routing)
- [Skill taxonomy](#skill-taxonomy)
- [Persistent novel project memory](#persistent-novel-project-memory)
- [Canon authority hierarchy](#canon-authority-hierarchy)
- [Canon dependency graph](#canon-dependency-graph)
- [Deterministic verification layer](#deterministic-verification-layer)
- [Graceful degradation and portability](#graceful-degradation-and-portability)

## Design philosophy

NOVELFORGE is a modular ecosystem of portable [Agent Skills](https://agentskills.io) that equips an AI agent to operate as a full novel-development studio — novelist, creative director, story architect, character psychologist, worldbuilder, dialogue specialist, researcher, continuity supervisor, developmental editor, line editor, and manuscript packager.

Five non-negotiable principles govern every component:

1. **User intent is the source of truth.** Never impose three-act templates, hero's journeys, conventional arcs, or neat resolutions onto a work that rejects them.
2. **Progressive disclosure conserves context.** Only `name` + `description` metadata are preloaded; the router selects the minimal set of specialist `SKILL.md` files for the current task, and deep `references/` load only when a branch needs them.
3. **Persistent memory beats conversation memory.** Long novels outlive single sessions. All canonical facts, character lifecycles, relationships, knowledge states, timelines, setups/payoffs, and change logs live in plain Markdown + JSON files inside the user's novel directory.
4. **Operation types are distinct.** Creating, introducing, developing, modifying, removing, resolving, retconning, analyzing, executing (drafting prose), and auditing follow different safety and canon rules. Removing a character from a scene is not killing them; resolving a plotline is not deleting its history.
5. **Authentic literary craft over AI polish.** Anti-slop and anti-AI-pattern systems are built into prose drafting and editing workflows, prioritizing specificity, human psychology, voice differentiation, and editorial honesty.

## System layers

```text
+-------------------------------------------------------------------+
| 1. Master Router (router/SKILL.md + router/references/)           |
|    Intent -> Operation Type -> Mode -> Minimal Skill Composition  |
+-------------------------------------------------------------------+
                                |
                                v
+-------------------------------------------------------------------+
| 2. Specialist Skill Ecosystem (skills/<category>/<skill-name>/)   |
|    114 independently loadable skills across 15 categories         |
+-------------------------------------------------------------------+
                                |
                                v
+-------------------------------------------------------------------+
| 3. Shared Schemas, Standards & Templates (shared/, templates/)    |
|    Controlled vocabularies, JSON schemas, rubrics, starter files  |
+-------------------------------------------------------------------+
                                |
                                v
+-------------------------------------------------------------------+
| 4. Persistent Novel Project Memory (<user-novel>/)                |
|    Markdown records + synchronized JSON indexes + change logs     |
+-------------------------------------------------------------------+
                                |
                                v
+-------------------------------------------------------------------+
| 5. Deterministic Verification Scripts (scripts/)                  |
|    Skill validator, project validator, continuity/timeline/prose  |
+-------------------------------------------------------------------+
```

## Progressive disclosure and routing

1. **Preloaded layer:** The agent sees only each skill's `name` and `description`.
2. **Dispatch layer:** `router/SKILL.md` reads the user's natural-language request and inspects the workspace for an existing NOVELFORGE project (`PROJECT.md` + `indexes/`), raw manuscript files, or a greenfield start.
3. **Classification:** The router extracts four orthogonal signals:
   - **Project state:** greenfield, existing NOVELFORGE project, or unindexed existing manuscript (import candidate).
   - **Operation type:** `creation`, `introduction`, `development`, `modification`, `removal`, `resolution`, `retcon`, `analysis`, `execution`, or `audit`.
   - **Creative authority mode:** `collaborative`, `autonomous`, `director`, `editor`, `researcher`, `continuity_supervisor`, or `ghostwriter` (combinable).
   - **Domain & genre signals:** character, relationship, plot, structure, worldbuilding, prose, dialogue, research, continuity, literary technique, editing, genre, publishing, or end-to-end workflow.
4. **Minimal selection & composition:** The router chooses the smallest skill set that covers the request, assigns an owner on overlapping domains (`router/references/conflict-resolution.md`), orders execution (`router/references/workflow-composition.md`), and loads only those `SKILL.md` bodies.
5. **Dynamic expansion:** If drafting reveals a need for factual verification or a canon contradiction, the agent loads the needed `research/` or `continuity/` skill on demand without re-loading unrelated categories.

## Skill taxonomy

NOVELFORGE organizes **114 specialist skills** plus **1 master router** (115 total) across 15 domain categories:

| Category | Directory | Count | Core responsibility |
|----------|-----------|------:|---------------------|
| Foundations | `skills/foundations/` | 6 | Concept, brief intake, genre blending, theme, scope/roadmaps, series architecture |
| Characters | `skills/characters/` | 11 | Creation, psychology, introduction, arcs, voice, secrets/knowledge, physical state, absence/return, death/legacy, POV/reliability, emotional realism |
| Relationships | `skills/relationships/` | 5 | Independent relationship records, organic evolution, betrayal/loyalty, toxic/power dynamics, group dynamics & triangles |
| Plot | `skills/plot/` | 8 | Plot architecture, multi-strand braiding, mystery/suspense/intrigue, twists/reversals, foreshadowing/payoff ledger, events & consequences, climaxes/endings, scene intelligence |
| Structure | `skills/structure/` | 5 | Optional narrative frameworks, nonlinear/experimental forms, multi-POV architecture, pacing/tension, reader experience diagnostics |
| Worldbuilding | `skills/worldbuilding/` | 6 | Geography/places, history/lore, society/culture, politics/economy, fictional systems/rules, seamless world consistency |
| Prose | `skills/prose/` | 6 | Prose composition, narrative voice/style, description/atmosphere/tone, anti-slop craft, anti-AI-pattern revision, voice differentiation |
| Dialogue | `skills/dialogue/` | 4 | Natural dialogue, subtext/conflict/arguments, group conversation staging, dialect & multilingual speech |
| Research | `skills/research/` | 3 | Source-verified research protocol, historical/period accuracy, research-to-canon integration |
| Continuity | `skills/continuity/` | 5 | Canon management, continuity auditing, knowledge-state tracking, timeline chronology, change-impact analysis |
| Literary Techniques | `skills/literary-techniques/` | 4 | Imagery/metaphor/symbolism, irony/ambiguity/restraint, interiority & free indirect discourse, framing/epistolary/intertext |
| Editing | `skills/editing/` | 6 | Developmental/structural edit, line/prose edit, copyedit/proofread, targeted scene/chapter revision, manuscript audit, revision planning |
| Genre | `skills/genre/` | 21 | Specialist craft and reader contracts across 37+ genres and subgenres |
| Publishing | `skills/publishing/` | 5 | Formatting/ebook/print prep, pitch/synopsis/blurbs, query/submission packages, publishing paths strategy, series bible production |
| Workflows | `skills/workflows/` | 9 | End-to-end orchestration for starting, continuing, drafting chapters, character lifecycles, revising chapters, importing manuscripts, completing novels, and unattended infinite-loop drafting, and parallel fan-out audits |

## Persistent novel project memory

Every novel lives in a portable, human-readable directory containing Markdown records paired with machine-validated JSON indexes:

- **Top-level anchors:** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `STYLE-GUIDE.md`, `STORY-BIBLE.md`.
- **Manuscript files:** `manuscript/chapters/ch-NNN.md` (with structured YAML metadata header + prose body), `manuscript/scenes/`, `manuscript/archived/`.
- **Entity records:** `characters/{active,absent,deceased,archive}/char-*.md`, `relationships/rel-*.md`, `plotlines/plot-*.md`, `events/evt-*.md`, `world/{geography,history,culture,politics,organisations,rules}/`, `timelines/`, `research/res-*.md`.
- **Governance & audit records:** `continuity/`, `outlines/`, `revisions/` (change log + `chg-*.md`), `decisions/dec-*.md`.
- **Synchronized JSON indexes (`indexes/`):** `characters.json`, `relationships.json`, `plotlines.json`, `events.json`, `locations.json`, `timeline.json`, `knowledge.json`, `setups.json`, `world-rules.json`.

Every entity uses a permanent, immutable kebab-case ID (`char-*`, `rel-*`, `plot-*`, `evt-*`, `loc-*`, `org-*`, `rule-*`, `sec-*`, `setup-*`, `ch-*`, `sc-*`, `res-*`, `dec-*`, `chg-*`). Names, aliases, and statuses change freely; IDs never change, preserving historical continuity across retcons, name changes, and deaths.

## Canon authority hierarchy

When sources disagree, NOVELFORGE applies a strict 7-level hierarchy (1 = highest):

1. Explicit current user instruction
2. Explicit user-approved canon changes (`decisions/dec-*.md`)
3. Established project canon (`CANON.md`, canonical records & `indexes/` with `canon_status: canon`)
4. Previously written manuscript content (`manuscript/chapters/`)
5. Approved project plans and outlines (`outlines/`, `STORY-BIBLE.md`)
6. Tentative proposals (`canon_status: tentative_canon` or `proposed`)
7. Agent-generated suggestions

Two conflicting records at the **same authority level** are never silently overwritten; the agent halts the conflicting update, flags both sources with file paths, and asks the user to arbitrate.

## Canon dependency graph

Consequential edits propagate along directed dependency edges:

```text
Characters ──► Relationships ──► Events ──► Plotlines ──► Chapters/Scenes
     │                               │            │              │
     ▼                               ▼            ▼              ▼
 Knowledge Ledger              Timeline     Setups/Payoffs   Worldbuilding/Rules
```

Before executing any `modification`, `removal`, or `retcon`, the agent traces downstream nodes (via `change-impact-analysis` and `scripts/continuity-audit.py`) and logs a change record (`revisions/chg-NNN.md`).

## Deterministic verification layer

All validation scripts live in `scripts/`, use Python 3.10+ standard library only, never call external APIs or networks, and support `--json` and `--strict` flags with standardized exit codes (`0` clean, `1` issues found, `2` usage/path error):

- `scripts/validate-skills.py` — validates every `SKILL.md`, frontmatter, unique names, local links, `agents/openai.yaml`, `.claude-plugin/marketplace.json`, router coverage, and catalog counts.
- `scripts/validate-project.py` — validates a novel project directory, required files, JSON index schemas, enum values, ID formats, and Markdown/index synchronization.
- `scripts/continuity-audit.py` — detects character pre-introduction appearances, dead-character violations, age mismatches, contradictory physical traits, forgotten active injuries, knowledge omniscience, impossible simultaneous locations, relationship drift, orphaned plotlines, unplanted/unpaid setups, world-rule violations, and unapproved proposals masquerading as canon.
- `scripts/timeline-check.py` — checks absolute/relative chronology ordering, elapsed-time consistency, travel-time feasibility, flashback/flash-forward markers, and chapter sequencing.
- `scripts/reference-check.py` — checks all cross-references across both the NOVELFORGE repo and a novel project directory.
- `scripts/prose-audit.py` — deterministic stylistic analyzer flagging AI-slop lexical clusters, repetitive sentence openings/lengths, stacked triads, weak intensifiers, formulaic ending tropes, and flat dialogue-tag patterns.
- `scripts/init-project.py` — deterministically initializes a new NOVELFORGE novel project directory from `templates/novel-project/`.
- `scripts/generate-catalog.py` — regenerates `docs/SKILL-CATALOG.md` and verifies catalog synchronization across `README.md`, `router/references/skill-catalog.md`, and `.claude-plugin/marketplace.json`.
- `scripts/run-routing-tests.py` — runs the routing benchmark suite (`tests/routing/routing-cases.json`) deterministically offline against skill metadata and routing rules, with optional external LLM judge support.

## Graceful degradation and portability

NOVELFORGE requires zero databases, zero external APIs, and zero proprietary agent runtimes.

- **Full tooling available (file I/O + Python + web search):** Agents scaffold projects with `init-project.py`, verify research against primary sources, and run all deterministic Python auditors after drafting and editing.
- **No shell/Python available (file I/O only):** Every skill includes manual checklist equivalents of the script checks so the agent still enforces continuity, knowledge state, timeline, and anti-slop discipline using ordinary Markdown/JSON file reads.
- **No web search available:** `domain-research-protocol` grades uncertain real-world facts as `uncertain` or `reasonable_inference`, logs explicit `[VERIFY]` markers in `research/`, and never fabricates citations or certainty.
