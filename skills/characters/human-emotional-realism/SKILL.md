---
name: human-emotional-realism
description: >
  Grounds characters in authentic messy human psychology: grief, shame, guilt,
  jealousy, envy, anger, fear, desire, addiction, obsession, denial, self-deception,
  loneliness, and moral ambiguity — rendering emotion through behaviour, thought-shape,
  and contradiction rather than labels, and allowing characters to misjudge, forget,
  act against their values, and surprise themselves while staying plausible within
  established characterization. Use when emotion reads generic or convenient, when
  characters behave like plot vehicles, or when a user asks for emotional truth.
  Not for emotion-ledger continuity tracking (use continuity-auditing), death-specific
  grief craft (use character-death-legacy), or dialogue mechanics (use
  natural-dialogue-craft).
---

# Human Emotional Realism

Owns the difference between characters who feel and characters who are *told* to feel. Real inner life is contradictory, self-deceiving, poorly timed, and embodied: people laugh at funerals, pick fights when they mean to apologize, grieve on a delay, and discover what they want only after losing it. This skill replaces the generic emotional vocabulary of generated prose — the pounding hearts and swallowed breaths — with psychologically true rendering that stays consistent with who each character is.

## When to use

- When drafting or revising any emotionally load-bearing scene: grief, confrontation, desire, shame, reconciliation (`execution`, `modification`).
- When characters read as plot vehicles — behaving exactly as the plot requires, no more no less (`analysis` → approved `modification`).
- When a user asks for emotional authenticity, messy humanity, morally ambiguous behaviour, or characters who make believable mistakes (`development`, `execution`).

**When not to use:** Hand off emotion-state *tracking across chapters* to `$continuity-auditing` (this skill renders; continuity verifies), death-and-grief scene architecture to `$character-death-legacy`, and the speech behaviour of emotion to `$natural-dialogue-craft`.

## Inputs and project memory

- **Read first (when a project exists):** the character's record — psychology, wounds, values, defence mechanisms (`characters/active/char-*.md`), emotional baseline from recent chapters (continuity), `indexes/relationships.json` (who they're feeling *about*), and the scene's plot function (what the emotion must *do*).
- **Write / update:** the emotional-state delta in the character record (qualitative, evidence-cited — never numeric meters); prose under approved `execution`/`modification`.
- **Never:** impose an emotional reaction the established characterization cannot produce without flagging the mismatch — plausibility within the established person is the law; change the person through earned development, not convenience.

## Workflow

1. **Interrogate the feeling before rendering it.** For the emotion the scene requires, establish: what *this* character's version of it looks like (grief for a stoic farmer vs a sentimenal teenager), what it mixes with (grief + irritation; desire + resentment; love + shame), what it displaces onto (the wrong target — anger at the messenger, cruelty at the loved one), and what the character *does with their body* per their history (the ex-boxer's stillness, the nurse's competence-under-crisis).
2. **Render through the three channels — behaviour, thought-shape, and body — in that order.** Behaviour: what they do instead of what they feel (cleaning, cancelling plans, driving past the house). Thought-shape: how the mind avoids, loops, bargains, and lies (`$interiority-free-indirect` owns the syntax). Body: one precise physical detail grounded in this person's body and history — never the generic catalogue (heart pounding, breath catching, blood running cold) unless the scene earns it and the character would register it that way.
3. **Allow the contradiction.** Real people feel opposites at once and act against their stated values: the devoted parent who resents the child, the honest man who lies to protect his dignity, the griever who feels relief and hates themselves for it. Design one contradiction per major emotional beat — held without narration resolving it.
4. **Stage the misfires.** People fail to feel what they "should": the apology that comes out as accusation, the grief that arrives as irritability three weeks late, the desire that shows up as teasing. Timing errors are the strongest realism signal — the emotion that arrives late, at the wrong target, or in the wrong size.
5. **Keep the psychology of denial and self-deception honest.** Characters lie to themselves with *reasons*: rationalisation that is coherent from inside, minimisation, reframing their own cruelty as necessity. Render the lie in its own logic (the reader sees through it because the text stays inside it — `$interiority-free-indirect`'s discipline).
6. **Respect continuity of emotional state.** A devastating scene changes the character's baseline for chapters — attention, appetite, patience, sleep. Carry the state forward qualitatively (never numeric meters): the next scenes' behaviour, perception, and dialogue reflect it, decaying plausibly over story-time or resurging at triggers.
7. **Vary across the cast.** Emotions must not be rendered in one house style: differentiate per character's defence mechanisms (one intellectualises, one jokes, one goes silent, one rages at the dishwasher). Cross-check that no two characters process the same event identically unless the resemblance is designed.
8. **Verify plausibility, not convenience.** Before finalising: does this reaction follow from who this person is (their record), what just happened to them, and what they know — or from what the plot needs? Where plot need has overridden psychology, flag it to the user: fix the characterization (build the capacity), fix the plot (remove the demand), or let the user consciously choose convenience.

## Craft principles and decision rules

- **Emotion is what the character does with it.** The rendering hierarchy: behaviour > thought-shape > body > label. Labels ("she was devastated") are the last resort, deployed only when a plain declarative is the right register — and almost never at peaks.
- **Contradiction is the signature of life.** A character who feels exactly one thing is a schematic. Hold the mix (love + resentment; loyalty + contempt) without resolving it in narration; the reader's recognition of the mix is the realism.
- **Defence mechanisms are character.** Each person has a stable way of not-feeling: intellectualisation, humour, control, silence, busyness, caretaking, rage. Apply consistently under pressure — the mechanism *failing* at a peak is one of the strongest beats available.
- **The body is specific or silent.** Generic physical reactions are placeholders; the alternative is one detail from this body's history — the arthritic hand, the appetite that vanishes, the old stutter returning. If no specific detail is available, render nothing and let behaviour carry it.
- **Timing is truth.** Emotion that arrives on cue is plot; emotion that arrives late, displaced, or mis-sized is human. When the scene demands the feeling *now*, either the character is the kind who performs on cue (characterize that), or the scene's design is fighting psychology (flag it).
- **Moral ambiguity is rendered, not adjudicated.** Characters do wrong things for right reasons and right things for wrong ones; the text presents the action and its interior logic without a verdict. The narrator's judgment (except where the narrator *is* judging as characterization) is the ambiguity's death.
- **Recovery is not a switch.** People do not process grief, betrayal, or shame in a scene; they metabolise over story-time with resurgences at triggers (anniversaries, songs, places). Track the metabolism qualitatively; the resurging trigger is a plot device worth planting.

## Gotchas

- **The generic body** -> hearts pounding, breaths catching, blood running cold as default reactions -> rebuild from the character's body and history; one specific detail over three generic ones; when possible, route the emotion through behaviour instead.
- **On-cue emotion** -> characters feeling exactly what the scene requires, at the required volume, immediately -> introduce displacement, delay, or mis-sizing; if the scene needs the feeling now, characterize the performance (this person performs feelings).
- **The resolved contradiction** -> narration explaining the mixed feeling ("she loved him and hated him, but love won") -> hold the contradiction without a verdict; the resolution, if any, arrives through action later, not through summary.
- **Emotion meters** -> tracking feelings as numeric states ("trust: 3/10") -> continuity is qualitative and evidence-cited: what the character did, said, avoided — not a number; the schema's emotional fields hold descriptions.
- **Convenient psychology override** -> a cautious character suddenly reckless because the plot needs it -> flag the mismatch; build capacity through an earning scene, remove the plot demand, or get explicit user sign-off for the change.
- **Uniform house grief** -> every character processes loss with the same quiet-tears-plus-drink rendering -> differentiate defence mechanisms across the cast; the same event should produce recognizably different humans.
- **State amnesia** -> a character devastated in chapter 11 fully functional in chapter 12 without explanation -> carry the baseline forward qualitatively; check the continuity audit for emotional-state drops.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/prose-audit.py <target>
  ```
  No emotional-state discontinuities flagged; slop flags (generic emotion markers) reduced in target scenes.
- **Manual fallback checklist:**
  - Each major emotional beat rendered through behaviour/thought/body before any label.
  - One contradiction held per major beat, unresolved by narration.
  - Defence mechanism consistent per character; peak failures designed.
  - Timing honest: displacement, delay, or mis-sizing present where psychology wants it.
  - Emotional baselines carried forward with plausible decay/resurgence; no meters.
  - Reactions verified against character records (plausibility, not plot convenience); mismatches flagged.
  - Cast differentiation: no uniform house style for the same emotion.

## Resources

- Read [references/emotion-rendering-catalogue.md](references/emotion-rendering-catalogue.md) when rendering a specific emotion (grief, shame, jealousy, obsession, denial...), differentiating defence mechanisms across a cast, or repairing generic emotional beats.

## Related skills

- `$continuity-auditing`: Owns verifying emotional continuity across chapters.
- `$interiority-free-indirect`: Owns the thought-shape syntax emotion is rendered through.
- `$character-death-legacy`: Owns death-specific grief architecture.
- `$natural-dialogue-craft`: Owns how emotion behaves in speech.
- `$character-psychology`: Owns the wants, wounds, and defence mechanisms this skill renders.
- `$relationship-evolution`: Owns the relational records emotion scenes update.
