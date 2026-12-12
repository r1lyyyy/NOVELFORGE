---
name: character-arcs-transformation
description: >
  Designs and tracks longitudinal character development across a novel or series,
  including growth, corruption, redemption, disillusionment, regression, deterioration,
  flat or stagnation arcs, radical transformation, and event-driven turning points.
  Use when plotting how a character changes or refuses to change over chapters,
  diagnosing an abrupt or unearned shift, or mapping backsliding and turning points.
  Not for static psychological architecture (use character-psychology), two-character
  bond trajectories (use relationship-evolution), or full-manuscript structural
  overhauls (use developmental-structural-edit).
---

# Character Arcs & Transformation

Architects believable longitudinal change—and deliberate non-change—driven by accumulating events, moral costs, and human relapse rather than formulaic beat sheets or sudden epiphanies. It honors whatever trajectory the author's story calls for, from quiet inward shifts and tragic deterioration to steadfast or circular stagnation arcs.

## When to use

- Use when planning how a protagonist, antagonist, or major supporting character evolves across chapters or across a multi-book series (`development`).
- Use when diagnosing why a character's change feels rushed, unearned, overly tidy, or repetitive (`analysis`).
- Use when mapping turning points, relapses, corruption spirals, redemptions, or deliberate flat/stagnation arcs.

**When not to use:** Hand off static desire/need/flaw design to `$character-psychology`, interpersonal drift between two characters to `$relationship-evolution`, scene-level emotional texture to `$human-emotional-realism`, and whole-novel plot restructuring to `$developmental-structural-edit`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `CREATIVE-BRIEF.md` (intended tone, tragic/comic/open ambition), the target `characters/*/char-*.md`, `indexes/events.json`, `indexes/plotlines.json`, `relationships/rel-*.md` tied to the character, and any existing `outlines/` (if the user uses outlines).
- **Write / update (only during approved development or modification, never during pure analysis):**
  - Append planned arc milestones (marked `proposed` until drafted) or drafted turning-point entries to `## Lifecycle & history log` in `characters/*/char-*.md`.
  - Link causal turning-point events in `events/evt-*.md` and `indexes/events.json`.
  - Log approved changes to an existing planned arc in `revisions/change-log.md`.

## Workflow

1. **Confirm intended trajectory without forcing a convention.** Check `CREATIVE-BRIEF.md` and the user's request. Never assume a positive growth arc—confirm whether the character is heading toward growth, corruption, redemption, disillusionment, deterioration, regression, a steadfast catalyst arc, a trapped/circular stagnation arc, or an intentionally open trajectory.
2. **Establish the baseline operating state.** Document how the character behaves *before* pressure escalates: their default tactic, the worldview rule keeping them afloat, and the concrete proof of that habit in an early scene.
3. **Anchor inflection points to canonical events.** Map 3–6 event-driven pressure points (fewer for spare literary arcs, more for long epics or series) where the character's old tactic is tested against rising cost:
   - What concrete event forces a choice (`evt-*`)?
   - How does the character first try to solve it with their *old* habit?
   - What exact cost—practical, relational, or moral—does that attempt produce?
4. **Build in oscillation and friction.** Real change is uneven. Insert at least one moment of partial progress followed by reflexive backsliding under stress, or one moment during a corruption/deterioration arc where the character almost turns back and chooses not to.
5. **Prove change through parallel behavioral contrast.** Define an observable late-story action that echoes an early-story situation and reveals the shift (or tragic refusal to shift) *through behavior*, never a neat monologue announcing "I used to be X, now I am Y."
6. **Synchronize records and check pacing.** Update `characters/*/char-*.md`, verify turning points align with `indexes/plotlines.json` and `indexes/events.json`, and flag any chapter gaps where a shift happens off-page without sufficient cause.

## Craft principles and decision rules

- **Events break illusions; speeches almost never do.** A character who changes worldview solely because a mentor delivered an eloquent paragraph feels puppeted. Let real consequences—losing a witness, hurting someone they meant to shield, winning the prize and feeling sick—force the interior recalculation.
- **No mandatory beat percentages.** Do not force a "midpoint shift at 50%" or "dark night of the soul at 75%" onto novels using episodic, Kishōtenketsu, circular, or quiet literary pacing. Place turning points where causal pressure genuinely peaks.
- **Flat and stagnation arcs still move.** A steadfast or trapped character does not stay inert. Pressure tests their conviction or exposes the shrinking walls around their denial; what shifts is the *cost* of staying the same and how surrounding characters react to them.
- **Corruption works by rationalized inches.** Believable moral descent rarely starts with cartoon villainy. Start with one defensible compromise made for a good reason, then show how concealing or defending that first compromise makes the second compromise feel mandatory.
- **Redemption requires sustained unrewarded cost.** One heroic gesture or tearful apology does not erase ten chapters of betrayal. Earned redemption shows the character accepting consequences, enduring mistrust without demanding instant forgiveness, and acting decently when no one is applauding.
- **Track micro-shifts across chapters.** Between major turning points, plant small behavioral markers—a hesitation where they once barked an order, a boundary they finally keep, a small cruelty they stop apologizing for—so the culminating choice feels inevitable in hindsight.

### Trajectory comparison snapshot

| Arc type | Starting defense | Inflection engine | Late behavioral proof |
|----------|------------------|-------------------|-----------------------|
| **Growth** | Outdated survival rule | Cost of rule outweighs safety it buys | Chooses harder honesty despite real loss |
| **Corruption** | Principled or ordinary self-image | "Just this once" compromise snowballs | Performs harm smoothly without prior guilt |
| **Redemption** | Denial, evasion, or self-serving habit | Confronted with unvarnished harm done | Accepts cost without bargaining for absolution |
| **Deterioration** | Fragile stability or coping structure | Compounding strain strips supports | Paranoia, obsession, or collapse replaces judgment |
| **Flat (Steadfast)** | Grounded truth or stubborn integrity | World tries to bribe or break them | Holds line at peak cost; others change around them |
| **Flat (Stagnation)** | Self-deception or fear of rupture | Clear exit appears repeatedly | Steps back into the familiar cage by choice |

## Gotchas

- **The off-page personality transplant** -> character leaves Chapter 6 bitter and arrives in Chapter 11 wise and serene after a time skip -> leaves the reader unconvinced; dramatize at least the catalytic break or show unresolved friction persisting after the gap.
- **The lecture-triggered epiphany** -> a friend diagnoses the protagonist's flaw in one conversation and the protagonist instantly reforms -> violates human defensiveness; let truth land angrily, get rejected first, and sink in only when confirmed by lived consequence.
- **Forcing a happy arc onto a tragedy or satire** -> softening a protagonist's ruin or adding a redeeming lesson at the finish against `CREATIVE-BRIEF.md` -> betrays tone and author intent; protect bleak, circular, and ambiguous trajectories when requested.
- **Linear staircase syndrome** -> character improves cleanly by 10% every chapter without hesitation or relapse -> reads engineered; add uneven backsliding when fatigued, scared, or provoked.
- **Confusion between plot victory and inner shift** -> assuming winning the climactic confrontation automatically completes the character arc -> separate external plot outcome (`plotlines/`) from internal transformation; a character can win the external goal while failing internally, or lose externally while transforming.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  ```
  Verify every arc milestone references valid chronological `timeline_order` and existing `evt-*` / `ch-*` records without out-of-order character shifts.
- **Manual fallback checklist:**
  - Arc direction matches user intent and `CREATIVE-BRIEF.md` (no unrequested redemption or formulaic beat forcing).
  - Every major shift is triggered by an on-page causal event and carries concrete cost.
  - At least one relapse, hesitation, or refused off-ramp prevents mechanical linearity.
  - Final state is demonstrated through observable behavior rather than a self-summarizing speech.
  - `## Lifecycle & history log` in `char-*.md` reflects drafted turning points cleanly.

## Resources

- Read [references/arc-trajectories.md](references/arc-trajectories.md) when designing specific corruption, redemption, disillusionment, deterioration, regression, or flat/stagnation trajectories, calibrating relapse cadence, or auditing an arc for unearned shifts.

## Related skills

- `$character-psychology`: Supplies the underlying desire/need fault line, worldview, and defenses that the arc tests.
- `$human-emotional-realism`: Grounds turning points and backsliding in messy, lived emotional truth.
- `$relationship-evolution`: Tracks how a character's internal arc warps, deepens, or fractures key bonds.
- `$narrative-events-consequences`: Ensures major arc-turning events carry realistic external and social fallout.
- `$developmental-structural-edit`: Realigns macro chapter sequencing if an arc audit exposes structural dead zones.
