---
name: genre-magical-realism
description: >
  Directs magical realism: matter-of-fact marvels woven into mundane reality, where
  the impossible is treated with domestic calm and the extraordinary reveals human
  and political truth. Use when wonders arrive without explanation, when a family or
  town carries an impossible inheritance, or when auditing that the marvels never
  become explained-away fantasy mechanics. Not for rule-based fantasy worlds (use
  genre-fantasy), horror-driven uncanny (use genre-horror-gothic), or speculative
  tech (use genre-science-fiction).
---

# Magical Realism

Owns the mode where the marvellous is ordinary. A woman ascends to heaven while folding sheets; a town forgets its dead; rain lasts four years. Nobody calls a press conference. The genre's contract is tonal: marvels arrive without astonishment, without system, without explanation — and their meaning is human and political, not mechanical. Craft duties are tonal discipline (never explain, never gawk), consequence realism (marvels change lives the way weather does), and the insistence that the magic means something about the real world it interrupts.

## When to use

- Designing magical-realist novels: family sagas with impossible inheritances, towns under quiet marvels, historical political realities rendered through the impossible (`creation`, `development`).
- Auditing drafts where marvels drift toward rule-mechanics or get explained, or where the realism has gone numb (`analysis`, `audit`).
- Calibrating the matter-of-fact register across narration and dialogue (`execution`).

**When not to use:** Hand off rule-based secondary worlds to `$genre-fantasy`, dread-and-terror registers to `$genre-horror-gothic`, and system design to `$fictional-systems-rules`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `world/rules/` (if any marvel constraints are recorded — sparse by design), `world/history/` + `world/society/` (the real ground the marvels interrupt: politics, histories, classes), family/character records (the inheritance's line), `CANON.md`.
- **Write / update:** marvel occurrences as events (dated, witnessed, unexplained); inheritance lines in character records; prose under approved execution.

## Workflow

1. **Establish the marvel's matter-of-factness.** The marvel enters through narration's calm: reported as event, not spectacle. No system, no rules discussion, no astonishment tax. Test every marvel scene: does anyone gawk? Do pages explain? If so, the register has broken.
2. **Root marvels in the real.** Each impossible element should grow from a human truth the story is carrying: a grief so large it changes weather, a political violence so complete the dead vote. The marvel literalises the real; name (privately) what each marvel is about.
3. **Let marvels carry consequence.** The ascended woman is missed at dinner; the forgotten dead are still owed labour. Marvels have practical, social, and emotional costs rendered as ordinary bookkeeping — that's the mode's signature irony.
4. **Keep the ground historically and socially specific.** Magical realism's power comes from its real ground: a named place, a real political texture, a family with class and history. Vague exoticism is a betrayal of the mode; build the real world with full rigour (`$world-society-culture`, `$world-history-lore`).
5. **Manage the epistemic frame.** Characters may doubt, fail to notice, or habituate; the narration may hint at unreliable perception — but the mode's centre resists final explanation. If the project chooses ambiguity (marvel vs madness), fund both readings (`$irony-ambiguity-restraint`) and record `deliberately_ambiguous`.
6. **Escalate by intimacy, not by system.** Marvels accrete: each new impossibility should feel inevitable in the world's own terms and closer to the protagonist's life. Avoid escalating toward "rules revealed" — that is the register's death.
7. **Land the meaning, not the mechanism.** Endings resolve human and political debts (the reconciliation, the reckoning, the memory recovered), leaving the marvels unexplained. The final note is the real world changed.

## Craft principles and decision rules

- **Never explain; never gawk.** The two register laws. Explanation converts the mode to fantasy; astonishment converts it to spectacle. Both are register breaks.
- **The marvel is a lens on the real.** Each impossible element carries political, historical, or emotional meaning; if a marvel is only pretty, it is a tourist.
- **Consequence is domestic.** Marvels bill in ordinary currency: chores, griefs, inheritances, shortages. The bookkeeping is where the mode's irony lives.
- **Specific ground beats exotic fog.** Name the town, the year, the politics; magical realism without a real world is wallpaper.
- **Habituation is texture.** Communities adapt to marvels the way they adapt to floods — practical adjustments, jokes, small economies. Render the adaptation; it is the mode's deepest realism.
- **Ambiguity is optional but funded.** Whether marvels are "real" may stay open, but only with evidence for both readings; unfunded ambiguity is register confusion, not mystery.

## Gotchas

- **System creep** -> marvels acquiring rules, costs, explanations -> audit any scene that discusses how the marvel works; strike system talk; keep occurrence and consequence only.
- **The gawking insert** -> a newcomer character existing to be astonished -> re-register their astonishment into practical adjustment or quiet unease.
- **Decorative marvel** -> impossibilities with no human meaning -> name what each marvel literalises; cut marvels that carry nothing.
- **Numb realism** -> marvels present but unfelt -> restore consequence bookkeeping: who is owed, missed, burdened.
- **Exotic fog** -> unnamed town, unspecified politics, "a Latin American village" -> ground the real world specifically; the mode depends on it.
- **Genre bleed** -> dread escalation (horror) or rule reveal (fantasy) creeping in -> re-check register at act boundaries; route horror intent to `$genre-horror-gothic` explicitly if wanted.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Marvel events recorded; inheritance lines synced; no rule-canon drift.
- **Manual:** no marvel explained or gawked at; each marvel carries named human/political meaning; consequence bookkeeping present; real ground specific; ambiguity (if any) funded both ways; register held at act boundaries.

## Related skills

- `$genre-fantasy`: Owns rule-based impossible worlds.
- `$irony-ambiguity-restraint`: Owns funded ambiguity between marvel and madness.
- `$world-society-culture` / `$world-history-lore`: Own the specific real ground.
- `$human-emotional-realism`: Owns habituation and grief under marvels.
- `$narrative-framing-intertext`: Owns family-chronicle structures common in the mode.
- `$reader-experience-diagnostics`: Owns verifying the tonal contract lands.
