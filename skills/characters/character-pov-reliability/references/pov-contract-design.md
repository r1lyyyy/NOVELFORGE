# POV Contract Design

## Contents

- The contract block (template)
- Person/tense selection guide
- Distance default and movement design
- Unreliability engineering per class
- Tell taxonomy
- Contract-change procedure (mid-project)
- Audit sweep protocol

## The contract block (template)

```markdown
## Narration Contract

- **Person & tense:** <first past / third limited past / ...>
- **POV set:** <whose heads, at what frequency — or single>
- **Distance default:** <level 2–5 on the continuum>; sanctioned movements: <crisis → deeper; aftermath → recover>
- **Reliability class:** <reliable-but-finite / naive / self-deceiving / deceptive / retrospective> — duties: <from duty table>
- **Knowledge rule:** narrator narrates only vantage-supplied fact; inference marked by confidence
- **Frame (if retrospective):** <who tells, when, why; then/now tense rules>
- **Declared exceptions:** <any sanctioned multi-mind access, authorial irony, etc.>
```

Place in `STYLE-GUIDE.md`; every new chapter checks against it.

## Person/tense selection guide

| Choice | Buys | Costs | Fits |
|---|---|---|---|
| First person, past | Intimacy, voice, built-in unreliability | Scope limits; one mind's blind spots | Voice-driven, confessional, mystery-witness |
| First person, present | Immediacy, locked knowledge | Sustaining for a novel; plot logic strains | Thriller, YA immediacy |
| Third limited | Intimacy with flexibility | Distance discipline needed | Default modern novel register |
| Third, rotating | Ensemble breadth | Handoff craft; identity clarity | Epic, multi-strand (`$multi-pov-architecture`) |
| Omniscient | Sweep, irony, judgement | Intimacy dilution; needs declared rules | Sagas, fables, ironist literary |
| Second person | Complicity, unease | Sustaining difficulty | Experimental, accusation frames |

Decision tests: whose interiority drives the book? Should the reader trust the teller? Does the plot need knowledge the POV cannot have (if yes: restructure, don't cheat)? Record answers in the contract.

## Distance default and movement design

From the continuum (1 reportorial → 7 stream): most novels live at 3–4 (close third with idiom) with sanctioned plunges to 5–6 at wounds. Design per project:

- **Default:** the resting register between dramatic beats.
- **Plunge triggers:** crisis, decision, recognition — pre-declare which beats may pull deep.
- **Recover rule:** after depth, move outward one level for aftermath (the flatness performs shock).
- **Wide shots:** level 1–2 for transitions and context; budget them (two per chapter maximum or the intimacy thins).

Movement is meaning: a plunge at the wrong beat misemphasises. When auditing, ask of every depth change: what beat justifies it?

## Unreliability engineering per class

**Naive:** choose the innocence's shape (age, culture, ideology); the narrator reports accurately and interprets wrongly. Craft: the reader must be able to out-read them — plant adult-level clues the narrator walks past without comment. Duty: the gap is catchable; naive narration that hides *facts* (not just meaning) is deception in disguise.

**Self-deceiving:** the narrator edits before telling — minimising their part, assigning motive to others, rehearsing grievances. Craft: the edit's *shape* is the tell (what's missing, what's too smooth, where the attention slides off). The text never winks; the reader catches the shape. Duty: rereading rewards; the tell density must survive a cold reread.

**Deceptive:** the narrator knows and lies. Craft: fair-play — at least two catchable tells per major lie (a contradiction with narrated fact, a too-specific denial, an elision the prose marks). The reveal must let the reader re-see earlier scenes honestly. Duty: no undetectable lies; the reader can lose, but fairly.

**Retrospectively compromised:** distance in time, guilt, agenda. Craft: pin the telling moment (why now? to whom?); then/now distinction in tense and diction; the memory's errors dated (what twenty years does to a detail). Duty: the frame holds; time confusion is not technique.

**Mixed classes** (naive + retrospective is common): declare the blend in the contract; each component obeys its own duty.

## Tell taxonomy

| Tell | Mechanism | Example shape |
|---|---|---|
| The elision | narration skips the wound | "After that afternoon — but I'm ahead of myself." |
| The over-assertion | certainty where doubt belongs | "She never once lied to me." |
| The mis-weighted detail | attention slides to the trivial | pages on the hat; nothing on the blood |
| The contradicting claim | narration vs narrated fact | says they were home; scene shows otherwise |
| The borrowed judgement | opinion sourced from someone else | "Everyone agreed he had it coming." |
| The too-smooth account | rehearsal texture | polished phrasing where a memory would snag |
| The second version | the same event retold differently | ch. 2's version vs ch. 30's |

Log each planted tell in `indexes/setups.json` with: location, which class-duty it serves, and its revelation (or deliberate non-revelation) plan.

## Contract-change procedure (mid-project)

Changing person, tense, distance default, or reliability class after drafting:

1. Route through `$change-impact-analysis`: which chapters, which contract duties, which reader expectations.
2. Present options: full conversion (cost scales with length), dual-timeline frame (add a retrospective frame rather than convert), or abandon the change.
3. User authorizes; execute; audit the whole manuscript against the new contract; log in `revisions/change-log.md` and decisions if canon-adjacent.

## Audit sweep protocol

1. Per chapter: person/tense matches contract? POV owner matches rotation record?
2. Head-hop scan: any sentence only another mind could know/feel?
3. Distance scan: depth changes justified by beats?
4. Knowledge scan: narration facts vs `indexes/knowledge.json`.
5. Reliability scan: class-consistent behaviour; tells present where duties require; no unexplained neutrality.
6. Frame scan (retrospective): then/now distinctions maintained; frame teller's stake alive.
7. Report violations with cites; fix within contract or flag contract changes (never silently either).
