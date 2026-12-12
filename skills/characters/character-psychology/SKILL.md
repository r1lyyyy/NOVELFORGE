---
name: character-psychology
description: >
  Designs and diagnoses deep character psychology: conscious desires versus underlying
  needs, core flaws, internal contradictions, fears, defensive habits, values, beliefs,
  worldviews, and sympathetic yet unexcused antagonists. Use when deepening a flat
  character, fixing unconvincing motivation, building an antagonist readers understand
  without forgiving, or mapping moral and psychological fault lines. Not for initial
  biography creation and ID setup (use character-creation), longitudinal chapter-by-chapter
  arc planning (use character-arcs-transformation), or visceral moment-to-moment emotional
  execution (use human-emotional-realism).
---

# Character Psychology

Builds coherent, self-contradictory inner architectures that drive behavior organically under pressure instead of reducing characters to trope labels or neat therapy summaries. It grounds protagonists, supporting cast, and antagonists alike in recognizable human logic—especially making antagonists intelligible and emotionally legible without excusing or softening their harm.

## When to use

- Use when a user asks to deepen a character's motivation, worldview, flaws, fears, or moral framework ("why would she stay in this job?", "he feels like a cardboard villain").
- Use when making an antagonist sympathetic or compelling without whitewashing their actions.
- Use during character development (`development`) or manuscript diagnosis (`analysis`) when a character's choices feel plot-mandated rather than psychologically inevitable.

**When not to use:** Hand off initial cast creation and duplicate checking to `$character-creation`, multi-chapter change trajectories to `$character-arcs-transformation`, messy scene-level emotional texture to `$human-emotional-realism`, and interpersonal power dynamics to `$power-imbalance-toxic-dynamics`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `CREATIVE-BRIEF.md` (thematic questions and tonal guardrails), the target `characters/*/char-*.md` profile, connected `relationships/rel-*.md` records, and recent `events/evt-*.md` involving the character.
- **Write / update (only during development/modification, never during read-only analysis):**
  - Update the `## Psychology & interior architecture` section of `characters/*/char-*.md` (preserving existing canonical history).
  - If psychological updates alter established motivation or canon, log the delta in `revisions/change-log.md` (and trace ripple effects via `$change-impact-analysis` if already-written chapters are affected).

## Workflow

1. **Audit existing behavior and constraints.** Read what the character has *already done* in canon and drafted chapters (`manuscript/chapters/`). Build psychology that explains canonical actions cleanly—never silently retcon past behavior to fit a tidier theory.
2. **Map the desire/need/wound fault line.** Separate:
   - **Surface desire (conscious want):** Tangible, specific, immediate goal the character can name and pursue.
   - **Underlying need:** Structural shift in self-relation, truth, or connection the character resists, misidentifies, or only dimly senses.
   - **Formative logic (not necessarily melodramatic trauma):** The earlier environment or lesson that taught the character their current operating rule.
3. **Engineer internal contradictions.** Define at least two genuine, incompatible commitments (values, loyalties, or desires) so hard choices cost the character something real no matter which path they pick.
4. **Translate defenses and worldview into observable habits.** Convert abstract traits ("afraid of abandonment", "cynical") into concrete behavioral rules: what they notice first, how they misread others, what excuses they accept from themselves, and how they react when cornered.
5. **Stress-test antagonist morality (when applicable).** Establish the antagonist's coherent internal rationale, genuine human attachments, and blind spots while keeping the real-world cost of their actions unmistakable on the page.
6. **Sync record and check downstream fit.** Update `characters/*/char-*.md`, mark provisional proposals `proposed` if user approval is pending, and flag any drafted scenes where prior behavior now clashes with the sharpened psychology.

## Craft principles and decision rules

- **Desire is concrete; need is rarely self-diagnosed.** A character does not wake up wanting "to learn to trust again." They want to buy back the family orchard, bury a witness report, or prove their older sister wrong. Keep conscious goals mundane and actionable; let the deeper need emerge through what achieving—or failing—the goal leaves hollow.
- **Flaws are outdated survival tools.** A believable flaw once worked. Hyper-control kept a chaotic childhood navigable; performative charm prevented violence; rigid rule-following earned safety in an unfair institution. When circumstances change, the old survival rule becomes self-sabotage.
- **Contradiction creates human dimension.** Do not list harmonious adjectives ("kind, brave, patient"). Pair opposing authentic impulses: ruthless professional integrity paired with domestic cowardice; fierce generosity toward strangers paired with score-keeping toward siblings.
- **Sympathetic antagonists never get a moral pardon.** Understanding *why* an antagonist harms others deepens dread and tragedy; excusing them hollows out the conflict. Preserve four separate elements: (1) a recognizable stake or grievance, (2) a distorted moral calculus that feels principled from inside their head, (3) at least one unforced capacity for care, pride, or humor, and (4) clear, unsoftened accountability for the harm they choose to inflict.
- **Avoid therapy-speak self-narration.** Unless a character is explicitly over-therapized as an ironic trait, do not have them label their own attachment style, coping mechanisms, or core wound in neat diagnostic prose. Show the defense in action—rationalization, deflection, selective outrage—and trust the reader to diagnose it.
- **Never force likability or moral symmetry.** Literary, noir, tragic, and satirical characters do not need to be "relatable" or "likable" to be gripping; they need legible motivation, active stakes, and psychological honesty.

### Quick diagnostic: flat trait vs alive psychological engine

| Flat LLM default | Alive psychological rewrite |
|------------------|-----------------------------|
| "Driven by revenge after his brother's death." | Obsessed with exposing the cover-up because admitting his brother was partly reckless would collapse his own myth of the family. |
| "Cold, calculating, ruthless CEO." | Treats emotional mess as contagious inefficiency; secretly terrified that slowing down will force him to confront a decade of estrangement from his daughter. |
| "Loyal to a fault." | Confuses loyalty with being indispensable; panics when friends become self-sufficient and unconsciously engineers crises so they still need him. |
| "Tragic villain who had a bad childhood." | Experienced real institutional betrayal, deduced that mercy is how weak people lose, and now inflicts the exact cruelty he survived while calling it realism. |

## Gotchas

- **Self-aware therapy monologue** -> letting the character neatly explain their wound and flaw in dialogue or interiority -> strips subtext and reads like an author outline; convert self-diagnosis into blind spots, rationalizations, and projection onto other characters.
- **Moral laundering of antagonists** -> adding a pathetic backstory or blaming all evil on a higher villain so the antagonist seems "sympathetic" -> destroys agency and cheapens harm; let the antagonist make deliberate, self-justified choices whose cruelty remains visible.
- **Trait soup without friction** -> stacking eight unrelated quirks and flaws that never collide -> pick 2–3 intersecting axes (value vs desire, fear vs pride) that actively pull the character apart in high-stakes scenes.
- **Backstory determinism** -> treating one childhood incident like a mechanical button explaining every adult action -> layer adult choices, incentives, class/institutional pressure, and accumulated small compromises on top of early history.
- **Plot-puppet motivation** -> making a character take an irrational risk solely because Chapter 9 needs a crisis -> trace what belief or emotional miscalculation makes the bad decision feel *locally logical* to the character in that exact moment.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  ```
  Verify the updated character record remains schema-valid and synchronized with `indexes/characters.json`.
- **Manual fallback checklist:**
  - Surface desire is concrete and testable on the page; underlying need is distinct from it.
  - Character holds at least one active internal contradiction that creates genuine dilemmas.
  - Every major flaw traces to a believable protective logic rather than arbitrary foolishness.
  - If an antagonist, their worldview is internally coherent *without* excusing or erasing the harm they cause.
  - Psychological architecture aligns with all canonical past actions in `events/` and `manuscript/chapters/`.

## Resources

- Read [references/psychological-axes.md](references/psychological-axes.md) when designing complex internal contradictions, mapping defensive mechanisms to observable scene behaviors, building sympathetic-yet-unexcused antagonists, or diagnosing why a protagonist feels passive or flat.

## Related skills

- `$character-creation`: Establishes identity, biography, physical anchors, and canonical `char-*` records before psychological deepening.
- `$character-arcs-transformation`: Tracks how these psychological fault lines evolve, harden, fracture, or transform across the full novel.
- `$human-emotional-realism`: Translates underlying psychological architecture into messy, contradictory moment-to-moment emotional behavior.
- `$theme-and-meaning`: Aligns competing character worldviews with the novel's thematic tension without turning characters into mouthpieces.
- `$character-pov-reliability`: Uses worldview biases and defensive blind spots to shape unreliable narration and skewed perception.
