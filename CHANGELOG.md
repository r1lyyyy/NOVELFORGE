# Changelog

All notable changes to NOVELFORGE are documented in this file.

## [1.1.0] - 2026-12-12

### Added

- **Infinite writing loop (`workflow-infinite-writing`):** a new end-to-end workflow that runs a novel as an unbounded agentic writing loop — it locks a loop contract (stop target, guardrails, pre-authorized canon actions), derives the remaining arc plan, then iterates the full `workflow-write-chapter` pipeline chapter after chapter with persistent loop state in `outlines/write-loop.json`, per-chapter quality gates (prose, continuity, timeline, sync), drift sentinels, periodic deep audits (every 5 chapters) and reader pulses (every 10), and six explicit stop conditions (`story_complete`, `target_reached`, `safety_cap`, `gate_failure`, `authorization_pause`, `user_interrupt`), ending every run with an exit report. Includes `references/loop-state-schema.md` and Codex `agents/openai.yaml` metadata.
- **Router support for long-horizon execution:** new fast-dispatch entry ("keep writing until the novel is done / write the whole book, chapter after chapter") and trigger phrases in `router/references/skill-catalog.md`; the specialist skill count is now **103 + router = 104**.
- **Routing test coverage:** two new routing cases (`combo.16.infinite-writing-loop`, `combo.17.autonomous-rest-of-book`) verifying the loop routes as primary owner with audit skills in composition.
- **Documentation:** new worked example 16 in `docs/EXAMPLES.md`, an "Unattended long-run writing" section in `docs/USER-GUIDE.md`, updated counts across `README.md`, `skills/README.md`, category READMEs, `docs/ARCHITECTURE.md`, `docs/COMPATIBILITY.md`, and `docs/INSTALLATION.md`, plus a known-limitations note on long autonomous runs.

## [1.0.0] - 2026-12-12

### Added

- **Master Router (`router/`):** Natural-language dispatcher classifying project state, 10 operation types, 7 combinable creative authority modes, genre signals, and minimal staged skill composition with four reference playbooks (`routing-rules.md`, `skill-catalog.md`, `workflow-composition.md`, `conflict-resolution.md`).
- **102 Specialist Skills across 15 categories (`skills/`):** Complete coverage of foundations, characters (including 14-state lifecycle, disappearance/return, death/legacy, and human emotional realism), independent relationships, plot & narrative events, structure & pacing, worldbuilding, prose & anti-slop / anti-AI-pattern craft, dialogue, source-verified research, continuity & canon governance, literary techniques, editing & revision, 21 genre skills spanning 37+ genres, publishing preparation, and 7 end-to-end workflows.
- **Persistent Novel Project Memory (`shared/`, `templates/`):** File-based Markdown + 9 synchronized JSON indexes (`characters`, `relationships`, `plotlines`, `events`, `locations`, `timeline`, `knowledge`, `setups`, `world-rules`), 7-level Canon Authority Hierarchy, Canon Dependency Graph, and Change Impact Records.
- **Deterministic Standard-Library Python Tooling (`scripts/`):** `validate-skills.py`, `validate-project.py`, `continuity-audit.py`, `timeline-check.py`, `reference-check.py`, `prose-audit.py`, `init-project.py`, `generate-catalog.py`, and `run-routing-tests.py`.
- **Comprehensive Test Suites (`tests/`):** Repository validation, natural-language routing tests, 14+ narrative continuity regression tests, adversarial canon-conflict tests, and prose-quality audit tests with realistic fictional project fixtures.
- **Cross-Agent Packaging & Documentation (`docs/`, `.claude-plugin/`):** Portable Agent Skills format, Codex `agents/openai.yaml` metadata, Claude Code plugin marketplace manifest, installation/compatibility guides, user guide, worked examples, and generated skill catalog.
