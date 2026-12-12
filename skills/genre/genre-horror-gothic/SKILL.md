---
name: genre-horror-gothic
description: >
  Directs horror and gothic fiction: dread engineering, the uncanny, supernatural
  and cosmic and body and psychological horror, haunted structures, folk horror, and
  the gothic inheritance — decayed houses, family curses, secrets in the walls. Use
  when plotting or drafting stories built on fear, escalating wrongness, and the
  violation of natural or moral order. Not for thriller suspense about human
  malice alone (use genre-psychological-thriller), paranormal romance (use
  genre-romance), or designing magic/monster rule systems themselves (use
  fictional-systems-rules).
---

# Horror & Gothic

Owns fear as an architecture. Horror is not the monster but the schedule of dread — normality cracked, wrongness escalated, explanation withheld or devastating — and the gothic is its inheritance structure: the past pressing on the present through houses, blood, and secrets. Craft duties: calibrate dread's pacing (withheld, revealed, denied), make the wrongness specific, and decide what the horror *means* — because the scariest stories are about something.

## When to use

- Designing horror across registers: supernatural, cosmic, body horror, psychological, folk, quiet horror; gothic family-and-house narratives (`creation`, `development`).
- Engineering dread pacing: escalation ladders, the uncanny detail, the withheld reveal, the false reassurance (`development`, `execution`).
- Auditing drafts where the monster is vague, the dread generic, or the rules convenience-based (`analysis`, `audit`).

**When not to use:** Hand off rule-system design for supernatural entities to `$fictional-systems-rules`, human-manipulation suspense to `$genre-psychological-thriller`, and worldbuilding institutions (cults, orders) to `$world-society-culture`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `world/rules/` (what the horror can and cannot do — its rules are canon), `indexes/setups.json` (planted wrongness), `indexes/characters.json` (who dies/is taken — the dread ledger), `world/geography/` (the house, the town, the land), `CANON.md`.
- **Write / update:** rules entries for the horror's mechanics (invitations, thresholds, costs); setups for every planted anomaly; character status changes (taken/dead); prose under approved execution.

## Workflow

1. **Define the horror's rules before its scenes.** What it wants, how it spreads, what invites it, what repels it, what it costs. Horror with rules can escalate (limits create desperation); ruleless horror can only repeat. Log the rules in `world/rules/` and never violate them for a scare.
2. **Choose the register and its source of fear.** Supernatural (violation of natural law), cosmic (scale indifference), body (violation of the flesh), psychological (unreliable mind), folk (community complicity), quiet (dread without event). Each source has its own pacing — folk horror escalates socially, body horror viscerally, cosmic horror conceptually.
3. **Build the escalation ladder.** Dread is scheduled: normality → hairline cracks → pattern recognition → denial breaking → open violation → aftermath. Each rung must be *specific* (the photograph with one extra figure; the smell of wet wool in a dry house). Vague wrongness reads as authorial fog.
4. **Make normality worth breaking.** Horror earns its fear by the value of what it threatens: build the family, the marriage, the small town's warmth before cracking it. The gothic house was loved once; the cult's commune had real tenderness.
5. **Deploy the uncanny at the threshold of recognition.** The scariest details are nearly normal: the smile held a beat too long, the familiar voice saying unfamiliar words. Calibrate 90% normal / 10% wrong; full grotesque is a spice, not a sauce.
6. **Decide the knowledge economy.** Who learns the rules, when, at what cost (usually a death)? Withhold mechanics to sustain dread, but reward attention: readers need enough pattern to fear *meaningfully* rather than generically. Log reveals in the knowledge ledger.
7. **Choose the ending's philosophy.** Horror endings: escape-with-scars, victory-at-cost, doom, or cyclical recurrence. The gothic ending tends to inheritance (the horror passes on). Decide what the horror meant — sin unpunished, grief unprocessed, history repeating — and let the ending state it through event, not sermon.

## Craft principles and decision rules

- **Dread outranks shock.** The anticipation scene (the door, the wait, the sound upstairs) outperforms the jump; spend most of the budget on approach, not arrival.
- **Specificity is fear.** "Something wrong with the doll" is nothing; "the doll's head turned toward the window it had faced away from all week" is horror. Name the wrongness in concrete particulars.
- **Rules create desperation.** Established limits (it cannot enter uninvited; it needs the name spoken) convert safety into suspense — the reader knows how thin the shield is.
- **The horror is about something.** Grief, complicity, inheritance, the body's betrayal, the town's sin: the theme must be load-bearing in the plot, not painted on. If you cannot say what the horror means, it is an effect, not a story.
- **Characters obey psychology under terror.** Denial, disbelieving witnesses, and slow institutional response are *real* — but they need grounding (self-interest, shame, good past reasons) or they read as plot conveniences.
- **Gothic is structure as much as décor.** The past's crimes pressing on the present: the house as family biography, the curse as history. Build the backstory's pressure; the wallpaper is the least of it.

## Gotchas

- **Rule-of-the-week horror** -> the entity's powers changing per scene -> write the rules first; audit every scene against `world/rules/`; log contradictions as flags.
- **Vague menace** -> "a wrongness", "a presence" doing nothing specific -> inventory the concrete anomalies per rung of the ladder; delete atmospheric fog that isn't evidence.
- **Shock inflation** -> escalation by gore/intensity alone -> escalate by meaning and intimacy (closer to the protagonist, more personal violation), not volume.
- **Cardboard victims** -> deaths without built attachment -> invest before violating; check the attachment ledger before any kill.
- **Explained-away dread** -> a rational explanation killing the fear mid-book -> decide the ontology (real vs psychological) privately and manage evidence accordingly; never accidentally half-explain.
- **Gothic wallpaper** -> candles and portraits without inherited sin -> build the historical crime and its mechanism; route history to `$world-history-lore`.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Horror rules consistent; setups ledger current; character status changes synced.
- **Manual:** rules written and unviolated; escalation ladder specific at each rung; normality built before violation; uncanny calibrated; knowledge economy logged; the horror's meaning load-bearing; ending philosophy chosen and earned.

## Related skills

- `$fictional-systems-rules`: Owns the horror entity's rule design and costs.
- `$genre-psychological-thriller`: Owns the human-malice-only register.
- `$world-history-lore`: Owns the gothic inheritance (past crimes, curses).
- `$character-death-legacy`: Owns the dread ledger of deaths and takings.
- `$human-emotional-realism`: Owns terror's psychology and denial's realism.
- `$reader-experience-diagnostics`: Owns verifying dread actually lands.
