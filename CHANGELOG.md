# Changelog

All notable changes to NOVELFORGE are documented in this file.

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
