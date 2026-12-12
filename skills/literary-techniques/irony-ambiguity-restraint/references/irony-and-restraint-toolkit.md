# Irony & Restraint Toolkit

## Contents

- Dramatic irony construction protocol
- Situational irony fairness test
- Verbal irony voice rules
- Funded-ambiguity engineering
- Understatement calibration ladder
- Negative space decisions
- Repair patterns

## Dramatic irony construction protocol

1. **Choose the secret** (a fact, an identity, an intention, a countdown).
2. **Plant reader knowledge deliberately:** a scene where the reader watches the secret being set (the letter written, the affair begun, the diagnosis received). Incidental reader knowledge is weak; staged knowledge is strong.
3. **Map the gap's duration:** from the plant to the harvest, list the scenes where the unaware character acts on false knowledge. Each such scene is free suspense — verify at least two or three *use* the gap (a cheerful remark that wounds; a plan the reader can see failing).
4. **Design the harvest:** the moment false knowledge costs. Best harvests invert a planted warm moment (the blessing given to the betrayer; the debt repaid to the dead).
5. **Choose the aftermath:** whether the character ever learns (and the cost of that learning), or never does (which converts irony into tragedy-of-position). Both are valid; drift between them is not.
6. **Ledger sync:** record the plant and harvest in `indexes/knowledge.json` (reader-parity) and `indexes/setups.json` (the harvest as a payoff).

## Situational irony fairness test

An inverted outcome is fair when all four hold:

1. **The expectation was established by the story** (not by genre default alone): the story showed why everyone believed X.
2. **The inversion arises from established material:** a trait, rule, debt, or decision already on the page produces the reversal.
3. **The inversion means something:** it recontextualises a theme or a relationship, not just surprise.
4. **Coincidence contribution ≈ zero:** remove any lucky timing; if the inversion cannot survive, re-source it from character or system.

Failure of #2 = twist (route to `$twists-reversals-reveals` for fairness machinery). Failure of #3 = gimmick; cut or re-anchor.

## Verbal irony voice rules

- Irony is distributed by biography, not by cast-wide licence. Give each ironic speaker a *reason* for the habit (class armour, family culture, self-protection) and a *cost* sometimes (the quip that lands wrong, the moment sincerity was needed and the habit failed).
- Let the habit fail under real pressure: an ironic speaker, genuinely frightened, speaks plainly — the drop itself is characterization.
- Distinguish sarcasm (aggressive, target present) from irony (oblique, often target absent) from deadpan (flat delivery, no signal) — and give different speakers different instruments.
- In narration, irony belongs to the narrative contract: a consistent ironist narrator is a style decision (record in `STYLE-GUIDE.md`); occasional arch asides in a sincere narrator is drift.

## Funded-ambiguity engineering

For each ambiguous element (ending, act, gesture, motive):

1. **Name reading A and reading B** in one sentence each. If you cannot, you have murk, not ambiguity — stop and decide what actually happens (or get the user to decide to leave it unresolved, recorded as such).
2. **Fund A:** list 2–4 concrete textual supports (events, lines, images) an attentive reader could cite.
3. **Fund B:** the same. Supports must be *different* evidence, not the same evidence read optimistically.
4. **Check the fusion:** does any single sentence adjudicate (make A or B impossible)? Repair by cutting or rewording the adjudicating sentence.
5. **Document both readings** in `CANON.md` as `canon_status: "deliberately_ambiguous"` with the support lists — so future drafting and audits preserve the design.
6. **Test on the naive reader:** both readings should be findable by an attentive first-time reader, neither forced by obscurity.

Ending-specific: ambiguity at the ending needs the *emotional* truth settled even when the *factual* is not — the reader should know what the not-knowing *means* (dread, peace, ongoing cost). Factual ambiguity over emotional murk is the usable combination; both-murk is a shrug.

## Understatement calibration ladder

| Level | Rendering | When |
|---|---|---|
| 0 — Performed | tears, declarations, "she was devastated" | Rarely; other characters may do it |
| 1 — Stated minimal | one plain sentence of feeling | Early attachment building |
| 2 — Behavioural | action instead of feeling ("She made tea for two, then poured one out") | Standard restraint register |
| 3 — Displacement | feeling routed into wrong object (folding laundry with violence; furious at a waiter) | High-pressure scenes |
| 4 — Procedure | numb competence (forms, logistics, exact routines) | Shock and grief registers |
| 5 — Absence | the reaction never shown; the scene cuts away | Once per novel at most; peak trust |

Rules: ascend the ladder as stakes rise (later, worse events get *higher* numbers, not bigger performances); never two level-5s; every level ≥2 needs one grounding detail (a physical object, a misdirected motion) to keep the signal above the flatness floor.

## Negative space decisions

Each omission (unshown death, unopened letter, unseen act) must answer:

1. **What does the reader imagine instead?** (You are delegating to their imagination — know what you are delegating.)
2. **Why is their version stronger?** (Specificity of dread, complicity, respect for the unspeakable.)
3. **What anchors the gap?** The frame before and after must bracket the absence (the corridor before, the kitchen after) so the gap has shape.
4. **Is the information needed later?** If the omitted fact matters mechanically (who did it, what was said), it needs a canon answer in `CANON.md` even if never shown — undisclosed-to-reader ≠ undecided.

## Repair patterns

- **The explained irony:** delete the announcement; if the reader lacks the knowledge to feel the gap, plant it earlier (one scene) rather than explaining it later.
- **The adjudicated ambiguity:** find the sentence that settles it; cut or counterweight with equal evidence for the other reading.
- **The sentimental flood:** apply the ladder — convert stated feeling to behaviour/displacement; keep exactly one grounded physical detail.
- **The dead restraint:** add the missing grounding detail; or descend one ladder level; or check whether attachment was ever built (if not, the repair is upstream).
- **The coincidence inversion:** re-source the situational irony from an established trait or system; if nothing on the page can produce it, the inversion is wrong for this story.
