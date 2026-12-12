---
name: genre-romance
description: >
  Directs romance and romantic suspense: the central love story with its dual
  character arcs, intimacy escalations and setbacks, trope deployment and subversion,
  the black moment, and the genre's ending contracts (HEA/HFN). Use when a love
  story is the novel's spine — contemporary, historical, romantic suspense, slow
  burn — or when auditing intimacy pacing, chemistry, and promise-keeping. Not for
  love subplots inside other genres' spines (route to relationship skills), or
  explicit-content decisions (user authority, flag before drafting).
---

# Romance

Owns the love story as architecture. Romance is the only genre whose ending is a promise in readers' hands — the HEA (happily ever after) or HFN (happy for now) — and its craft is earned emotion on a known road: two people the reader wants together, kept believably apart, grown enough to earn the union. Craft duties: dual arcs (each character's internal obstacle must be the true barrier), chemistry built in beats, intimacy paced through escalation and retreat, and the black moment engineered from the lovers' own flaws rather than a curable misunderstanding.

## When to use

- Designing romance or romantic suspense: meet-cutes, slow burns, enemies-to-lovers, second chances, forced proximity, marriage plots (`creation`, `development`).
- Auditing intimacy pacing, trope execution, chemistry on the page, and ending-contract fidelity (`analysis`, `audit`).
- Calibrating heat level and explicitness with the user before drafting (`development` — consent is a content decision).

**When not to use:** Hand off relationship-record mechanics to `$relationship-architecture`/`$relationship-evolution`, subtext conversation craft to `$dialogue-subtext-conflict`, and subordinated love stories inside non-romance spines to the host genre + relationship skills.

## Inputs and project memory

- **Read first:** `PROJECT.md`/`CREATIVE-BRIEF.md` (declared heat level, tropes, ending contract), `indexes/relationships.json` + the central `rel-*.md` (the arc's state), both leads' records (internal obstacles — the arcs' engines), `indexes/setups.json` (planted intimacy beats), `STYLE-GUIDE.md` (intimacy register).
- **Write / update:** relationship record at every beat (trust/affection/vulnerability deltas); both characters' arcs (the internal obstacle's erosion); setups for planted beats; prose under approved execution.

## Workflow

1. **Define the dual arc and the true obstacle.** Each lead carries an internal obstacle (wound, fear, belief about love) that — not circumstance — is the real barrier. The plot's externals (jobs, families, distance) express and stress it. The arc completes when each chooses against their obstacle at cost.
2. **Choose and honour the trope architecture.** Name the tropes (enemies-to-lovers, forced proximity, second chance) as promises with known beats; honour them or subvert them knowingly. Tropes are contracts with readers; unacknowledged sloppiness reads as betrayal, deliberate inversion reads as art.
3. **Engineer the escalation ladder.** Intimacy advances in beats — proximity, touch, disclosure, vulnerability, union — each with a retreat or price that keeps wanting alive. Chart the ladder across the acts; stagnant intimacy and convenience-union are the genre's pacing failures.
4. **Build chemistry in the ordinary.** Love lives in specifics: the in-joke forming, the coffee order remembered, the argument that ends in laughter. Chemistry is behaviour under ordinary conditions, not narrated attraction ("her heart raced" is a label; the remembered coffee order is chemistry).
5. **Earn the black moment from character.** The all-is-lost beat must arise from the leads' own obstacles (the wound speaking, the belief self-fulfilling), not from a curable misunderstanding or villain injection. A black moment the reader could fix with one honest sentence is a broken one.
6. **Make the grand gesture in character.** The climax beat (the return, the public declaration, the quiet staying) must be the arc's logic completed — each lead's obstacle consciously chosen against. Scale the gesture to the person: for one lead it's a plane; for another it's a sentence.
7. **Land the ending contract.** HEA/HFN delivered at the promised heat and tone; epilogues honour the promise (or are cut). The ending is the genre's non-negotiable unless the user explicitly subverts it — and subversion must be flagged in the brief so the reader contract is conscious.
8. **Calibrate heat explicitly.** Before drafting intimate content, confirm the declared heat level (sweet → explicit) with the user if unset; maintain the chosen level's register consistently; consent within the fiction is always rendered as real, uncoerced, and ongoing.

## Craft principles and decision rules

- **The obstacle is internal; the plot is its weather.** External barriers delay; only the internal obstacle can truly separate. If a talk would fix it, the obstacle is fake — deepen it.
- **Wanting is the product.** The reader must want the union more than the characters dare; sustain wanting through retreat, cost, and specificity. Consummation of convenience kills the chemistry's economy.
- **Tropes are promises.** Name them, beat them correctly, or invert them knowingly; audits check trope fidelity against the brief.
- **The black moment belongs to them.** Their flaws break it; their growth mends it. External fixes (villain confession, coincidence) steal the arc.
- **Intimacy is rendered specific.** Bodies and moments are particular (who initiates, what they hesitate at, what they ask for); generic heat is the genre's slop. Route explicitness decisions through the user's declared heat level.
- **Both leads grow or the union is unequal.** A romance where only one arc completes reads as rescue, not partnership; verify both arcs' completions before the ending.

## Gotchas

- **The fake obstacle** -> a phone call would resolve it -> deepen the internal obstacle; external barriers may delay, never define.
- **Convenience union** -> intimacy advancing by plot schedule without beats -> restore the escalation ladder; each advance earns through a beat and pays with a retreat or price.
- **Curable misunderstanding** -> the black moment is a misheard sentence -> rebuild from the wound; the break must come from who they are.
- **Unequal arcs** -> one lead changes, one is rewarded -> verify both internal obstacles erode through scenes; no rescue-unions.
- **Chemistry narration** -> attraction asserted (racing hearts) not demonstrated -> rebuild in specific behaviour and perception; route rendering to `$human-emotional-realism`.
- **Heat-level drift** -> explicitness wandering from the declared level -> confirm level; keep register consistent; flag any user-requested changes.
- **Consent fog** -> pressure, jealousy, or persistence framed as romance -> render consent real and ongoing; coercion belongs to `$power-imbalance-toxic-dynamics`, flagged as such, never as love.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Relationship record synced at every beat; both arcs tracked; heat level consistent with brief.
- **Manual:** dual arcs complete through internal obstacles; trope beats honoured or knowingly inverted; escalation ladder intact with retreats; chemistry in specifics; black moment character-made; gesture in character; ending contract (HEA/HFN/flagged subversion) delivered.

## Related skills

- `$relationship-architecture` / `$relationship-evolution`: Own the relationship record the beats update.
- `$human-emotional-realism`: Owns vulnerability, want, and fear rendering.
- `$dialogue-subtext-conflict`: Owns flirting and the loaded exchange.
- `$power-imbalance-toxic-dynamics`: Owns coercive dynamics (flagged as such, never romanticised).
- `$reader-experience-diagnostics`: Owns verifying the promise contract lands.
- `$genre-historical-biographical` / `$genre-crime-noir`: Own period and suspense hosts for romantic subgenres.
