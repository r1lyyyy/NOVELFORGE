---
name: character-secrets-knowledge
description: >
  Designs personal secrets, concealed histories, unreliable or selective memories,
  deception habits, information asymmetry between characters, and multi-stage
  secret-reveal cascades. Models the daily psychological cost of hiding truths and
  coordinates secret entries with project memory. Use when creating a character's
  hidden past, designing what they conceal or misremember, or staging a truth reveal.
  Not for manuscript-wide epistemic ledger auditing or omniscience checks (use
  knowledge-state-tracking), betrayal plot architecture (use betrayal-and-loyalty),
  or macro twist engineering (use twists-reversals-reveals).
---

# Character Secrets & Knowledge

Builds believable concealed histories, asymmetric knowledge, and self-protective memory distortions so secrets actively shape behavior long before they surface—and break outward in realistic emotional and practical cascades when uncovered.

## When to use

- Use when inventing or deepening a character's personal secrets, concealed past, white lies, or selective/unreliable memories (`creation`, `development`).
- Use when mapping what one character hides from another and how maintaining that concealment distorts their everyday speech, boundaries, and choices.
- Use when designing a revelation scene or multi-chapter discovery cascade where truth leaks unevenly across the cast.

**When not to use:** Hand off full-manuscript epistemic ledger auditing and accidental character omniscience detection to `$knowledge-state-tracking`, betrayal plot mechanics to `$betrayal-and-loyalty`, mystery clue fairness to `$mystery-suspense-intrigue`, and structural plot reversals to `$twists-reversals-reveals`.

## Inputs and project memory

- **Read first (when a project exists):** `CANON.md`, the target `characters/*/char-*.md` (`## Psychology & interior architecture` and `## Backstory & key memories`), `indexes/knowledge.json` (existing `sec-*` records and epistemic states), `relationships/rel-*.md` (`secrets_between`), `indexes/setups.json`, and `indexes/timeline.json`.
- **Write / update (only during approved development/execution, never during read-only analysis):**
  - Update `## Secrets & self-deceptions` and `## Backstory & key memories` in `characters/*/char-*.md`.
  - Add or update the corresponding `sec-*` entry in `indexes/knowledge.json` (using controlled `knowledge_epistemic_state`: `knows`, `suspects`, `mistaken`, `unaware`, `concealing`) and coordinate with `$knowledge-state-tracking` for chapter-level enforcement.
  - Record `secrets_between` in affected `relationships/rel-*.md` and any planted behavioral clue in `indexes/setups.json`.

## Workflow

1. **Classify the secret's epistemic reality.** Separate strictly:
   - **True concealed fact (`concealing`):** Character knows the truth and actively hides, edits, or deflects around it.
   - **Sincere false belief (`mistaken`):** Character genuinely believes an untrue version (lied to by others, misread evidence, or misremembered).
   - **Selective / self-protective memory:** Character recalls the factual outline while quietly revising their own agency, motive, or timing to remain tolerable to themselves.
   - **Half-formed suspicion (`suspects`):** Character senses mismatch without proof and tests conversations cautiously.
2. **Define the maintenance cost.** A secret is active work. Document:
   - **Why they keep hiding it *now*:** Not just why they hid it originally—what concrete loss (love, liberty, livelihood, self-image, someone else's safety) still keeps them quiet today?
   - **Cover story & maintenance habits:** What plausible alternative explanation do they offer? Which rooms, topics, dates, or people do they steer away from?
   - **Unintended leakage (tells):** Two subtle behavioral discrepancies—over-prepared answers, unexplained generosity born of guilt, sharp irritation at adjacent topics—that read benignly on first pass and click on reread.
3. **Map the asymmetry matrix.** Before any key scene, chart who knows, who suspects, who is mistaken, who is unaware, and what the *reader* knows (`reader_knows_at_order`). Decide intentionally whether the scene runs on **mystery** (reader unaware), **suspense/dramatic irony** (reader knows, target unaware), or **shared blind spot** (both characters mistaken in incompatible ways).
4. **Architect the reveal cascade (not a single detonation).** If/when the secret breaks, trace at least three staggered ripples:
   - **Channel of discovery:** Accidental slip, physical artifact, third-party testimony, confession under duress, or delayed deduction?
   - **Secondary betrayal of concealment:** Often the reveal hurts less for the original act than for *how long* it was hidden or *who else knew*.
   - **Asymmetric spread:** Who learns first, who learns late, who hears a garbled version, and who chooses to pretend they still don't know?
5. **Sync records and hand off ledger auditing.** Update `char-*.md`, `relationships/rel-*.md`, `indexes/knowledge.json`, and `indexes/setups.json`. Hand off manuscript-wide omniscience verification to `$knowledge-state-tracking`.

## Craft principles and decision rules

- **Secrets alter the temperature of ordinary scenes.** If a character carries a devastating secret from Chapter 1 to Chapter 16 without it ever warping a small decision, a flinch, a delayed reply, or a strangely rigid boundary, the secret feels bolted on retroactively.
- **Real liars stay as close to the truth as possible.** Effective concealers rarely invent elaborate theatrical fictions. They omit one name, shift a timestamp by an hour, let the listener draw a convenient assumption, or tell an embarrassing lesser truth to hide a fatal one.
- **Unreliable memory follows emotional self-defense, not random amnesia.** Real people remember concrete sensory fragments vividly while smoothing over their own cowardice, conflating two similar weekends, or retroactively believing they "always knew." Preserve specific emotional logic behind every memory distortion.
- **Earn dramatic irony without treating unaware characters as fools.** If a character misses obvious clues, give them a legitimate psychological reason—trust built over years, urgent competing crises, confirmation bias, or skillful misdirection by the concealer.
- **Confessions are rarely clean or total.** When cornered, most people trickle-truth: admitting only what the interrogator can already prove, softening verbs, or shifting blame before the full story comes out.

### Four concealment patterns & their scene textures

| Concealment type | How the character handles direct questions | Natural tell to plant early (`setups.json`) |
|------------------|--------------------------------------------|---------------------------------------------|
| **Omission / silence** | Answers truthfully while leaving out one critical actor or hour | Unusually crisp transition to a helpful follow-up question |
| **Lesser-sin decoy** | Confesses an embarrassing minor fault to halt deeper probing | Concedes fault a beat too readily to close the topic |
| **Self-deceiving memory** | Recalls an event with genuine emotion that contradicts physical evidence | Minor detail clashes cleanly with a third party's matter-of-fact account |
| **Protective lie** | Lies to shield another character, accepting resentment rather than exposing them | Absorbs unfair blame with odd composure |

## Gotchas

- **Retroactive secret insertion** -> revealing a huge hidden history in Chapter 17 that contradicts the character's unguarded Chapter 3 interiority -> breaks reader trust; if the secret exists in a close-POV character's mind early on, either use selective evasion/denial honestly or verify earlier chapters via `$change-impact-analysis`.
- **Accidental omniscience leak** -> a character who is `unaware` in `indexes/knowledge.json` acts cautiously around a suspect or references a hidden motive too early -> always verify epistemic state before drafting and run `$knowledge-state-tracking` / `continuity-audit.py`.
- **Simultaneous cast-wide realization** -> one character discovers a secret in Chapter 12 and by Chapter 13 every character across town behaves as if they read the transcript -> track explicit transmission channels (`who told whom, and when`) in `indexes/knowledge.json`.
- **Confusing lying with being mistaken** -> tagging a genuinely misled character as `concealing` (or a deliberate liar as `mistaken`) -> corrupts interiority and dialogue subtext; keep the 5 `knowledge_epistemic_state` values sharp.
- **Over-telegraphed guilt** -> having the secret-holder constantly sweat, glance nervously at a locked drawer, and think "If only she knew what I did in Prague" -> turns suspense into melodrama; keep concealment habitual, practiced, and quiet until specific triggers press on it.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  ```
  Confirm zero knowledge-omniscience violations, valid `sec-*` IDs and `knowledge_epistemic_state` enums in `indexes/knowledge.json`, and valid `reader_knows_at_order` alignment with `indexes/timeline.json`.
- **Manual fallback checklist:**
  - Every major secret has an active present-day maintenance cost and at least one planted subtle tell.
  - Epistemic states distinguish clearly between `knows`, `suspects`, `mistaken`, `unaware`, and `concealing`.
  - No POV narration cheats by hiding a fact the POV character would unavoidably be thinking about in that exact moment.
  - Reveal plan specifies discovery channel, secondary trust fallout, and staggered spread across affected characters.

## Related skills

- `$knowledge-state-tracking`: Owns the manuscript-wide epistemic ledger (`indexes/knowledge.json`) and accidental omniscience audits.
- `$betrayal-and-loyalty`: Architects deliberate betrayals, double agents, and loyalty fractures built on concealment.
- `$foreshadowing-payoff-ledger`: Tracks early behavioral tells and clues (`indexes/setups.json`) so reveals feel fair in hindsight.
- `$character-pov-reliability`: Uses selective memory, omission, and self-deception to execute unreliable narration.
- `$dialogue-subtext-conflict`: Turns active concealment and asymmetric knowledge into charged conversation.
