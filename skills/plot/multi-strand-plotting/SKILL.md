---
name: multi-strand-plotting
description: >
  Architects parallel, braided, and colliding multi-storyline novels—such as two,
  three, or more interconnected threads converging across protagonists, factions,
  or eras. Manages strand independence, cross-strand handoffs, intersection timing,
  screen-time balance, and dependency matrices in indexes/plotlines.json. Use when
  weaving interconnected storylines, fixing one thread that feels like filler, or
  planning when separate arcs collide. Not for single-track causal plotting (use
  plot-architecture), POV voice sequencing mechanics (use multi-pov-architecture),
  nonlinear time scrambling or nested frames (use nonlinear-experimental-structure),
  or macro tension curves (use pacing-and-tension).
---

# Multi-Strand Plotting

Designs and balances novels built from two or more distinct narrative strands that run in parallel, weave together, or collide. Where `$plot-architecture` governs causality inside a plotline, multi-strand plotting governs the *architecture between plotlines*: ensuring every strand earns reader investment on its own terms, hits cross-strand echoes before full convergence, and collides at moments that multiply dramatic irony rather than merely dumping casts into one room.

## When to use

- Designing a multi-protagonist, ensemble, geopolitical, or dual-timeline story where separate threads converge (`creation`, `development`).
- Diagnosing why readers skip or resent one storyline while waiting to return to another (`analysis`).
- Planning staggered intersection points, causal ripples across strands, and cross-strand dependency matrices (`development`, `modification`).
- Balancing strand cadence so no thread freezes awkwardly while another sprint-advances across weeks (`audit`, `modification`).

**When not to use:** Hand off single-plotline causal mechanics and lifecycle registration to `$plot-architecture`, POV chapter voice contrast and head-hopping prevention to `$multi-pov-architecture`, non-chronological ordering or nested frame structures to `$nonlinear-experimental-structure`, and chapter-level pacing curves to `$pacing-and-tension`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `indexes/plotlines.json`, `indexes/timeline.json`, `indexes/events.json`, `indexes/characters.json`, and `timelines/master-timeline.md`.
- **Write / update (only for creation/development/modification, never during pure analysis):**
  - Update cross-strand `depends_on_plotlines`, `depends_on_events`, `status` (especially `intersecting` and `suspended`), and `dormant_threshold_chapters` in `plotlines/plot-*.md` and `indexes/plotlines.json`.
  - Document the cross-strand convergence map in `outlines/` (if an outline exists) and synchronize cross-strand timeline alignment in `timelines/master-timeline.md`.
  - Record major convergence shifts or strand merges in `revisions/change-log.md`.

## Workflow

1. **Audit each strand's standalone gravity.** Before braiding, test every strand independently: does it have its own immediate dramatic question, active agent, and local stakes in the opening quarter, or does it exist only to deliver a MacGuffin to Strand A in Chapter 24?
2. **Choose the braiding topology.** Identify how the strands relate—and match the author's intent rather than forcing convergence if thematic parallelism is the goal:
   - **Converging funnel:** Separate threads physically collide into one shared crisis.
   - **Echoing braid:** Strands rarely or never meet in person, yet decisions in one reshape the world or thematic meaning of another (e.g., policymaker and citizen; ancestor and descendant).
   - **Asymmetric satellite:** One spine strand anchors the book while shorter satellite strands illuminate rival factions, consequences, or opposing moral vantage points.
   - **Relay / baton:** One strand's climax hands a literal object, consequence, or secret to the next strand's opening.
3. **Build the cross-strand dependency matrix.** Map every point where Strand X's event alters Strand Y's constraints, information, location, or emotional weather—even before characters ever meet.
4. **Design staggered pre-collision touches.** Seed early indirect contacts (shared rumors, institutional fallout, crossed paths, mismatched interpretations of the same event) so the eventual collision feels earned rather than arbitrary.
5. **Calibrate strand cadence and time dilation.** Check elapsed time per strand in `indexes/timeline.json`. Decide whether strands run strictly synchronous or at different temporal speeds—and mark any deliberate temporal offset explicitly so convergence dates stay mathematically possible.
6. **Choreograph chapter handoffs.** Cut away from Strand A on an active turn or resonant question—not exclusively cheap cliffhangers—and open Strand B with a thematic echo, ironic contrast, or causal repercussion of what just happened in Strand A.
7. **Synchronize records and verify.** Update `indexes/plotlines.json` (`intersecting` links) and validate timeline alignment.

## Craft principles and decision rules

### Cross-strand convergence matrix (diagnostic template)

Use this matrix during planning or editing to confirm strands actually need one another:

| Strand ID | Standalone Engine | First Indirect Touch | Causal Pressure Sent To | Causal Pressure Received From | Major Convergence `evt-*` |
|-----------|-------------------|----------------------|-------------------------|-------------------------------|---------------------------|
| `plot-a` | Core goal & risk | Ch 3 (hears rumor of B's act) | `plot-b` (closes border) | `plot-c` (leaked memo) | `evt-summit-collapse` |
| `plot-b` | Core goal & risk | Ch 4 (pays price of A's act) | `plot-c` (witness flees) | `plot-a` (supply cutoff) | `evt-summit-collapse` |
| `plot-c` | Core goal & risk | Ch 6 (intercepts B's trail) | `plot-a` (exposes cover-up) | `plot-b` (corrupted data) | `evt-summit-collapse` |

If any row has empty "Sent To" *and* empty "Received From" cells across the first two-thirds of the book—and the book is not an intentionally parallel thematic triptych—that strand is structurally orphaned.

### Fixing the "boring strand" syndrome

When one storyline drags compared to the others, the culprit is almost never "needs more action." Diagnose the real structural deficit:

- **Delayed stakes:** Strand A already has life-or-death tension while Strand B is still doing worldbuilding setup. *Remedy:* Give Strand B a sharp local problem immediately, even if its macro significance emerges later.
- **Redundant function:** Two strands answer the exact same question or showcase the same faction perspective. *Remedy:* Differentiate their information access, moral vantage point, or merge them.
- **Unbalanced wait times:** Abandoning a strand for 80+ pages forces readers to re-learn names and stakes on return. *Remedy:* Tighten `dormant_threshold_chapters` or insert a compact bridge scene—unless long absence is a deliberate structural surprise (document `status: suspended`).
- **Cliffhanger fatigue:** Ending every single strand cut on a faux-lethal cliffhanger trains readers to resent the cut rather than enjoy the next strand. Alternate between urgent turns, ironic reframings, and quiet thematic pivots.

### Collision timing rules

- **Don't collide all strands at once on page 350.** Stagger intersections (A meets B's fallout early; B and C collide mid-book; A's truth detonates C's loyalty late) so convergence compounds rather than flattening the cast into one overcrowded room.
- **Preserve dramatic irony at the seam.** When characters from Strand A and Strand B finally meet, audit `indexes/knowledge.json`: what does the reader know about B that A completely misreads? That asymmetry is the highest payoff of multi-strand fiction.

## Gotchas

- **Clock drift across parallel strands** -> Strand A covers three days across five chapters while Strand B covers three months in three chapters, yet they meet on the same Tuesday -> Map elapsed hours/days per chapter in `indexes/timeline.json` and run `timeline-check.py` before locking convergence scenes.
- **Mechanical round-robin lockstep** -> Forcing strict A-B-C-A-B-C rotation even when Strand B has nothing to contribute produces padded filler chapters -> Sequence by dramatic pressure and information timing; uneven strand frequency is valid if deliberate and grounded.
- **The late-convergence taxi cab** -> Three strands ignore each other for 75% of the novel, then abruptly show up at the same warehouse -> Seed indirect causal links (shared institutions, consequences, rumors, witnesses) in the first third so the world already feels single and interconnected.
- **Information echo repetition** -> Two strands witness or discuss the same event and explain it twice to the reader -> Show the event once in full; in the second strand, show only the *different interpretation*, hidden consequence, or blind spot.
- **Cast overload at the junction** -> Merging three full ensembles into one finale leaves half the characters standing mute -> Assign clear roles before the collision; let some threads resolve or branch just prior to the junction so the converging room stays human-scale.

## Verification

- **Automated (when Python and project directory are available):**
  - `python3 scripts/continuity-audit.py <project-dir>` — checks dormant strands, broken `depends_on_plotlines`/`depends_on_events` links, and impossible simultaneous character presence across strands.
  - `python3 scripts/timeline-check.py <project-dir>` — verifies elapsed time, travel feasibility, and synchronous convergence dates across parallel tracks.
- **Manual fallback checklist:**
  - Every strand passes the standalone-gravity check in its opening third.
  - Cross-strand causal dependencies are recorded in `indexes/plotlines.json` (`depends_on_plotlines`, `depends_on_events`).
  - No strand repeats exposition already dramatized in another strand.
  - Knowledge asymmetry at strand intersections matches `indexes/knowledge.json`.

## Related skills

- `$plot-architecture`: Single-strand causal engines and plotline lifecycle states.
- `$multi-pov-architecture`: Rotating POV voices, screen-time ratios, and preventing head-hopping.
- `$timeline-chronology`: Synchronizing simultaneous events, travel times, and parallel tracks.
- `$pacing-and-tension`: Balancing momentum and breathing room across interleaved chapters.
- `$knowledge-state-tracking`: Auditing epistemic asymmetry when strands collide.
