---
name: relationship-evolution
description: >
  Drives organic, event-grounded relationship change across chapters—slow
  deterioration, estrangement, compounding misunderstandings, earned
  reconciliation, and permanent endings—without sudden authorial jumps or magic
  resets. Use when making a bond erode over time, tracking fallout after harm,
  building hard-won forgiveness, or fixing relational tone whiplash between
  chapters. Not for initial relationship setup (use relationship-architecture),
  covert betrayals (use betrayal-and-loyalty), coercive abuse (use
  power-imbalance-toxic-dynamics), or drafting arguments (use
  dialogue-subtext-conflict).
---

# Relationship Evolution

Governs how established relationships actually change over the span of a novel — ensuring every shift in trust, affection, resentment, dependence, or power is earned on the page through lived events, compounding choices, and realistic emotional residue rather than abrupt authorial mood swings or instant reconciliation resets.

## When to use

- Planning or executing a gradual deterioration, cooling, estrangement, or deepening intimacy across multiple chapters (`development` / `modification`).
- Designing realistic misunderstandings rooted in psychology and partial knowledge rather than contrived mishearing.
- Earning a reconciliation that reckons honestly with actual harm, or executing a lasting breakup/ending that leaves permanent scars (`resolution`).
- Auditing adjacent chapters for relational tone whiplash where characters suddenly act warm or hostile without an intervening cause (`audit` / `editor`).

**When not to use:** For creating baseline independent relationship records, use `$relationship-architecture`. For concealed treason, double agents, and loyalty shockwaves, use `$betrayal-and-loyalty`. For manipulative or abusive escalation, use `$power-imbalance-toxic-dynamics`. For writing the specific line-by-line subtext of an argument scene, pair with `$dialogue-subtext-conflict`.

## Inputs and project memory

- **Read first (when a project exists):** `relationships/rel-*.md`, `indexes/relationships.json`, `indexes/events.json`, `indexes/knowledge.json`, and the relevant neighboring chapters (`manuscript/chapters/ch-*.md`) where the pair last interacted.
- **Write / update (only for approved `development`, `modification`, `resolution`, or post-draft sync):**
  - `relationships/rel-*.md` — append new row(s) to the **Turning points & evolution log** (`Timeline Order | Chapter | Event ID | Shift in Dynamic | Unresolved Damage / Debt`) and update qualitative dimensions without erasing earlier history.
  - `indexes/relationships.json` — update `current_status` (preserving old values in `historical_statuses`), update shifted dimensions (`trust`, `affection`, `resentment`, `dependence`, `conflict`, `power_balance`), append `turning_points`, and set `last_updated_chapter`.
  - `indexes/events.json` & `events/evt-*.md` — ensure every major relational turn links to a canonical `evt-*` ID.
  - `revisions/change-log.md` — record deliberate structural rewrites to an established relationship trajectory.

## Workflow

1. **Inspect the baseline and last on-page temperature.** Read `relationships/rel-*.md` and the last chapter in which A and B shared space or thought about each other. Note exact unresolved debts, secrets, and emotional weather so the next scene starts from reality, not memory drift.
2. **Enforce the Event-Grounded Shift Rule.** Identify the concrete `evt-*` (action, refusal, omission, sacrifice, public humiliation, or discovered lie) driving the change. If no event justifies the new emotional temperature, either design the missing stepping-stone beat or scale back the jump.
3. **Trace both participants' separate interpretations.** The exact same event rarely shifts A and B identically. Map what A believes happened, what B believes happened, what pride or fear prevents each from naming, and how each updates their working model of the other.
4. **Calibrate trajectory shape (never straight-line math).** Real relationships regress, plateau, flare into false warmth, and crack along old fault lines. Plan micro-beats of hesitation, defensive politeness, or temporary truce alongside major turning points.
5. **Apply the Earned Repair or Lasting Ending gate.**
   - If moving toward **reconciliation**, verify all three repair conditions below (no magic apology resets).
   - If moving toward **estrangement or permanent ending**, decide what residual grief, practical entanglement, or changed worldview lingers in later chapters.
6. **Sync relational memory and audit neighbor chapters.** Append the turning point to `relationships/rel-*.md` and `indexes/relationships.json`, archive superseded statuses in `historical_statuses`, and verify subsequent chapters reflect the new temperature cleanly.

## Craft principles and decision rules

### The five stages of organic deterioration

Relationships rarely snap from warmth to hatred in one scene without prior pressure. Gradual erosion normally progresses through recognizable stages:

1. **Unaddressed friction:** Small disappointments, broken minor promises, or asymmetrical effort rationalized away ("they're just under pressure").
2. **Loss of charitable interpretation:** The crucial cognitive pivot — ambiguous actions stop getting the benefit of the doubt and start registering as indifference or calculation.
3. **Defensive withholding:** One or both parties stop sharing vulnerable truths to avoid being hurt or judged, creating real information asymmetry (`indexes/knowledge.json`).
4. **Asymmetric escalation / testing:** Snide indirection, unilateral decisions made "to save time," or loyalty tests designed to prove the other doesn't care.
5. **Rupture or cold equilibrium:** Either an explosive reckoning or a chillingly polite estrangement where both keep performing civility while the real bond dies.

### Earned reconciliation vs magic reset

A reader immediately distrusts a reconciliation where severe harm disappears after one tearful speech. Earned repair requires:

- **Specific naming of actual harm:** Not vague "I'm sorry for everything," but confronting the exact betrayal, cowardice, or negligence committed.
- **Costly behavioral proof under pressure:** Changed action when old habits would have been easier or safer — not mere promises.
- **Permanent transformation of terms:** The relationship does *not* revert to Chapter 1 innocence. Trust returns unevenly, specific boundaries stay altered, and scars remain visible even inside genuine forgiveness.

### Non-idiot misunderstandings

Misunderstandings earn reader respect only when clearing them up is genuinely costly or psychologically blocked:
- Asking the clarifying question requires admitting a shameful secret, vulnerability, or suspicion that could itself destroy the bond.
- Both characters hold partial, rational evidence (`indexes/knowledge.json`) pointing cleanly toward opposite conclusions.
- Pride, loyalty to a third party, or genuine time/danger constraints block calm conversation — never a contrived 10-second interruption where one person walks out before hearing five words.

## Gotchas

- **Relational tone whiplash across chapters** -> Chapter 8 ends in bitter fracture, yet Chapter 10 drafts them bantering casually because the scene needed exposition -> always read `last_updated_chapter` and the latest row of `relationships/rel-*.md` before drafting any shared scene.
- **The "magic apology" reset** -> resolving 120 pages of accumulated neglect or injury with one eloquent monologue so the plot can move on -> require concrete behavioral cost and keep lingering wariness visible in subsequent chapters.
- **Overwriting relationship history instead of appending** -> replacing `current_status` without saving prior phases to `historical_statuses` or logging `turning_points` -> later continuity checks lose *when* the fracture occurred, breaking flashback and reference accuracy.
- **Forcing reconciliation on every broken bond** -> assuming every estranged family, friendship, or romance must heal by the climax -> honor permanent endings, bittersweet ceasefires, and irreconcilable drift when truer to the characters and `CREATIVE-BRIEF.md`.
- **Single-scene artificial breakup for Act 2 angst** -> manufacturing an out-of-character misunderstanding solely to create late-middle tension -> ground every fracture in flaws and asymmetries already established in `relationships/rel-*.md`.

## Verification

- **Automated (when a project directory and Python are available):** Run `python3 scripts/continuity-audit.py <project-dir>` and `python3 scripts/validate-project.py <project-dir>` to catch relationship drift, missing `evt-*` references, or schema mismatches in `indexes/relationships.json`.
- **Manual fallback checklist:**
  1. Every change in relational status or emotional axis cites a specific on-page or canonical `evt-*` turning point.
  2. `historical_statuses` and the turning-points table preserve the full chronological arc without deleting earlier stages.
  3. Any misunderstanding is sustained by real psychological cost or partial knowledge (`indexes/knowledge.json`), not contrived refusal to listen.
  4. Any reconciliation addresses concrete past damage with behavioral proof and leaves realistic new terms/scars.
  5. Adjacent chapters show consistent emotional temperature and unresolved residue.

## Related skills

- `$relationship-architecture`: defines the initial multi-axis baseline and independent `rel-*` record.
- `$betrayal-and-loyalty`: specializes in covert betrayal, double agents, discovery, and loyalty fallout.
- `$dialogue-subtext-conflict`: crafts the spoken subtext, evasions, and friction inside confrontation scenes.
- `$human-emotional-realism`: grounds shame, pride, denial, grief, and defensiveness driving relational shifts.
- `$change-impact-analysis`: traces downstream chapter ripples when modifying an already-drafted turning point.
