---
name: genre-cozy-slice-of-life
description: >
  Directs cozy fiction, cozy fantasy, and slice-of-life storytelling: low-stakes
  restorative arcs, craft and domestic competence, found community, seasonal rhythm,
  gentle micro-tension, and emotional warmth without saccharine flatness or unearned
  melodrama. Use when writing cozy fantasy, bookshop/bakery/tavern fiction, or
  character-centered slice-of-life novels where everyday care and belonging are the
  engine. Not for high-stakes family trauma or sharp domestic conflict (use
  genre-contemporary-domestic), whodunit murder puzzles (use genre-mystery-detective), or
  HEA romance-as-spine (use genre-romance).
---

# Genre — Cozy & Slice-of-Life Fiction

Crafts restorative, character-rich low-stakes fiction where belonging, craft, hospitality, and small personal turning points carry genuine narrative momentum without requiring life-or-death crises.

## When to use

- When writing cozy fantasy, slice-of-life, pastoral, or small-community restorative novels.
- When a draft feels either too flat (zero tension) or accidentally escalates into melodrama that breaks the cozy contract.

**When not to use:** Use `$genre-contemporary-domestic` for sharp family/class realist drama, `$genre-mystery-detective` for cozy murder mysteries, and `$genre-romance` when a love story is the primary spine.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `CREATIVE-BRIEF.md`, `STYLE-GUIDE.md`, and `world/geography/` (community spaces).
- **Write / update:** Track recurring community spaces in `indexes/locations.json` and evolving neighborhood bonds in `indexes/relationships.json`.

## Workflow

1. **Define the sanctuary & craft anchor.** Give the protagonist a concrete daily practice (baking, bookbinding, herbalism, innkeeping, restoration) with tactile process details.
2. **Build micro-stakes that matter emotionally.** Replace world-ending threats with meaningful human stakes: earning a guarded neighbor's trust, surviving a tough season, repairing a fractured friendship, keeping a beloved shop open.
3. **Calibrate seasonal & community rhythm.** Let recurring regulars, local traditions, and weather/seasonal turns provide forward movement and quiet callbacks.
4. **Guard emotional honesty.** Warmth lands because characters carry real past fatigue, grief, or self-doubt — not because conflict is banned.

## Craft principles and decision rules

- **Low stakes != zero stakes:** Every scene still needs a desire, a small obstacle, or an emotional shift (`$scene-intelligence`).
- **Specificity defeats sentimentality:** Ground comfort in exact sensory texture (the weight of a cast-iron pan, rain on slate, an earned silence) rather than telling the reader everyone feels "cozy and warm."
- **Protect the tonal contract:** Never ambush a cozy reader with gratuitous cruelty, grimdark gore, or cynical betrayal.

## Gotchas

- **Saccharine flatness** -> every character agrees and nothing resists -> introduce gentle friction (stubborn pride, misread kindness, practical craft failures).
- **Accidental genre whiplash** -> injecting a sudden lethal villain in Act 3 to "add stakes" -> resolve the novel through the community and personal stakes established in Act 1.
- **Cataloguing food/decor without scene purpose** -> sensory lists stall pacing -> tie every tactile detail to a character's care or mood.

## Verification

- Automated: `python3 scripts/prose-audit.py <project-dir>/manuscript/chapters` (catches repetitive comfort clichés).
- Manual: Check that every chapter has a concrete micro-turn and preserves the restorative tonal promise.

## Related skills

- `$description-atmosphere-tone`: Grounded sensory atmosphere without bloat.
- `$scene-intelligence`: Purposeful quiet and transitional scene design.
- `$relationship-evolution`: Gradual, earned community and found-family bonds.
