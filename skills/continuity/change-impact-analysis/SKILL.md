---
name: change-impact-analysis
description: >
  Traces the NOVELFORGE Canon Dependency Graph (Characters, Relationships, Events,
  Plotlines, Chapters, Scenes, Worldbuilding, Timeline, Knowledge, Setups) before
  executing any consequential modification, removal, or retcon, producing a
  revisions/chg-NNN.md impact memo and updating revisions/change-log.md. Use
  before altering established character traits, fates, timelines, locations, or
  world rules. Not for adjudicating authority conflicts (use canon-management) or
  rewriting chapter prose (use workflow-revise-chapter).
---

# Change Impact Analysis

Maps the full blast radius of a proposed or authorized story change *before* a single canonical file or chapter is edited. Novel edits almost never stay local: moving a betrayal two chapters earlier breaks epistemic legality, changing a character's age breaks school/family timelines, and cutting a subplot orphans planted foreshadowing. This skill traverses the Canon Dependency Graph, separates hard contradictions from soft emotional or motivational ripples, documents every downstream touchpoint in `revisions/chg-NNN.md`, and hands off an exact repair manifest to revision workflows.

## When to use

- Before executing **any** consequential `modification`, `removal`, or `retcon` touching Level 3 canon (`CANON.md`, entity records, `indexes/*.json`) or Level 4 written manuscript chapters (`manuscript/chapters/ch-*.md`).
- When the user asks "what breaks if we change X?" or "what would we need to rewrite if Elena didn't die in Chapter 8?" (`analysis` mode — trace impact without mutating files).
- Before restructuring an act, cutting a character/plotline, renaming or destroying a location, tightening a magic/tech rule, or shifting a timeline anchor.

**When not to use:** Hand off authority precedence and user decision recording to `$canon-management`, detecting unknown existing errors across an unchanged draft to `$continuity-auditing`, sequencing multi-pass manuscript rewrites across many editorial notes to `$revision-planning`, and editing the actual prose of a single chapter to `$targeted-scene-chapter-revision` or `$workflow-revise-chapter`.

## Inputs and project memory

- **Read first:** `CANON.md`, `revisions/change-log.md`, relevant `decisions/dec-*.md`, and all `indexes/*.json` nodes connected to the target entity/event/rule (`characters.json`, `relationships.json`, `plotlines.json`, `events.json`, `locations.json`, `timeline.json`, `knowledge.json`, `setups.json`, `world-rules.json`), plus the affected `manuscript/chapters/ch-*.md` and `outlines/`.
- **Write / update:**
  - `revisions/chg-NNN.md` (zero-padded sequential change impact memo, status `pending_review` during pre-edit analysis or `applied` once reconciled).
  - `revisions/change-log.md` (append summary row linking `chg-NNN.md` and `dec-NNN.md` once the change is authorized/applied).
  - **Do NOT silently mutate entity records or chapter prose during impact analysis.** Present the blast radius first unless the user explicitly instructed end-to-end execution of a fully scoped change.

## Workflow

1. **Pinpoint the exact mutation.** Define target entity ID(s), exact field(s) changing (`old value -> new value`), operation type (`modification`, `removal`, `retcon`), and authorization status (already authorized via Level 1/2 `decisions/dec-NNN.md`, or exploratory `analysis` only).
2. **Traverse the Canon Dependency Graph (direct + secondary hops).** Walk every outbound edge from the mutated node using the dependency table below. Follow at least two hops: e.g., `Character death retcon -> Relationship status -> Knowledge ledger -> Later Chapter dialogue`.
3. **Partition impact into four concrete buckets:**
   - **Canonical records & indexes:** Exact Markdown files + `indexes/*.json` entries to update (and any files moving directories, e.g., `characters/active/` <-> `characters/deceased/`).
   - **Already-written prose (Level 4):** Exact `manuscript/chapters/ch-*.md` chapters and scenes containing lines, actions, or assumptions invalidated by the change (flagging drafts to archive in `manuscript/archived/` before editing).
   - **Unwritten plans & obligations (Level 5):** Outlines, planned payoffs in `indexes/setups.json`, and future character motivations affected.
   - **Hard vs soft ripples:** Separate *hard continuity breaks* (dead person speaking, wrong age, secret leak, broken rule) from *soft narrative ripples* (emotional tone shift, weakened motivation, altered pacing or thematic echo).
4. **Surface hidden traps and non-obvious casualties.** Explicitly check for orphaned setups (`indexes/setups.json`), stranded knowledge states (`indexes/knowledge.json`), invalid travel windows, and deleted historical lineage.
5. **Draft `revisions/chg-NNN.md`.** Record the full trace, list every contradiction that would be introduced until repaired, and propose the cleanest repair sequence (usually canon/index updates first, then chapter revisions chronologically from earliest affected chapter forward).
6. **Gate execution and verify post-repair.** Pause for user confirmation when the blast radius is wide or irreversible; after execution completes, update `revisions/change-log.md`, mark `chg-NNN.md` applied, and run `scripts/continuity-audit.py` + `scripts/timeline-check.py`.

## Canon Dependency Graph traversal map

```text
Characters ──► Relationships ──► Events ──► Plotlines ──► Chapters / Scenes
     │                               │            │              │
     ▼                               ▼            ▼              ▼
 Knowledge Ledger              Timeline     Setups / Payoffs  Worldbuilding / Rules
```

| Mutated node | Mandatory first-hop checks | Easy-to-miss second-hop casualties |
|--------------|----------------------------|------------------------------------|
| **Character age / birthday / backstory** | `characters/`, `relationships/`, `events/`, `timelines/` | Parent/sibling age gaps, flashback ages, historical event overlap, career/school timelines |
| **Character traits / injuries / possessions** | `characters/`, `events/`, written `chapters/` | Dialogue references to scars/handedness, earlier scenes using an item now removed |
| **Character status (missing / dead / alive)** | `relationships/`, `plotlines/`, `events/`, `knowledge.json`, later `chapters/` | Telepathic grief timing, unfulfilled debts/promises, witnesses, inheritance/estate fallout |
| **Relationship shift (betrayal / estrangement / romance)** | `relationships/`, `events/`, `plotlines/`, `knowledge.json`, adjacent `chapters/` | Adjacent-chapter tone whiplash, third-party triangle coalitions, altered alibis |
| **Secret or clue timing** | `knowledge.json`, `setups.json`, `plotlines/`, `chapters/` | Accidental omniscience in intervening chapters, broken mystery fair-play, premature payoff |
| **Event date / order / location** | `timeline.json`, `timelines/`, `locations.json`, `characters/` | Impossible travel times, simultaneous double-presence, season/weather/daylight mismatch |
| **Location rename / destruction / layout** | `locations.json`, `events/`, `world/`, `chapters/` | Stale place names in dialogue (check `former_names`), characters visiting ruined sites |
| **World rule / magic / tech constraint** | `world-rules.json`, `world/rules/`, `events/`, `chapters/` | Earlier scenes violating new cost/limit, climax solution suddenly illegal |
| **Plotline removal / merge / reorder** | `plotlines.json`, `events/`, `setups.json`, `characters/`, `outlines/` | Orphaned foreshadowing clues, characters losing scene motivation, pacing holes |

## Gotchas

- **Stopping after one hop** -> changing an event date updates `timeline.json` and `master-timeline.md`, but misses that Character B now learns a secret *after* the chapter where they confronted the traitor -> always follow secondary hops into `knowledge.json`, `setups.json`, and `relationships.json`.
- **Searching only `indexes/*.json` and skipping drafted prose** -> casual dialogue mentions ("ever since the bridge burned in '98") are not always indexed -> grep/scan affected `manuscript/chapters/*.md` for names, dates, traits, places, and key props before declaring the impact complete.
- **Treating impact analysis as permission to execute** -> user asks "what would happen if we cut Thomas?" and the agent immediately edits six chapters and deletes his profile -> stay read-only (plus `status: pending_review` memo) until the user authorizes execution.
- **Fixing chapters out of chronological order** -> revising Chapter 9 before Chapter 4 forces double work when Chapter 4's revised beat shifts emotional carryover -> sequence chapter repairs in earliest-causal-impact order.
- **Erasing pre-retcon history** -> overwriting `chg-NNN` targets without archiving superseded chapters in `manuscript/archived/` destroys rollback safety -> record archive paths inside `revisions/chg-NNN.md`.

## Verification

- **Automated (when Python is available):** Run baseline checks before and after applying a logged change:
  ```bash
  python3 scripts/validate-project.py <project-dir> --strict
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Record all script outcomes in the `## Verification results` section of `revisions/chg-NNN.md`.
- **Manual fallback checklist:**
  - Every mutated entity ID and `old -> new` value is stated explicitly in `revisions/chg-NNN.md`.
  - Both direct (`indexes/*.json`) and indirect (`manuscript/chapters/` prose mentions, `setups.json`, `knowledge.json`) dependencies were checked.
  - Every introduced contradiction is explicitly listed with a repair target until resolved.
  - `revisions/change-log.md` links `chg-NNN.md` and `dec-NNN.md` once applied.

## Resources

- Read `references/dependency-ripple-matrix.md` for deep step-by-step propagation checklists across all 9 high-risk canon mutations (retcons, deaths, timeline shifts, world-rule changes, and plotline cuts).

## Related skills

- `$canon-management`: enforces authorization levels and logs `decisions/dec-NNN.md` before a retcon proceeds.
- `$workflow-revise-chapter`: executes the surgical chapter-by-chapter repairs mapped by this impact memo.
- `$revision-planning`: converts large multi-chapter impact memos into sequenced editorial passes.
- `$continuity-auditing`: verifies zero residual contradictions after repairs are applied.
- `$timeline-chronology`: recalculates elapsed time, ages, and travel windows when events move.
