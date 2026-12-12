# Canon Dependency Graph

Consequential edits ripple through a novel. Before executing any `modification`, `removal`, or `retcon`, trace downstream edges using this graph and record findings in `revisions/chg-NNN.md`.

## Directed dependency edges

| Changed node | Primary downstream nodes to inspect | Common hidden breakage |
|--------------|--------------------------------------|------------------------|
| **Character identity / age / birthday** | `relationships/`, `events/`, `timelines/`, `manuscript/chapters/` | School/career dates, parent/sibling age gaps, flashback ages, historical event overlap |
| **Character physical traits / injuries** | `manuscript/chapters/`, `events/` | Contradictory descriptions, forgotten limp/scar/cast in later scenes |
| **Character status (missing / dead / resurrected)** | `relationships/`, `plotlines/`, `events/`, `indexes/knowledge.json`, later `chapters/` | Dead character speaking later, characters grieving before learning of death, unresolved obligations |
| **Relationship shift (betrayal / estrangement / romance)** | `events/`, `plotlines/`, `indexes/knowledge.json`, `manuscript/chapters/` | Tone whiplash in adjacent chapters, characters acting warm after an unresolved breach |
| **Secret / clue timing** | `indexes/knowledge.json`, `indexes/setups.json`, `plotlines/`, `manuscript/chapters/` | Accidental character omniscience, premature payoff, broken mystery fair-play |
| **Event date / order / location** | `timelines/`, `indexes/timeline.json`, `locations.json`, `characters/` | Impossible travel times, character in two places at once, wrong season/weather |
| **Location rename / destruction / geography** | `events/`, `manuscript/chapters/`, `world/history/`, `locations.json` | Travel duration mismatch, characters visiting a destroyed building, stale place names |
| **World rule / magic / technology constraint** | `events/`, `plotlines/`, `manuscript/chapters/`, `world/rules/` | Earlier scenes breaking new limitation, invalidated climax solution |
| **Plotline removal / restructuring** | `events/`, `indexes/setups.json`, `characters/`, `outlines/` | Orphaned foreshadowing setups, characters left without motivation |

## Change impact checklist

For every consequential change (`revisions/chg-NNN.md`), document:

1. **What changed** (entity IDs, old value -> new value).
2. **Why and who authorized it** (user instruction or `decisions/dec-NNN.md`).
3. **Affected records** (entity Markdown files + `indexes/*.json`).
4. **Affected chapters/scenes** (already-written text requiring revision vs unwritten outlines).
5. **Affected future obligations** (setups, promises, dependencies).
6. **Contradictions introduced** (explicitly listed until resolved).
7. **Verification run** (`continuity-audit.py` + `timeline-check.py` results).
