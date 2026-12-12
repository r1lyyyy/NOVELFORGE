# Continuity Skills (`skills/continuity/`)

The Continuity category protects canonical truth, temporal coherence, epistemic realism, and safe change propagation across long-form novels. Every skill operates over the project's plain Markdown records and synchronized JSON indexes (`indexes/*.json`) with deterministic Python audit scripts (`scripts/`) plus full manual fallback checklists.

## Skills in this category

| Skill | Core responsibility | Primary project files |
|-------|---------------------|-----------------------|
| `canon-management` | Enforces the 7-level Canon Authority Hierarchy, manages `decisions/dec-*.md`, polices controlled `canon_status` states, halts on same-level contradictions, and protects `deliberately_ambiguous` anchors. | `CANON.md`, `decisions/dec-*.md`, `PROJECT.md`, `indexes/*.json` |
| `continuity-auditing` | Runs incremental and full-manuscript audits across 16 narrative dimensions (identities, ages, traits, injuries, possessions, locations, travel, relationships, secrets, events, chronology, weather, plotlines, setups, world rules, canon hygiene). | `continuity/audit-*.md`, `indexes/*.json`, `manuscript/chapters/` |
| `knowledge-state-tracking` | Maintains per-character epistemology (`knows`, `suspects`, `mistaken`, `unaware`, `concealing`), `learned_at_order`, discovery channels, delayed discovery cascades, and dramatic irony to prevent accidental omniscience. | `indexes/knowledge.json`, `indexes/timeline.json`, `relationships/` |
| `timeline-chronology` | Manages `relative`, `absolute`, and `hybrid` chronologies without inventing unspecified dates; verifies `sequence_index` vs `timeline_order`, elapsed time, age arithmetic, travel feasibility, simultaneous POV tracks, flashbacks, and seasons. | `timelines/`, `indexes/timeline.json`, `indexes/events.json`, `indexes/locations.json` |
| `change-impact-analysis` | Traverses the Canon Dependency Graph before any consequential `modification`, `removal`, or `retcon`, logging direct and secondary ripples in `revisions/chg-NNN.md` and `revisions/change-log.md`. | `revisions/chg-*.md`, `revisions/change-log.md`, all `indexes/*.json` |

## Typical composition

- **After drafting a chapter:** `continuity-auditing` + `knowledge-state-tracking` + `timeline-chronology`.
- **Before executing a retcon or structural edit:** `canon-management` -> `change-impact-analysis` -> revision workflow -> `continuity-auditing`.
- **On a same-level contradiction discovered in an audit:** `continuity-auditing` halts -> `canon-management` escalates to user & logs `decisions/dec-NNN.md` -> `change-impact-analysis` maps repairs.
