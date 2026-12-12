---
name: imagery-metaphor-symbolism
description: >
  Crafts fresh, perception-grounded imagery, metaphor, simile, motif systems, and
  organic symbolism that grow from character, place, and theme rather than being
  imposed on them. Use when a user asks for more figurative language, wants a motif
  threaded through the novel, or when images read as stock, decorative, or
  mismatched to the perceiver. Treats symbolism as something the story does, never
  a meaning the prose announces. Not for atmosphere and sensory scene-setting
  generally (use description-atmosphere-tone), structural framing devices (use
  narrative-framing-intertext), or slop-level stock-image cleanup (use
  anti-slop-craft).
---

# Imagery, Metaphor & Symbolism

Owns the figurative layer of the novel: images that are perceived rather than performed, metaphors that come from a specific mind in a specific place, motifs that accumulate meaning through repetition, and symbols that mean because the story made them mean. Its discipline is organic origin — figurative language is a fact about the perceiver before it is a decoration on the page.

## When to use

- When drafting or revising passages that need figurative language, or when existing imagery reads stock, generic, or unearned (`execution`, `modification`).
- When designing a motif system (an object, image, or action that recurs with evolving meaning) for a novel or thread (`creation`, `development`).
- When a user asks "can this scene carry more symbolic weight?" or worries the symbolism is heavy-handed (`analysis`, `audit`).

**When not to use:** Hand off general sensory description and scene atmosphere to `$description-atmosphere-tone`, frame/epistolary structural devices to `$narrative-framing-intertext`, and cleanup of stock images and generic metaphor to `$anti-slop-craft`.

## Inputs and project memory

- **Read first (when a project exists):** `STYLE-GUIDE.md` (register — figurative density must match), the viewpoint characters' records (their perception filters), `CANON.md` + `indexes/setups.json` (existing motif entries), and the surrounding manuscript for established images (never contradict an image's established meaning or state).
- **Write / update:** motif entries in `indexes/setups.json` (setup chapter, intended evolution, payoff status); motif notes in `outlines/` or `STORY-BIBLE.md`; the prose itself under approved `execution`/`modification`.
- **Never:** let a motif's meaning mutate silently — its evolution is a canon-level decision recorded in the ledger.

## Workflow

1. **Source the image from the perceiver.** Before writing any figurative line, establish whose mind is producing it: their profession, history, obsessions, and mood. A carpenter's grief and an accountant's grief generate different metaphors. The question is never "what is a beautiful image for rain?" but "what would *this person*, here, compare this rain to — or refuse to?"
2. **Audit existing images for ownership.** Scan the target passage: does each image belong to this place (its actual inventory) and this perceiver (their actual frame of reference)? Replace borrowed stock (moonlight on water, scars like maps, eyes like oceans) with what the scene's own material offers — usually stranger, smaller, truer.
3. **Ration the figurative load.** Metaphor is a perception event, not continuous weather. For commercial registers, a few images per scene; for lush literary registers, more — but each must be particular. When two images compete for the same beat, keep the one the viewpoint character would actually reach for.
4. **Design motifs as funded systems.** Choose the vehicle (object, gesture, weather, phrase); plan its appearances as a curve: introduction (concrete, unnoticed), development (context shifts its shading), complication (it means two things at once), payoff (its accumulated meaning lands). Log each planned appearance in `indexes/setups.json`; an unfunded motif is a repeat, not a motif.
5. **Keep symbol behind the story.** Symbols mean because events and repetitions charge them, never because narration announces them ("the willow, like her grief, would not stand straight" — the simile's explanation is the moment it dies). If a symbol needs a gloss, the story has not yet earned it; either build the earning scenes or drop the symbol.
6. **Vary the figurative grammar.** Across a chapter, vary construction: metaphor, simile, metonymy, plain perception doing figurative work, and negative image (what is absent). A chapter where every paragraph contains one simile is a new uniformity.
7. **Test the double duty.** The best images do narrative work while being beautiful: the metaphor characterises the perceiver, dates the era, foreshadows, or carries theme. An image that is only pretty is optional; an image that also *means* is structural.

## Craft principles and decision rules

- **Perception before poetry.** Every image answers first to the mind seeing it. Figurative language that ignores the perceiver is furniture from an unnamed catalogue — technically pretty, spiritually vacant.
- **The specific beats the elevated.** A wrong-sized detail (the wedding ring left on the sink, the dog's leash still on its hook) carries more meaning than any elegantly wrought abstraction. Reach downward into the particular, not upward into the grand.
- **Motifs earn through repetition with variation.** Meaning accretes when the recurring image returns changed — by context, by who observes it, by what happened since. Identical repetition is wallpaper; mutation is music.
- **One symbol can carry a novel; ten cannot.** Limit concurrent motifs (two or three major systems per novel); each additional symbol splits the reader's interpretive budget. Sub-plots may carry minor ones.
- **Symbols belong to the reader's discovery.** The story arranges evidence; the reader concludes. Any sentence that explains what the willow or the lock or the untouched dinner means has overdrawn — cut the gloss and trust the arrangement.
- **Cultural symbols carry outside freight.** Universally coded symbols (doves, roses, winter) arrive pre-loaded; use them knowingly — leaning on the code,ironising it, or earning a personal version — never as default poetic furniture.
- **Refusal is a figurative tool.** The strongest restraint move: where the reader expects an image, give plain fact; where they expect explanation, give silence. Figurative paucity at a charged moment is itself expressive.

## Gotchas

- **Mixed metaphor pileup** -> three figures in one paragraph pulling in different directions ("she navigated the minefield of his smile") -> one image per beat; when revising, keep the image with the strongest ownership and cut the rest.
- **The announced symbol** -> narration explaining the symbol's meaning or a character helpfully decoding it -> delete the gloss; if the story hasn't charged the symbol, add an earning scene rather than a caption.
- **Motif amnesia** -> an object introduced with weight in chapter 3 never returns, or returns meaning-free -> check `indexes/setups.json` before drafting; motifs are tracked setups with planned payoffs, not decorative first appearances.
- **Perceiver mismatch** -> the warehouse foreman narrating in wine-catalogue figurative language -> re-source the image from the established mind or change the frame (free indirect into a more figurative mind needs a reason — a book, a mood, a memory).
- **Symbol inflation under pressure** -> loading every significant scene with the motif until it reads as a drumbeat -> ration appearances; absence at a key moment is often the stronger beat (the motif failing to appear *is* the meaning).
- **Stock escalation** -> trying to fix stock images by intensifying them ("eyes like wounded oceans") -> intensity cannot redeem borrowed imagery; replace from the scene's own material instead.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/prose-audit.py <target>
  python3 scripts/reference-check.py <project-dir>
  ```
  Metaphor-density flags reviewed; motif ledger entries present and linked for every recurring image.
- **Manual fallback checklist:**
  - Every image traceable to a perceiver (profession, history, mood) and to this place's inventory.
  - Figurative density matches the STYLE-GUIDE register; constructions varied across the chapter.
  - Motif systems logged with planned appearance curves and payoff status.
  - No symbol glosses or announced meanings anywhere in the passage.
  - Concurrent major motifs limited; each occurrence varies the motif's context.
  - No stock images survive without deliberate (documented) purpose.

## Resources

- Read [references/figurative-craft-patterns.md](references/figurative-craft-patterns.md) when building a motif system from scratch, repairing heavy-handed symbolism, or choosing among figurative constructions for a specific perceptual register.

## Related skills

- `$description-atmosphere-tone`: Owns literal sensory description and scene mood that imagery extends.
- `$anti-slop-craft`: Owns stock-image detection and generic-metaphor cleanup feeding this skill's replacements.
- `$foreshadowing-payoff-ledger`: Owns the setup/payoff ledger that motif appearances are tracked in.
- `$narrative-framing-intertext`: Owns structural devices (frames, documents) this skill decorates.
- `$character-psychology`: Owns the perceiver psychology every image must source from.
- `$narrative-voice-style`: Owns the register contract that sets figurative density.
