# NOVELFORGE

**A complete, modular Novel-Writing Agent Skill Ecosystem.**

NOVELFORGE equips any compatible AI agent with **102 specialist skills** and a **Master Router** (103 skills total) across 15 literary, structural, worldbuilding, research, continuity, anti-slop, editing, genre, publishing, and workflow disciplines — backed by a persistent file-based novel memory system and deterministic Python continuity auditors.

> **Fundamental principle:** Your creative intent is the source of truth. NOVELFORGE supplies the expertise, persistent memory, continuity auditing, research discipline, and literary execution — without ever forcing your novel into a generic three-act formula, hero's journey, conventional character arc, or AI-polished voice.

## Why NOVELFORGE

- **Plain-language activation — zero skill memorization.** Say *"kill off the protagonist's brother, make it devastating"*, *"have this character vanish for 100 pages and return unexpectedly"*, or *"rewrite this chapter so it feels less AI-generated."* The Master Router detects project state, operation type, creative authority mode, and loads only the minimum relevant skills.
- **Persistent project memory across sessions.** Characters (with 14 distinct lifecycle states), independent relationships, plotlines, events, locations, timelines, per-character knowledge ledgers, setups/payoffs, world rules, user decisions, and change impact records live in plain Markdown + 9 synchronized JSON indexes.
- **Deterministic continuity & anti-slop auditing.** Standard-library Python scripts check pre-introduction appearances, dead-character leaks, age/trait contradictions, forgotten injuries, accidental character omniscience, impossible travel times, orphaned plotlines, unpaid setups, world-rule violations, canon conflicts, and repetitive AI-writing patterns — with manual checklists when Python is unavailable.
- **Accepts any starting point.** Works equally well from a one-sentence spark, scattered notes, an existing 80,000-word draft imported without altering prose, or a multi-book series bible.
- **Portable across AI agents.** Follows the open [Agent Skills](https://agentskills.io) standard (`SKILL.md` with portable `name` + `description` frontmatter) and works natively in Claude Code, Cursor, Windsurf, Cline, Codex, Gemini CLI, GitHub Copilot, Antigravity, Kiro, OpenCode, and Claude.ai.

## Quick start

### Install into your AI agent

```bash
# Universal skills CLI (auto-detects installed agents)
npx skills add /path/to/NOVELFORGE

# Or manual copy into the shared cross-agent directory (.agents/skills/)
mkdir -p .agents/skills
cp -R router .agents/skills/router
find skills -name SKILL.md -type f -exec dirname {} \; | while read -r d; do
  cp -R "$d" .agents/skills/
done
```

Claude Code users can also install the complete ecosystem or modular category bundles via [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json). See [`docs/INSTALLATION.md`](docs/INSTALLATION.md) and [`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md) for per-agent setup and context-budget tips.

### Initialize a novel project

```bash
python3 scripts/init-project.py ./my-novel \
  --title "The Salt Ledger" \
  --genre "psychological-thriller" \
  --concept "A harbour archivist discovers her missing brother's signature on a cargo manifest from a sunken freighter."
```

Then talk to your agent normally — no skill names required.

## What you can ask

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
- *"Completely restructure the third act."*
- *"Make the ending ambiguous but satisfying."*

See [`docs/EXAMPLES.md`](docs/EXAMPLES.md) for how the router composes skills and updates project memory for each of these requests.

## Skill ecosystem (102 specialist skills + Master Router)

| Category | Count | Highlights |
|----------|------:|------------|
| [`router/`](router/SKILL.md) | 1 | Natural-language intent, 10 operation types, 7 creative modes, staged composition, conflict resolution |
| [`skills/foundations/`](skills/foundations/README.md) | 6 | Premise, creative brief intake, genre blending, theme, scope/roadmaps, series architecture |
| [`skills/characters/`](skills/characters/README.md) | 11 | Creation, psychology, introduction, arcs, voice, secrets, physical state, absence/return, death/legacy, POV reliability, human emotional realism |
| [`skills/relationships/`](skills/relationships/README.md) | 5 | Independent relationship records, organic evolution, betrayal/loyalty, power/toxic dynamics, group dynamics & triangles |
| [`skills/plot/`](skills/plot/README.md) | 8 | Plot architecture, multi-strand braiding, mystery/suspense/intrigue, twists/reversals, setups/payoffs ledger, narrative consequences, climaxes/endings, scene intelligence |
| [`skills/structure/`](skills/structure/README.md) | 5 | Optional structural frameworks, nonlinear/experimental forms, multi-POV, pacing/tension, reader diagnostics |
| [`skills/worldbuilding/`](skills/worldbuilding/README.md) | 6 | Geography/places, history/lore, society/culture, politics/economy, fictional systems/rules, world consistency |
| [`skills/prose/`](skills/prose/README.md) | 6 | Prose composition, narrative voice/style, description/atmosphere, **anti-slop craft**, **anti-AI-pattern revision**, voice differentiation |
| [`skills/dialogue/`](skills/dialogue/README.md) | 4 | Natural dialogue, subtext/arguments/confrontations, group staging, dialect & multilingual speech |
| [`skills/research/`](skills/research/README.md) | 3 | 5-tier source-verified domain research, historical period accuracy, research-to-canon integration |
| [`skills/continuity/`](skills/continuity/README.md) | 5 | 7-level canon hierarchy, continuity auditing, character knowledge tracking, timeline chronology, change-impact analysis |
| [`skills/literary-techniques/`](skills/literary-techniques/README.md) | 4 | Imagery/metaphor/symbolism, irony/ambiguity/restraint, interiority/free indirect discourse, framing/epistolary/intertext |
| [`skills/editing/`](skills/editing/README.md) | 6 | Developmental/structural edit, line/prose edit, copyedit/proofread, surgical chapter revision, manuscript audit, revision planning |
| [`skills/genre/`](skills/genre/README.md) | 21 | Dedicated craft across 37+ genres: literary, contemporary/domestic, crime/noir, mystery/detective, psychological/legal/medical thrillers, espionage, horror/gothic, sci-fi/cyberpunk, dystopian/post-apocalyptic, fantasy/epic/dark, magical realism, historical/biographical, romance/romantic suspense, political/war, action/adventure, YA/coming-of-age, satire/comedy, tragedy, western, experimental |
| [`skills/publishing/`](skills/publishing/README.md) | 5 | Manuscript/ebook/print formatting, titles/loglines/synopses/blurbs, query packages, publishing paths strategy, series bible production |
| [`skills/workflows/`](skills/workflows/README.md) | 7 | Start novel, write chapter, character lifecycle, revise chapter, import existing manuscript, complete novel, continue writing |

Browse every skill description in [`docs/SKILL-CATALOG.md`](docs/SKILL-CATALOG.md).

## Validation and testing

All validation scripts and tests use Python 3.10+ standard library only:

```bash
# Validate all 103 SKILL.md files, frontmatter, links, OpenAI metadata, router, and plugin bundles
python3 scripts/validate-skills.py --strict

# Run natural-language routing test suite
python3 scripts/run-routing-tests.py

# Run complete unit, continuity regression, adversarial canon, and prose audit test suites
python3 -m unittest discover -s tests -v
```

## Documentation

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — System layers, memory schema, canon hierarchy, and dependency graph
- [`docs/USER-GUIDE.md`](docs/USER-GUIDE.md) — Starting novels, importing manuscripts, switching modes, running audits
- [`docs/EXAMPLES.md`](docs/EXAMPLES.md) — 15 real-world user prompts and how NOVELFORGE executes them
- [`docs/SKILL-CATALOG.md`](docs/SKILL-CATALOG.md) — Generated catalog of every skill
- [`docs/SKILL-FORMAT.md`](docs/SKILL-FORMAT.md) — Authoring standard for adding new skills
- [`docs/QUALITY-STANDARDS.md`](docs/QUALITY-STANDARDS.md) — Literary, research, continuity, and anti-slop standards
- [`docs/INSTALLATION.md`](docs/INSTALLATION.md) — Setup for Claude Code, Cursor, Codex, Gemini CLI, Antigravity, Copilot, Windsurf, Cline, Kiro, and Claude.ai
- [`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md) — Cross-agent paths, listing budgets, and graceful degradation
- [`CONTRIBUTING.md`](CONTRIBUTING.md) — Contribution workflow and PR validation checklist

## License

[MIT](LICENSE)
