# Workflows Skills (`skills/workflows/`)

The Workflows category contains the end-to-end pipelines that orchestrate the specialist skills across a novel's life: starting, drafting, continuing, character lifecycles, revising, importing, and completing. Workflows adapt to the user's request — they are starting sequences, not rigid pipelines.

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

## Typical composition

- **New user, one sentence idea:** `workflow-start-novel` (which pulls foundations, genre, and structure skills as needed).
- **Returning user:** `workflow-continue-writing` reconstructs state from memory and drafts forward.
- **"I already wrote 40k words elsewhere":** `workflow-import-manuscript` → then any other workflow operates on indexed project memory.
