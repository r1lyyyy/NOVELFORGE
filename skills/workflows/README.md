# Workflows Skills (`skills/workflows/`)

The Workflows category contains the end-to-end pipelines that orchestrate the specialist skills across a novel's life: starting, drafting, continuing, character lifecycles, revising, importing, completing, unattended long-run production, and scaled verification. Workflows adapt to the user's request — they are starting sequences, not rigid pipelines.

## Skills in this category

| Skill | Orchestrates | Core sequence |
|-------|--------------|---------------|
| `workflow-start-novel` | Concept → project | Brief interpretation, foundations, initialization, Chapter 1 when ready |
| `workflow-write-chapter` | Drafting | Context read → write → anti-slop → continuity → memory sync |
| `workflow-continue-writing` | Resumption | State reconstruction → drift reconcile → resume at exact point → sync + session note |
| `workflow-character-lifecycle` | Character events | Introduction, long absence/return, or death — across manuscript and records |
| `workflow-revise-chapter` | Revision | Neighbor reads → dependency trace → surgical revision → verification |
| `workflow-import-manuscript` | Ingestion | Survey → skeleton → extract entities/timeline/knowledge — prose untouched |
| `workflow-complete-novel` | Completion | Full audit → decision gates → dependency-ordered passes → final report |
| `workflow-infinite-writing` | Autonomous long runs | Loop contract → chapter-after-chapter write-chapter iterations → drift sentinels & quality gates → stop conditions → exit report |
| `workflow-fanout-audit` | Scaled verification | Partition into chunks → parallel audit waves (read-only workers) → whole-manuscript layer → dedupe/merge → ranked report |
| `workflow-editorial-board` | Multi-agent 7-pass edit | Persistent checkpointing → read-only specialist reviewers & blind Critical Reader → Creative Director arbitration → 7-pass editing pipeline → verified handoff |
| `workflow-planning-studio` | Non-destructive planning | Concept Explorer, Possibility Engine, Plot Simulator, Ending Lab, Stress Tester in `outlines/sandbox/` (`proposed`) → explicit promotion & `outline-sync.py` |
| `workflow-manage-series` | Multi-book series | `init-series.py` scaffolding → two-tier master/local canon → volume handoffs → cross-book `series-audit.py` verification |

## Typical composition

- **New user, one sentence idea:** `workflow-start-novel` (which pulls foundations, genre, and structure skills as needed).
- **Returning user:** `workflow-continue-writing` reconstructs state from memory and drafts forward.
- **"I already wrote 40k words elsewhere":** `workflow-import-manuscript` → then any other workflow operates on indexed project memory.
- **"Keep writing until it's done":** `workflow-infinite-writing` wraps repeated `workflow-write-chapter` iterations in persistent loop state, quality gates, drift sentinels, and explicit stop conditions.
- **"Audit everything I've written":** `workflow-fanout-audit` splits the manuscript into independently audited chunks, runs the continuity/timeline/knowledge/prose batteries in parallel, then consolidates one ranked report with a whole-manuscript layer.
