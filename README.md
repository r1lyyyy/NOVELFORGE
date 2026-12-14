<div align="center">

<img src="assets/banner.svg" alt="NOVELFORGE — a novel-writing agent skill ecosystem" width="100%">

# NOVELFORGE

**A complete, modular novel-writing skill ecosystem for AI agents.**

[![CI](https://github.com/r1lyyyy/NOVELFORGE/actions/workflows/ci.yml/badge.svg)](https://github.com/r1lyyyy/NOVELFORGE/actions/workflows/ci.yml)
[![Website](https://img.shields.io/badge/site-Liquid%20Glass%20v2.0-0071E3)](https://r1lyyyy.github.io/NOVELFORGE/)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](#technology-stack)
[![Skills](https://img.shields.io/badge/skills-115%20%28114%20%2B%20router%29-161F3E)](#skill-ecosystem-114-specialist-skills--master-router)
[![Standard](https://img.shields.io/badge/standard-Agent%20Skills-F7C860)](https://agentskills.io)
[![Release](https://img.shields.io/github/v/release/r1lyyyy/NOVELFORGE?color=D99A2B)](https://github.com/r1lyyyy/NOVELFORGE/releases)
[![License](https://img.shields.io/badge/license-MIT-D99A2B)](LICENSE)

NOVELFORGE equips any compatible AI agent with **114 specialist skills** and a **Master Router** (115 skills total) across 15 literary, structural, worldbuilding, research, continuity, anti-slop, editing, genre, publishing, and workflow disciplines — backed by a persistent file-based novel & series memory system and deterministic Python verification and publishing tools.

> **Fundamental principle:** Your creative intent is the source of truth. NOVELFORGE supplies the expertise, persistent memory, continuity auditing, research discipline, and literary execution — without ever forcing your novel into a generic three-act formula, hero's journey, conventional character arc, or AI-polished voice.

</div>

---

## Why NOVELFORGE

- **Plain-language activation — zero skill memorization.** Say *"kill off the protagonist's brother, make it devastating"*, *"have this character vanish for 100 pages and return unexpectedly"*, or *"rewrite this chapter so it feels less AI-generated."* The Master Router detects project state, operation type, creative authority mode, and loads only the minimum relevant skills.
- **Persistent project memory across sessions.** Characters (with 14 distinct lifecycle states), independent relationships, plotlines, events, locations, timelines, per-character knowledge ledgers, setups/payoffs, world rules, user decisions, and change impact records live in plain Markdown + 9 synchronized JSON indexes.
- **Deterministic continuity & anti-slop auditing.** Standard-library Python scripts check pre-introduction appearances, dead-character leaks, age/trait contradictions, forgotten injuries, accidental character omniscience, impossible travel times, orphaned plotlines, unpaid setups, world-rule violations, canon conflicts, and repetitive AI-writing patterns — with manual checklists when Python is unavailable.
- **Accepts any starting point.** Works equally well from a one-sentence spark, scattered notes, an existing 80,000-word draft imported without altering prose, or a multi-book series bible.
- **Portable across AI agents.** Follows the open [Agent Skills](https://agentskills.io) standard (`SKILL.md` with portable `name` + `description` frontmatter) and works natively in Claude Code, Cursor, Windsurf, Cline, Codex, Gemini CLI, GitHub Copilot, Antigravity, Kiro, OpenCode, and Claude.ai.

## Quick start

### 1. Install into your AI agent

```bash
# Universal skills CLI (auto-detects installed agents)
npx skills add r1lyyyy/NOVELFORGE

# Or from a local clone
npx skills add /path/to/NOVELFORGE

# Or manual copy into the shared cross-agent directory (.agents/skills/)
mkdir -p .agents/skills
cp -R router .agents/skills/router
find skills -name SKILL.md -type f -exec dirname {} \; | while read -r d; do
  cp -R "$d" .agents/skills/
done
```

Claude Code users can also install the complete ecosystem or modular category bundles via [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json). See [`docs/INSTALLATION.md`](docs/INSTALLATION.md) and [`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md) for per-agent setup and context-budget tips.

> **Tip:** always install **`router/`** alongside your chosen skills — it is what turns plain-language requests into minimal, correctly-ordered skill composition.

### 2. Initialize a novel project

```bash
python3 scripts/init-project.py ./my-novel \
  --title "The Salt Ledger" \
  --genre "psychological-thriller" \
  --concept "A harbour archivist discovers her missing brother's signature on a cargo manifest from a sunken freighter."
```

### 3. Talk to your agent normally

No skill names required. See [`docs/USER-GUIDE.md`](docs/USER-GUIDE.md) for a complete walkthrough.

## What you can ask

<details open>
<summary><strong>Example prompts (click to collapse)</strong></summary>

- *"Help me write a psychological thriller."*
- *"Introduce a new character in chapter four who becomes the protagonist's closest friend, secretly betrays them near the end, and eventually dies protecting them."*
- *"Kill off the protagonist's brother, but make it emotionally devastating."*
- *"I want this character to disappear for 100 pages and return unexpectedly."*
- *"Make the relationship between these two characters deteriorate gradually."*
- *"Rewrite this chapter so it feels less AI-generated."*
- *"Research how police investigations actually work in 1990s Chicago."*
- *"Make the dialogue sound like two real people arguing."*
- *"Create a fictional city with a convincing history, economy, culture and geography."*
- *"I want three interconnected storylines that eventually collide."*
- *"Find inconsistencies in everything I've written so far."*
- *"Make the antagonist sympathetic without excusing their actions."*
- *"Continue writing from where we left off."*
- *"Keep writing until the novel is finished."*
- *"Completely restructure the third act."*
- *"Make the ending ambiguous but satisfying."*

See [`docs/EXAMPLES.md`](docs/EXAMPLES.md) for how the router composes skills and updates project memory for each of these requests.

</details>

## Architecture overview

```text
+-------------------------------------------------------------------+
| 1. Master Router (router/)                                        |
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

The router classifies each request along four orthogonal signals — **project state** (greenfield / existing project / import candidate), **operation type** (creation, introduction, development, modification, removal, resolution, retcon, analysis, execution, audit), **creative authority mode** (7 combinable modes from *collaborative* to *ghostwriter*), and **domain & genre** — then loads only the minimal set of skill bodies. Full details: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Skill ecosystem (114 specialist skills + Master Router)

| Category | Count | Highlights |
|----------|------:|------------|
| [`router/`](router/SKILL.md) | 1 | Natural-language intent, 10 operation types, 7 creative modes, staged composition, strict tool/delegation enforcement |
| [`skills/foundations/`](skills/foundations/README.md) | 7 | Premise, creative brief intake, **creative director autonomy**, genre blending, theme, scope/roadmaps, series architecture |
| [`skills/characters/`](skills/characters/README.md) | 11 | Creation, psychology, introduction, arcs, voice, secrets, physical state, absence/return, death/legacy, POV reliability, human emotional realism |
| [`skills/relationships/`](skills/relationships/README.md) | 5 | Independent relationship records, organic evolution, betrayal/loyalty, power/toxic dynamics, group dynamics & triangles |
| [`skills/plot/`](skills/plot/README.md) | 8 | Plot architecture, multi-strand braiding, mystery/suspense/intrigue, twists/reversals, setups/payoffs ledger, narrative consequences, climaxes/endings, scene intelligence |
| [`skills/structure/`](skills/structure/README.md) | 5 | Optional structural frameworks, nonlinear/experimental forms, multi-POV, pacing/tension, reader diagnostics |
| [`skills/worldbuilding/`](skills/worldbuilding/README.md) | 6 | Geography/places, history/lore, society/culture, politics/economy, fictional systems/rules, world consistency |
| [`skills/prose/`](skills/prose/README.md) | 7 | Prose composition, narrative voice/style, **literary Style DNA**, description/atmosphere, **anti-slop craft**, **anti-AI-pattern revision**, voice differentiation |
| [`skills/dialogue/`](skills/dialogue/README.md) | 4 | Natural dialogue, subtext/arguments/confrontations, group staging, dialect & multilingual speech |
| [`skills/research/`](skills/research/README.md) | 4 | 5-tier source-verified domain research, historical period accuracy, research-to-canon integration, **literary analysis & inspiration** |
| [`skills/continuity/`](skills/continuity/README.md) | 5 | 7-level canon hierarchy, continuity auditing, character knowledge tracking, timeline chronology, change-impact analysis |
| [`skills/literary-techniques/`](skills/literary-techniques/README.md) | 4 | Imagery/metaphor/symbolism, irony/ambiguity/restraint, interiority/free indirect discourse, framing/epistolary/intertext |
| [`skills/editing/`](skills/editing/README.md) | 6 | Developmental/structural edit, line/prose edit, copyedit/proofread, surgical chapter revision, manuscript audit, revision planning |
| [`skills/genre/`](skills/genre/README.md) | 25 | Dedicated craft across 45+ genres & subgenres: literary, contemporary/domestic, crime/noir, mystery/detective, psychological/legal/medical thrillers, espionage, horror/gothic, sci-fi, **cyberpunk/biopunk/solarpunk/cli-fi**, dystopian/post-apocalyptic, fantasy, **urban/contemporary fantasy**, **cozy/slice-of-life**, **speculative hybrids/New Weird/alt-history**, magical realism, historical/biographical, romance, political/war, action/adventure, YA/coming-of-age, satire/comedy, tragedy, western, experimental |
| [`skills/publishing/`](skills/publishing/README.md) | 5 | Manuscript/ebook/print/interactive HTML formatting, titles/loglines/synopses/blurbs, query packages, publishing paths strategy, series bible production |
| [`skills/workflows/`](skills/workflows/README.md) | 12 | Start novel, write chapter, character lifecycle, revise chapter, import manuscript, complete novel, continue writing, infinite writing loop, parallel fan-out audit, **editorial board 7-pass pipeline**, **non-destructive planning studio**, **multi-book series management** |

Browse every skill description in [`docs/SKILL-CATALOG.md`](docs/SKILL-CATALOG.md).

## Persistent novel memory

Every novel lives as an ordinary directory of files your agent reads and writes — no databases, no lock-in:

```text
my-novel/
├── PROJECT.md                 # project manifest & status
├── CREATIVE-BRIEF.md          # your intent and authority preferences
├── STORY-BIBLE.md             # high-level canon
├── CANON.md                   # canon rulings & authority hierarchy
├── STYLE-GUIDE.md             # voice, POV, and prose standards
├── manuscript/chapters/       # the novel itself
├── characters/{active,absent,deceased,archive}/
├── relationships/  plotlines/  events/
├── world/{geography,history,culture,politics,rules}/
├── indexes/                   # 9 synchronized JSON indexes
│   ├── characters.json  relationships.json  plotlines.json
│   ├── events.json      locations.json      timeline.json
│   └── knowledge.json   setups.json         world-rules.json
├── timelines/  research/  continuity/  outlines/  revisions/
```

The JSON indexes make continuity machine-checkable; the Markdown records keep every fact human-readable and diff-able. [`templates/`](templates/novel-project/PROJECT.md) holds the starter files, and `scripts/init-project.py` scaffolds it all.

## Technology stack

| Layer | Choice | Notes |
|-------|--------|-------|
| Skill format | [Agent Skills](https://agentskills.io) (`SKILL.md` + YAML frontmatter) | Portable `name` + `description` only |
| Skill packaging | `agents/openai.yaml` per skill; `.claude-plugin/marketplace.json` | Codex metadata; Claude Code plugin bundles |
| Project memory | Plain Markdown + JSON indexes | Diff-able, agent-agnostic, human-editable |
| Deterministic tooling | **Python 3.10+, standard library only** | Zero third-party dependencies, offline-capable |
| Tests | Python `unittest` + routing test harness | Continuity regression, adversarial canon, prose audit |
| CI | GitHub Actions | Validation, links, catalog freshness, routing, tests |
| License | MIT | Free to use, modify, and build upon |

## Validation and testing

All validation scripts and tests use Python 3.10+ standard library only — no installs required:

```bash
# Validate all 115 SKILL.md files, frontmatter, links, OpenAI metadata, router, and plugin bundles
python3 scripts/validate-skills.py --strict

# Check Markdown links and entity cross-references
python3 scripts/reference-check.py --strict

# Verify the generated catalog and plugin manifests match the skills on disk
python3 scripts/generate-catalog.py --check

# Run natural-language routing test suite
python3 scripts/run-routing-tests.py

# Run complete unit, continuity regression, adversarial canon, and prose audit test suites
python3 -m unittest discover -s tests -v
```

Novel-side tooling (run against your own project directory) now covers the full loop lifecycle:

```bash
# Ask project memory questions directly (no whole-directory context load)
python3 scripts/query-memory.py ./my-novel who-knows "the logbook deed"
python3 scripts/query-memory.py ./my-novel unresolved-setups

# Learn your novel's own prose fingerprint, then check new chapters against it
python3 scripts/prose-baseline.py ./my-novel learn
python3 scripts/prose-baseline.py ./my-novel check

# Report on an infinite writing loop's health and drift
python3 scripts/loop-report.py ./my-novel

# Export the assembled manuscript to EPUB or DOCX
python3 scripts/export-manuscript.py ./my-novel --format epub --output novel.epub
```

## Project structure

```text
NOVELFORGE/
├── router/                     # Master Router skill (natural-language dispatch)
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/             # routing rules, catalog, workflow composition, conflicts
├── skills/                     # 114 specialist skills in 15 categories
│   └── <category>/<skill-name>/
│       ├── SKILL.md            # portable skill definition
│       ├── agents/openai.yaml  # Codex metadata
│       └── references/         # deep-dive playbooks, loaded on demand
├── shared/                     # canon hierarchy, dependency graph, schemas, rubrics, standards
├── templates/                  # novel-project scaffold + per-entity record templates
├── scripts/                    # deterministic validators & auditors (stdlib only)
├── tests/                      # routing, continuity, adversarial, prose, validator suites
├── docs/                       # architecture, guides, catalog, standards
├── .claude-plugin/             # Claude Code plugin marketplace manifest
└── assets/                     # logo, banner, social preview
```

## Configuration

- **No environment variables, no `.env`, no accounts.** Everything is file-based; the Python tools run fully offline against paths you pass them.
- **CLI flags** are the configuration surface of each script (`--strict`, `--json`, `--max-issues`, `--force`, `--check`) — see `python3 scripts/<script>.py --help`.
- **Host skill-listing budgets:** installing all 115 skills can exceed compact preloaded-listing budgets in some hosts (e.g. 1% in Claude Code, 2% in Codex). Install modularly (router + core categories + only the genre skills your novel needs) or raise the host budget — details in [`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md).

## Development

1. Read [`CONTRIBUTING.md`](CONTRIBUTING.md), [`docs/SKILL-FORMAT.md`](docs/SKILL-FORMAT.md), and [`docs/QUALITY-STANDARDS.md`](docs/QUALITY-STANDARDS.md).
2. Author new skills from [`templates/SKILL.template.md`](templates/SKILL.template.md) at `skills/<category>/<skill-name>/SKILL.md` (folder name = skill `name`).
3. Register the skill in `router/references/skill-catalog.md` and add routing cases in `tests/routing/routing-cases.json`.
4. Regenerate derived files and run the full verification suite (commands above); everything must exit `0` with zero errors and zero warnings. CI enforces the same gate on every pull request.

## Roadmap

No dates, no promises — direction and community feedback welcome.

### Recently shipped (v1.2.0)

- **Loop telemetry & drift dashboard (`scripts/loop-report.py`)** — deterministic reporting over long autonomous runs: per-chapter word and quality trends, lost-chapter detection, slop-regression and cadence-flattening signals, and stop-time state in one screen.
- **Project-calibrated prose baseline (`scripts/prose-baseline.py`)** — anti-slop auditing that learns each novel's own statistical fingerprint (rhythm, dialogue ratio, lexical texture) so intentional style is never flattened by generic pattern rules.
- **Memory query CLI (`scripts/query-memory.py`)** — a deterministic interface over the 9 JSON indexes for agent loops and author diagnostics: who-knows-what checks, unpaid setups, last-seen gaps, and timeline feasibility from a single command.
- **Parallel audit fan-out (`workflow-fanout-audit`)** — scaling "find inconsistencies in everything I've written" by splitting the manuscript into independently audited chunks (read-only parallel workers), then consolidating deduped findings plus a whole-manuscript layer into one ranked report.
- **Submission-grade manuscript export (`scripts/export-manuscript.py`)** — frontmatter-aware EPUB/DOCX assembly from `manuscript/chapters/` following scene-break, title-page, and chapter-numbering conventions.

### Previously shipped (v1.1.0)

- **Infinite agentic writing loop (`workflow-infinite-writing`)** — unbounded chapter-after-chapter novel production with persistent loop state (`outlines/write-loop.json`), per-chapter quality gates, drift sentinels, and explicit stop conditions.

### Ongoing refinements

- Close remaining coverage gaps in the 37+ genre matrix with additional subgenre specialists.
- Grow the `references/` playbook library for the most-used skills.
- Additional worked examples and reference novel projects.
- Feedback-driven refinement of routing rules and conflict resolution.

## Known limitations

- **Listing budgets:** 115 preloaded skill descriptions can exceed compact budgets in some hosts; modular installation is the supported answer ([`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md)).
- **Long autonomous runs need headroom:** the infinite writing loop (`workflow-infinite-writing`) is an agentic loop that performs best in hosts allowing long sequences of tool calls in one session; elsewhere it runs in resumable segments via its persistent loop state (`outlines/write-loop.json`).
- **Python optional but helpful:** without shell access the deterministic auditors are unavailable; every skill embeds an equivalent manual verification checklist.
- **Research needs agent web access:** without it, unverified domain facts are labelled `[VERIFY]`/`[INFERENCE]` rather than sourced — never fabricated citations.
- **Deterministic ≠ literary:** the auditors catch mechanical continuity and pattern issues; they do not replace human editorial judgment.
- **Claude.ai** requires uploading zipped skill directories manually (no directory discovery).
- **Standalone single-skill installs** lose router composition; each skill remains self-contained but you select skills yourself.

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| Agent doesn't discover the skills | Check the discovery-path table for your client in [`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md); verify each `<skill-name>/SKILL.md` exists and `name` matches the folder |
| "Too many skills" / budget warnings | Install modularly — router + core categories + only needed genre skills (see [Configuration](#configuration)) |
| `validate-skills.py` reports warnings | Fix per message, then rerun with `--strict`; most issues are description length, missing `Not for ...` clauses, or broken relative links |
| Catalog / marketplace drift after edits | Run `python3 scripts/generate-catalog.py` to regenerate `docs/SKILL-CATALOG.md` and `.claude-plugin/marketplace.json` |
| `init-project.py` refuses to scaffold | The target directory is non-empty; use an empty directory or `--force` deliberately |
| Auditors unavailable | Any environment without Python degrades gracefully — every skill carries a manual checklist over the same indexes |
| Router picks the wrong skills | Refine the prompt's operation type and mode ("*audit* this chapter", "*you decide* the ending"), or file a routing-test case |

## Documentation

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — System layers, memory schema, canon hierarchy, and dependency graph
- [`docs/USER-GUIDE.md`](docs/USER-GUIDE.md) — Starting novels, importing manuscripts, switching modes, running audits
- [`docs/EXAMPLES.md`](docs/EXAMPLES.md) — 17 real-world user prompts and how NOVELFORGE executes them
- [`docs/SKILL-CATALOG.md`](docs/SKILL-CATALOG.md) — Generated catalog of every skill
- [`docs/SKILL-FORMAT.md`](docs/SKILL-FORMAT.md) — Authoring standard for adding new skills
- [`docs/QUALITY-STANDARDS.md`](docs/QUALITY-STANDARDS.md) — Literary, research, continuity, and anti-slop standards
- [`docs/INSTALLATION.md`](docs/INSTALLATION.md) — Setup for Claude Code, Cursor, Codex, Gemini CLI, Antigravity, Copilot, Windsurf, Cline, Kiro, and Claude.ai
- [`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md) — Cross-agent paths, listing budgets, and graceful degradation
- [`CONTRIBUTING.md`](CONTRIBUTING.md) — Contribution workflow and PR validation checklist

## Contributing

Contributions are welcome — new skills, reference playbooks, routing cases, and tooling. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and open an issue first for new skills so overlaps can be resolved early. All interactions follow the [Code of Conduct](CODE_OF_CONDUCT.md); security concerns go to [`SECURITY.md`](SECURITY.md).

## License

[MIT](LICENSE) © NOVELFORGE Contributors — free for personal, commercial, and derivative use with attribution preserved.

## Credits & acknowledgements

- Built on the open [Agent Skills](https://agentskills.io) specification and its cross-agent `SKILL.md` convention.
- Designed for — and tested against — the disclosure budgets of Claude Code, Codex, Gemini CLI, Cursor, Copilot, and the other clients catalogued in [`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md).
- Maintained by [@r1lyyyy](https://github.com/r1lyyyy) with thanks to every contributor who sharpens the craft.
