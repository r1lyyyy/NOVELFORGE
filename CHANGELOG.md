# Changelog

All notable changes to NOVELFORGE are documented in this file.

## [2.0.0] - 2026-12-14

### Added

- **Autonomous Creative Intelligence (`creative-director-autonomy`, `literary-style-dna`):** Creative Decision Engine for evaluating competing narrative directions, taking calculated literary risks, running a pre-commit Self-Criticism Loop, and defining/enforcing bespoke novel Style DNA paired with `scripts/prose-baseline.py`.
- **Multi-Agent Literary Studio & 7-Pass Editorial Board (`workflow-editorial-board`):** 9-role studio authority hierarchy (single-writer orchestrator, read-only parallel specialist reviewers, blind Critical Reader without Story Bible access, Continuity Editor factual veto) executing the full 7-pass editing pipeline with persistent checkpointing.
- **Non-Destructive Planning Studio (`workflow-planning-studio`, `scripts/outline-sync.py`):** Dedicated planning mode (Concept Explorer, Story Possibility Engine, Plot Simulator, Ending Laboratory, Story Stress Tester) operating in `outlines/sandbox/` (`canon_status: proposed`) without contaminating canon, plus deterministic outline-to-draft sync reporting.
- **Multi-Book Series & Shared Universe Suite (`workflow-manage-series`, `templates/series-project/`, `scripts/init-series.py`, `scripts/series-audit.py`):** Two-tier master/local canon architecture, volume handoff protocol, publication-vs-chronological ordering, and cross-book continuity auditing (dead-character reappearance, trait/birth-year drift, world-rule conflicts, series-scoped setups).
- **Literary Research & Inspiration Engine (`literary-analysis-inspiration`, `scripts/research-audit.py`):** Mentor-text mechanism deconstruction, Combinatorial Originality Matrix, 7-lever Research-to-Story Translation, and deterministic dossier/citation/`[VERIFY]` auditing.
- **Workflow Reliability & Strict Tool Enforcement (`router/references/tool-enforcement.md`, `scripts/workflow-state.py`, `scripts/verify-workflow.py`):** Persistent task-state checkpointing (`outlines/workflow-state.json`) for session recovery and a unified stage-aware verification gate (`--stage plan|draft|revise|publish|series`).
- **Expanded Genre & Literary Craft Coverage:** Four new subgenre specialists (`genre-cyberpunk-biopunk`, `genre-cozy-slice-of-life`, `genre-urban-contemporary-fantasy`, `genre-speculative-hybrid`) plus deep-dive playbooks for typesetting/distribution, multi-book arc blueprints, literary movements/registers, and experimental formats.
- **Full Digital & Print Production (`scripts/export-manuscript.py`):** Added print-ready CSS `@page` HTML (`--trim-size 5x8|5.5x8.5|6x9|letter`), responsive `interactive-html` digital reader (TOC, light/sepia/dark themes, font controls, progress bar), clean `markdown`, DOCX Standard Manuscript Format (`--profile submission|trade`), automatic `front-matter/` and `back-matter/` assembly, and `--strict-preflight` draft-marker blocking.
- **Expanded Test Coverage:** New unit tests for `init-project.py`, `init-series.py`, `series-audit.py`, `research-audit.py`, `outline-sync.py`, `workflow-state.py`, `verify-workflow.py`, and upgraded `export-manuscript.py`, plus 10 new routing test cases (44/44 passing).

### Changed

- Specialist skill count is now **114 + router = 115** across 15 categories; catalog, marketplace manifest, router, and docs updated accordingly.

## [1.2.0] - 2026-12-12

### Added

- **Loop telemetry & drift dashboard (`scripts/loop-report.py`):** consolidates an infinite writing run into one health report — chapters completed vs on disk (lost-chapter detection), per-chapter word counts and the length-inflation trend, prose-audit surface metrics per chapter, and drift findings (slop regression, antithesis drift, cadence flattening). Pairs with `workflow-infinite-writing`'s `outlines/write-loop.json`.
- **Project-calibrated prose baseline (`scripts/prose-baseline.py`):** `learn` computes a novel's own statistical fingerprint (sentence-length mean/CV, dialogue share, lexical richness, adverb density, punctuation habits, openers) into `continuity/prose-baseline.json`; `check` flags deviation from *that author's* signal, so intentional style is never flattened by generic pattern rules.
- **Memory query CLI (`scripts/query-memory.py`):** 13 deterministic subcommands over the 9 JSON indexes — `who-knows`, `unresolved-setups`, `open-plotlines`, `events`, `character`, `where-is`, `who-was-with`, `last-seen`, `timeline`, `relationships`, `rules`, `locations`, `search` — answering common questions without loading whole project directories into context.
- **Parallel audit fan-out (`skills/workflows/workflow-fanout-audit/`):** full-manuscript verification at scale — chunked read-only parallel audit waves (continuity, knowledge, timeline, prose batteries per span), a mandatory whole-manuscript merge layer (timeline ordering, setups ledger, plotline dormancy, loop drift), dedupe by entity-pair, and one ranked report in `continuity/`.
- **Submission-grade manuscript export (`scripts/export-manuscript.py`):** frontmatter-aware EPUB 3 and WordprocessingML DOCX assembly from `manuscript/chapters/` (sequence-index ordering, scene-break preservation, title page from PROJECT.md).
- **Routing support for scaled auditing:** router fast-dispatch entry ("audit the whole manuscript / audit 40 chapters at scale") plus trigger phrases; two new routing cases (`combo.18`, `combo.19`).
- **Test suites:** 37 new deterministic script tests under `tests/scripts/` (`query-memory`, `prose-baseline`, `export-manuscript`, `loop-report`).
- **Documentation:** README novel-side tooling block, user-guide audit section expansion, worked example #17 (parallel audit), roadmap restructured to mark the five directions shipped; `workflow-infinite-writing` now references `loop-report.py` in verification.

### Changed

- Specialist skill count is now **104 + router = 105** (new `workflow-fanout-audit`); counts updated across README badge/intro/tables, `skills/README.md`, category READMEs, `docs/ARCHITECTURE.md`, `docs/COMPATIBILITY.md`, `docs/INSTALLATION.md`.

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
