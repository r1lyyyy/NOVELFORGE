---
name: plot-architecture
description: >
  Designs and maintains main plots, subplots, antagonist plotlines, cause-and-effect
  chains, conflict escalation, and coincidence discipline while managing all twelve
  plotline lifecycle states and dependencies in indexes/plotlines.json. Use when
  building a central storyline, adding or retiring a subplot, giving an antagonist
  independent off-page agency, fixing episodic "and then" plotting, or tracking
  dormant and intersecting plotlines. Not for braiding parallel multi-protagonist
  storylines (use multi-strand-plotting), mystery clue design (use
  mystery-suspense-intrigue), optional named structural templates (use
  narrative-frameworks), or whole-novel structural rewrites (use
  developmental-structural-edit).
---

# Plot Architecture

Owns the causal backbone of a novel: how main plots, subplots, and off-page antagonist plotlines generate movement through choice and consequence, how pressure escalates without melodrama, and how every `plot-*` record stays synchronized across its full lifecycle in persistent memory. Plot architecture never forces a single template; it serves whatever dramatic engine—external crisis, quiet domestic erosion, character inquiry, or sprawling conflict—the author's premise requires.

## When to use

- Designing the primary narrative engine, subplots, or an antagonist's independent plan (`creation`, `development`).
- Auditing why a story feels episodic ("and then, and then") or why stakes feel repetitive (`analysis`).
- Registering, advancing, suspending, reopening, resolving, or deliberately abandoning a `plot-*` strand (`introduction`, `modification`, `resolution`, `removal`).
- Controlling coincidences so luck creates complications rather than cheap rescues.

**When not to use:** Hand off braided multi-protagonist convergence to `$multi-strand-plotting`, clue/red-herring mystery mechanics to `$mystery-suspense-intrigue`, optional macro templates (Three-Act, Kishōtenketsu, etc.) to `$narrative-frameworks`, and full-draft restructuring to `$developmental-structural-edit`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `indexes/plotlines.json`, `indexes/events.json`, `indexes/characters.json`, and the specific `plotlines/plot-*.md` files being touched.
- **Write / update (only for creation/development/modification/resolution/removal, never during pure analysis):**
  - Create or update `plotlines/plot-<slug>.md` using stable IDs (`plot-*`).
  - Synchronize `indexes/plotlines.json` (`id`, `title`, `kind`, `status`, `canon_status`, `file`, `introduced_chapter`, `last_touched_chapter`, `resolved_chapter`, `characters`, `depends_on_plotlines`, `depends_on_events`, `events`, `dormant_threshold_chapters`, `summary`).
  - Log canon-affecting structural changes in `revisions/change-log.md`; if deliberately abandoning an established plotline, record user approval in `decisions/dec-NNN.md` and never delete the plotline file.

## Workflow

1. **Inspect active canon and creative mode.** Read `PROJECT.md` and `indexes/plotlines.json`. Separate established `canon` strands from `proposed` brainstorms. Respect the author's tone—quiet literary causality differs from thriller causality.
2. **Define each plotline's causal engine.** For every `plot-*`, state its dramatic question, participating `char-*` IDs, opposing/complicating force (person, institution, environment, or internal contradiction), and concrete cost if left unresolved.
3. **Build the off-page antagonist / opposing track.** Even when the opposing force is not a villain, map what it actively does *between* the protagonist's scenes. If the protagonist took a week off, how would the situation worsen on its own?
4. **Verify "therefore / but" linkage.** Walk major beats in order. Replace "and then" leaps with either **therefore** (direct consequence of a prior choice) or **but** (an active counter-move, constraint, or cost triggered by the previous beat).
5. **Map subplot integration and dependencies.** Link each subplot to the main line via at least one structural bridge: shared resource/clock, thematic mirror/contrast, relationship pressure, or causal collision (`depends_on_plotlines`, `depends_on_events`).
6. **Assign lifecycle status and dormancy threshold.** Set the exact controlled `status` in `plotlines/plot-*.md` and `indexes/plotlines.json`. Update `last_touched_chapter` whenever a chapter advances the strand.
7. **Run continuity verification.** Check for orphaned dependencies, stale dormant threads, or unapproved abandonment.

## Craft principles and decision rules

### 1. The twelve plotline lifecycle states

Every entry in `indexes/plotlines.json` must hold exactly one controlled state. Never delete a plotline to hide it; transition its status and preserve history.

| State | Operational meaning | Required record rule |
|-------|---------------------|----------------------|
| `proposed` | Brainstormed idea, not yet approved | Ignored by continuity obligation audits |
| `planned` | Approved for future introduction | Tracked in roadmap; `introduced_chapter: null` |
| `introduced` | Hook or inciting pressure placed on page | Set `introduced_chapter` |
| `active` | Currently advancing in recent chapters | Keep `last_touched_chapter` current |
| `developing` | Mid-arc escalation or deepening stakes | Link escalating `evt-*` IDs |
| `intersecting` | Actively colliding with another `plot-*` | Populate `depends_on_plotlines` and shared `evt-*` |
| `complicated` | Reversal, new obstacle, or cost added | Update dependencies and affected characters |
| `suspended` | Deliberately paused with explicit in-story reason | Document pause reason; exempt from short-term dormancy alerts |
| `dormant` | Untouched beyond normal cadence | Audit if gap exceeds `dormant_threshold_chapters` |
| `resolved` | Concluded (closed or intentionally open) | Set `resolved_chapter`; preserve full file |
| `abandoned` | Deliberately dropped by user decision | Link `decisions/dec-NNN.md`; distinct from forgotten |
| `reopened` | Previously `resolved` or `dormant`, reactivated | Retain prior resolution/dormancy entry in lifecycle history |

### 2. Escalation by narrowing options, not inflating volume

Generic AI plotting escalates by making each setback louder (bigger fight, bigger explosion, higher body count). Real escalation narrows the protagonist's viable paths and deepens personal cost:

- **Cost escalation:** Solving Problem A requires sacrificing something needed for Relationship B or Value C.
- **Irreversibility:** Early moves can be walked back; mid- and late-story choices close exits permanently.
- **Diagnostic escalation:** Early scenes reveal *what* is wrong; later scenes reveal *why* the protagonist's own assumptions or loyalties sustain the problem.
- **Quiet escalation:** In literary or domestic fiction, escalation can move inward—smaller rooms, harder silences, sharper moral compromises—while still tightening pressure.

### 3. Coincidence discipline

- **Coincidence into trouble** (an unexpected storm, an overheard remark at a station, a chance encounter that triggers the premise) is usually accepted by readers, especially early.
- **Coincidence out of trouble** (an unplanted ally arriving mid-crisis, a conveniently unlocked door, an enemy making an out-of-character blunder) erodes narrative trust.
- If a late coincidence is essential to the premise or theme (for example, absurdist or fateful irony), plant the underlying vulnerability, probability, or thematic logic earlier and track it in `indexes/setups.json`.

### 4. Subplots must earn oxygen

A subplot earns pages when it does at least two of the following: complicates the main plot's timing or resources, forces a character choice that alters the main plot's outcome, refracts the central theme from an opposing angle, or creates emotional stakes the main plot threatens. Subplots that run on isolated tracks with zero causal or thematic pressure turn into padding.

## Gotchas

- **Antagonist freeze-frame** -> The opposing force sits idle whenever the protagonist is off-stage, only acting when the POV enters the room -> Maintain a parallel off-page antagonist track (`kind: "antagonist"`) whose moves advance by timeline order regardless of POV presence.
- **Episodic bead-stringing** -> Chapters connect by "and then they went to..." rather than consequence -> Audit scene-to-scene links; require either a causal consequence ("therefore"), a counter-move ("but"), or an intentional structural juxtaposition (in episodic/literary forms, flag the thematic bridge explicitly).
- **Silent subplot disappearance** -> A subplot goes untouched for ten chapters without becoming `suspended` or `abandoned` -> Track `last_touched_chapter` and `dormant_threshold_chapters` in `indexes/plotlines.json` and review dormancy before every act or milestone.
- **Conflating resolution with deletion** -> Deleting a finished or cut `plot-*.md` breaks event references and hides canon history -> Transition to `resolved` (with `resolved_chapter`) or `abandoned` (with `decisions/dec-NNN.md`) and keep the file intact.
- **Rubber-band stakes** -> Characters survive a high-stakes setback and immediately return to the exact status quo -> Record tangible aftermath via `$narrative-events-consequences` so every major beat leaves a lasting change in leverage, resources, or relationships.

## Verification

- **Automated (when Python and project directory are available):**
  - `python3 scripts/validate-project.py <project-dir> --strict` — confirms valid `plotline_status` enums, ID syntax (`plot-*`), and file links.
  - `python3 scripts/continuity-audit.py <project-dir>` — catches orphaned plotlines, missing `depends_on_events` targets, and stalled threads past `dormant_threshold_chapters`.
- **Manual fallback checklist:**
  - Every active `plot-*` has a clear dramatic question, participating `char-*` IDs, and an opposing force with off-page agency.
  - No late rescue depends on an unplanted coincidence.
  - All `plotlines/plot-*.md` status headers match `indexes/plotlines.json`.
  - Any `abandoned` plotline cites an explicit user decision (`decisions/dec-NNN.md`) rather than silently vanishing.

## Related skills

- `$multi-strand-plotting`: Braiding parallel storylines and timing multi-strand convergence.
- `$narrative-events-consequences`: Recording `evt-*` milestones and cascading plausible fallout.
- `$foreshadowing-payoff-ledger`: Planting early causality for late reveals and payoffs.
- `$narrative-frameworks`: Optional structural lenses when the user wants a named macro blueprint.
- `$change-impact-analysis`: Tracing downstream breakage before cutting or restructuring an existing plotline.
