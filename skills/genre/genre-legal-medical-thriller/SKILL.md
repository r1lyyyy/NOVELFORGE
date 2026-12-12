---
name: genre-legal-medical-thriller
description: >
  Directs legal thrillers, courtroom drama, and medical thrillers: procedure as
  suspense engine, institutional pressure, case preparation, trial and clinical
  escalation, ethical collisions, and expert knowledge made dramatic without
  infodump. Use when plotting or drafting courtroom battles, investigations by
  lawyers or doctors, outbreak or clinical cover-up suspense, or malpractice and
  malfeasance inside institutions. Not for police procedural craft (use
  genre-mystery-detective), general research verification (use domain-research-protocol),
  or political-institutional fiction without case mechanics (use genre-political-war).
---

# Legal & Medical Thriller

Owns the institutional procedural thriller: stories where the suspense engine is expertise under pressure — a case built or defended, a diagnosis chased, a cover-up peeled — inside systems (courts, hospitals, firms) whose rules are real, learnable, and merciless. Craft duties: make procedure dramatic by stakes and deadlines rather than jargon; verify the institutional mechanics; keep the human cost visible inside the institutional machine.

## When to use

- Designing legal thrillers: case construction, discovery, plea pressure, trial escalation, verdict aftermath (`creation`, `development`).
- Designing medical thrillers: diagnosis chases, outbreak timelines, ethics-committee collision, cover-up exposure (`creation`, `development`).
- Auditing drafts where procedure is decorative, wrong, or has surrendered suspense to infodump (`analysis`, `audit`).

**When not to use:** Hand off police-procedure engine to `$genre-mystery-detective`, factual verification of law/medicine to `$domain-research-protocol` + `$historical-period-accuracy`, and statecraft-scale institutional fiction to `$genre-political-war`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `research/` (case law, procedure, clinical facts — verified via `$domain-research-protocol`), `world/organisations/` (firm, court, hospital hierarchies), `indexes/characters.json`, `indexes/knowledge.json` (who knows which case fact — discovery discipline), `indexes/timeline.json` (statutes of limitation, disease progression, court calendars).
- **Write / update:** `research/` findings tagged by tier; knowledge ledger for case facts; event records for filings, hearings, procedures; prose under approved execution.

## Workflow

1. **Pick the case engine and its clock.** Legal: wrongful conviction, malpractice defence, corporate cover-up, capital defence. Medical: misdiagnosis chased, outbreak contained, ethics breached. Attach a hard clock (trial date, statute, disease curve, organ viability) — the clock converts procedure into suspense.
2. **Verify the procedure before dramatising it.** Research the actual mechanics (jurisdiction's stages of trial, evidentiary rules, hospital escalation pathways, consent law); tag findings by confidence tier; where fiction departs from reality, mark the departure deliberately (dramatic compression) rather than by ignorance. Route deep verification to `$domain-research-protocol`.
3. **Convert expertise into conflict, not lecture.** Every procedural fact must be fought over: objections sustained, consent forms contested, differential diagnoses argued. If two experts could not disagree about it, it is set dressing, not scene.
4. **Engineer the discovery ladder.** Suspense escalates by information arriving in contested instalments: a document, a witness, a test result — each changing the case's price. Log every instalment in the knowledge ledger; opponents must react to what they can know.
5. **Build the institutional pressure.** Firms bill, hospitals settle, prosecutors care about conviction rates: give the institution its own agenda pressing on the protagonist. The best institutional thrillers cost the hero something real — career, licence, mentor — for pursuing the truth.
6. **Stage the set-pieces the genre promises.** Cross-examination, the半夜 code blue, the hearing: these are the genre's action scenes — choreograph them with turns (the unexpected answer, the flatlined patient who stabilises) and stakes visible in the room.
7. **Land the verdict/outcome with cost accounting.** Winning and losing both bill: verdicts have aftermath (appeals, licences, the client's real life). Close the promise ledger: the question the case posed is answered, whatever the formal outcome.

## Craft principles and decision rules

- **Procedure is suspense when it has a clock and a price.** A filing deadline is a ticking bomb; a consent form is a trap; a differential diagnosis is a deduction duel.
- **The adversary is smarter, not dumber.** Opposing counsel and covering institutions defend well; victories must be built, not gifted by opponent error.
- **Ethics are the genre's true stakes.** The dilemma (defend the guilty client? breach protocol to save the patient?) outranks the whodunit; the choice under institutional pressure is the story.
- **One expert phenomenon per reveal.** Don't stack three legal/medical surprises into one scene; the genre's pleasure is stepwise mastery.
- **Jargon follows the POV's competence.** Experts think in shorthand; lay POV characters force translation (which doubles as reader service) — choose who knows what per scene.
- **Reality compression is a decision, not a default.** Where the true procedure is too slow for fiction, compress deliberately and consistently (one fictional rule, applied everywhere), recorded in `CANON.md` — never an accidental hybrid of real and invented procedure.

## Gotchas

- **Infodump cross-examination** -> characters lecturing procedure at each other -> recast as contested moves (objection, ruling, rebuttal); exposition only when a lay character forces it.
- **Decorative hospital** -> medicine as mood lighting -> verify every procedure's actual mechanics; route to `$domain-research-protocol`; wrong medicine breaks the genre's contract.
- **Opponent idiocy** -> the cover-up collapsing through convenient stupidity -> give the institution a real defence; the hero wins by outworking, not out-idiocying them.
- **Clockless case** -> procedure without deadlines -> attach the clock early; check timeline arithmetic (`$timeline-chronology`).
- **Outcome without cost** -> the big win with no bill -> account the aftermath: career, relationships, the client's life; log as events.
- **Hybrid procedure** -> real rules mixed with invented ones unknowingly -> record deliberate departures in CANON; verify the rest against sources.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  ```
  Case-fact knowledge ledger consistent; clock arithmetic valid; research links resolve.
- **Manual:** every procedural beat verified or deliberately marked fictional; expertise delivered through conflict; discovery instalments ledgered; institutional pressure active; set-pieces choreographed with turns; outcome billed.

## Related skills

- `$domain-research-protocol`: Owns legal/medical fact verification and source tiers.
- `$genre-mystery-detective`: Owns investigation engine variants.
- `$knowledge-state-tracking`: Owns the case-fact ledger discovery must obey.
- `$genre-political-war`: Owns statecraft-scale institutional fiction.
- `$narrative-events-consequences`: Owns verdict/scandal aftermath webs.
- `$timeline-chronology`: Owns the procedural clocks.
