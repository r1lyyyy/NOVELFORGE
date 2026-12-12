---
name: novel-concept-premise
description: >
  Develops and stress-tests a novel from a one-sentence spark or rough idea into
  a central conflict, story identity, originality check, reader promises, and
  creative constraints without demanding questionnaires or rigid formulas. Use
  when starting a novel from a loose premise, testing whether an idea has
  novel-length weight, sharpening what makes a concept distinct, or salvaging a
  premise that feels thin or derivative. Not for parsing messy briefs or
  authority modes (use creative-brief-intake), genre contracts (use
  genre-identity-blending), or scope roadmaps (use novel-roadmap-scope).
---

# Novel Concept & Premise

Transforms anything from a single evocative image or one-sentence spark into a durable novel concept with a real dramatic engine, distinct identity, honest story promises, and clear creative constraints. Accepts incomplete ideas gracefully and never blocks momentum behind a questionnaire or forces a generic beat formula.

## When to use

- Starting a brand-new novel from a rough premise, vibe, character seed, setting image, or "what if" question (`creation`).
- Stress-testing whether a concept has enough narrative friction and depth to sustain a full novel (`analysis` / `development`).
- Sharpening a premise that feels familiar, passive, or overly conceptual so its human stakes and originality come into focus.
- Articulating the novel's story promises and non-negotiable creative constraints before cast, world, or chapter work begins.

**When not to use:** When the user dumps extensive existing notes, drafts, or rules that need structured parsing and authority-mode setup, lead with `$creative-brief-intake`. Hand off genre contracts to `$genre-identity-blending`, thematic dialectics to `$theme-and-meaning`, length and planning style to `$novel-roadmap-scope`, and series arcs to `$series-architecture`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, and `STORY-BIBLE.md`. Respect every constraint already established; never overwrite the user's original concept spark silently.
- **Write / update (only for `creation` or approved `development`, never during pure `analysis`):**
  - `CREATIVE-BRIEF.md` — core concept, tone/ambition, non-negotiable creative constraints, and story promises (preserve original user phrasing; tag agent-supplied gaps `[ASSUMPTION]`).
  - `STORY-BIBLE.md` — concise premise and central tension summary once approved or provisionally adopted.
  - `CANON.md` — immutable premise anchors only after explicit user confirmation (`canon_status: canon`).
  - `decisions/dec-NNN.md` — log major concept pivots when an existing premise is intentionally altered.

## Workflow

1. **Absorb the spark without interrogating.** Identify what is already alive in the user's input — an atmospheric mood, a moral bind, a relational fracture, an unusual setting, or a high-concept hook. Never demand a 10-question form before offering creative value.
2. **Classify the premise engine.** Determine what actually generates forward pressure (see table below) rather than forcing every novel into a single external-plot mold.
3. **Run the four-part stress test.** Evaluate (a) dramatic friction, (b) protagonist or ensemble agency, (c) novel-length capacity (can this deepen or escalate across chapters, or is it a short-story premise?), and (d) originality versus stock defaults.
4. **Match the active creative mode.**
   - In `collaborative` mode: offer 2–4 distinct, genuinely divergent premise sharpenings with clear tradeoffs (not minor wording variations of one safe idea).
   - In `autonomous` mode: commit to the strongest grounded direction, label every inferred choice `[ASSUMPTION]`, and move forward cleanly.
   - In `director` mode: preserve the user's exact premise parameters and surface only genuine structural vulnerabilities.
5. **Lock story identity, promises, and constraints.** Define what emotional/intellectual experience the book promises its reader, what boundaries it will not cross (e.g., no romantic redemption, no chosen-one prophecy, no tidy wrap-up), and what distinguishes it from closest comps.
6. **Sync memory and hand off.** Update `CREATIVE-BRIEF.md` (and `STORY-BIBLE.md` if initialized), keeping unconfirmed inventions tagged `tentative_canon` / `[ASSUMPTION]`. Ask at most one targeted question only if a genuine fork would send the novel in incompatible directions.

## Craft principles and decision rules

### Five valid premise engines (never force one)

| Premise engine | Core driver | Typical weakness to test for |
|----------------|-------------|------------------------------|
| **Situation / Plot engine** | An external crisis, investigation, quest, heist, or ticking pressure | Premise burns out after Act 1 once the novelty of the hook wears off |
| **Character-pressure engine** | A specific psyche colliding with a destabilizing change or obligation | Protagonist stays passive; events happen *around* them without hard choices |
| **Relational / Ensemble engine** | A family, marriage, rivalry, or group under sustained structural strain | Friction repeats the same argument without shifting leverage or stakes |
| **World-consequence engine** | A speculative rule, historical upheaval, or institution reshaping ordinary life | Rich setting with no personal crucible forcing human action |
| **Formal / Thematic engine** | A structural constraint, unreliable frame, or philosophical inquiry | Clever concept that stays intellectually cold with no lived texture |

### Premise stress-test rules

- **Situation is not yet a story.** "A lighthouse keeper discovers a locked room" is a setup; it becomes a novel premise when opening or hiding that room collides with who the keeper is, what they stand to lose, and someone else's competing claim.
- **Agency over passivity (even in tragedy or literary realism).** A protagonist does not need to be heroic, likable, or victorious, nor do they need an action plot — but their choices, refusals, blind spots, or compromises must actively shape the consequences.
- **Originality lives in specificity, not gimmick stacking.** When a premise feels familiar, resist piling on three extra sci-fi or twist gimmicks. Instead, sharpen the human contradiction, institutional texture, moral cost, or point of entry that makes a known arena feel lived-in and surprising.
- **Separate load-bearing conventions from dead clichés.** Some familiar elements are genre furniture the reader wants; others are default LLM reflexes (amnesiac assassin, brooding chosen one, secret council pulling every string). Flag which is which explicitly.
- **Story promises are binding contracts.** A premise that opens with grim procedural realism promises grounded consequence; a premise promising sly domestic satire promises voice and social irony. Name 3–5 concrete promises early so later drafting never betrays the book's own opening contract.

## Gotchas

- **Mistaking a logline pitch for a developed premise** -> polishing snappy marketing copy while leaving the central conflict hollow -> verify what actually happens in the middle third of the book once the initial hook fires.
- **Interrogating a user who only brought one sentence** -> treating missing details as errors instead of creative space -> synthesize 2–3 concrete directions or provisional `[ASSUMPTION]` choices immediately so the user can react to living material.
- **Overwriting the user's weirdest, best instinct with a "safer" generic arc** -> defaulting to conventional sympathetic-hero-learns-a-lesson templates -> preserve offbeat tone, unlikable leads, ambiguous goals, or anti-plot ambition explicitly in `CREATIVE-BRIEF.md` constraints.
- **Building a short-story twist and calling it a novel** -> single-reveal premises collapse once the gimmick is explained -> test whether the premise generates at least two cascading layers of consequence, character friction, or shifting power.
- **Treating brainstormed concept variants as canon** -> writing speculative options directly into `CANON.md` -> keep unapproved premise options `proposed` or `[ASSUMPTION]` until the user confirms them.

## Verification

- **Automated (when a project directory and Python are available):** Run `python3 scripts/validate-project.py <project-dir>` to verify `CREATIVE-BRIEF.md`, `PROJECT.md`, and `CANON.md` stay structurally valid.
- **Manual fallback checklist:**
  1. The user's original spark and explicit constraints remain intact and undiluted in `CREATIVE-BRIEF.md`.
  2. The premise names an active dramatic engine, human stakes, and why the concept can sustain novel-length depth (not just an opening scene).
  3. Originality notes identify concrete points of freshness without gimmick bloat.
  4. Story promises and explicit non-negotiable constraints are recorded cleanly.
  5. Every agent-inferred detail is tagged `[ASSUMPTION]`, and no rigid three-act or hero's-journey template was forced onto the concept.

## Related skills

- `$creative-brief-intake`: parses large or messy briefs, existing notes, and establishes combinable creative authority modes.
- `$genre-identity-blending`: defines primary/secondary genre contracts, target audience, and deliberate subversions.
- `$theme-and-meaning`: builds thematic questions and competing moral arguments beneath the premise.
- `$novel-roadmap-scope`: sizes target length and chooses architect, pantser, or headlamp planning workflows.
- `$workflow-start-novel`: orchestrates full project initialization from initial spark to Chapter 1.
