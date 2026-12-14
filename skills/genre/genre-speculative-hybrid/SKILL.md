---
name: genre-speculative-hybrid
description: >
  Directs slipstream, weird fiction, New Weird, science-fantasy, and alternative-history
  hybrids: deliberate boundary-crossing between SF, fantasy, horror, and literary
  realism, tonal coherence across blended engines, rigorous divergence-point logic for
  alt-history, and productive strangeness that never collapses into randomness. Use when
  a novel intentionally fuses speculative genres or inhabits weird/slipstream territory.
  Not for single-contract hard SF (use genre-science-fiction), conventional epic fantasy
  (use genre-fantasy), or pure formalist anti-plot experiments (use genre-experimental).
---

# Genre — Speculative Hybrids, Weird Fiction & Alt-History

Guides boundary-crossing speculative fiction — slipstream, New Weird, science-fantasy, and alternative history — so blended engines feel organically unified rather than stitched together.

## When to use

- When writing New Weird, slipstream, science-fantasy, or divergence-driven alternative history.
- When combining two or more speculative/literary genres and needing one unified tonal and causal contract.

**When not to use:** Use `$genre-identity-blending` for initial high-level market positioning, `$genre-science-fiction` for pure SF, `$genre-fantasy` for pure fantasy, and `$genre-experimental` for formalist constraint experiments.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `CREATIVE-BRIEF.md`, `STYLE-GUIDE.md`, and `indexes/world-rules.json`.
- **Write / update:** Document the unified divergence point or hybrid rule contract in `STORY-BIBLE.md` and `indexes/world-rules.json`.

## Workflow

1. **Establish the unifying gravity.** Pick one dominant emotional/structural spine (e.g., investigative mystery, character tragedy, or frontier survival) so disparate speculative elements serve one coherent story.
2. **Calibrate explanation discipline.**
   - *Alt-history:* Lock the exact Point of Divergence (PoD) and trace cascading political, technological, and cultural ripples honestly.
   - *Weird / Slipstream:* Treat strangeness with crisp, matter-of-fact perceptual precision; resist over-explaining the uncanny into a mundane tech manual.
   - *Science-fantasy:* Give mythic and technological layers a shared ecological or historical root so they don't feel like two separate settings.
3. **Audit tonal seams.** Check chapter transitions to ensure humor, dread, wonder, and realism belong to the same narrator's consciousness.

## Craft principles and decision rules

- **Internal logic over conventional labels:** Readers accept radical hybrid premises when the story obeys its own emotional and causal rules rigorously.
- **Concrete sensory anchoring:** The stranger the world, the more grounded and ordinary the sensory details must be.
- **No genre-whiplash excuses:** "It's weird fiction" never excuses unearned character motivation or broken continuity.

## Gotchas

- **Stitched-together genre tonal whiplash** -> Chapter 1 reads like hard SF and Chapter 4 like slapstick fantasy -> lock a unified Style DNA (`$literary-style-dna`) and dominant spine early.
- **Alt-history butterfly-effect amnesia** -> changing a 1920s event while leaving 1990s pop culture identical -> audit downstream ripples against `world/history/`.
- **Over-explaining the weird** -> explaining away a New Weird anomaly kills its uncanny charge -> preserve deliberate mystery where the premise demands it.

## Verification

- Automated: `python3 scripts/continuity-audit.py <project-dir>` and `python3 scripts/prose-baseline.py <project-dir> check`.
- Manual: Verify that the hybrid's dominant emotional spine and explanation rules hold consistently from opening to ending.

## Related skills

- `$genre-identity-blending`: Positioning and calibrating cross-genre reader contracts.
- `$literary-style-dna`: Maintaining a unified voice across hybrid elements.
- `$world-history-lore`: Tracing alt-history divergence cascades.
