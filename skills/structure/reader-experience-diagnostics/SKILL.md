---
name: reader-experience-diagnostics
description: >
  Evaluates the manuscript from inside the reader's experience: tracking curiosity,
  suspense, emotional investment, comprehension, confusion, information overload,
  attachment, expectation, revelation timing, and satisfaction chapter by chapter.
  Use when diagnosing why readers disengage or misread, checking whether mystery is
  actually mysterious, or assessing an ending's landing. Never confuses withholding
  information with creating mystery. Not for prose-level style diagnosis (use
  anti-slop-craft), scene-level design (use scene-intelligence), or who-knows-what
  ledger mechanics (use knowledge-state-tracking).
---

# Reader Experience Diagnostics

Owns the simulated reader: a running model of what a first-time reader knows, feels, wants, and misunderstands at every point in the manuscript. Craft skills design the machine; this skill tests what the machine does to the person operating it. Its core discipline is separating what the *writer* knows from what the *reader* knows — the single most common failure in long fiction.

## When to use

- When a user asks why readers might lose interest, get confused, or fail to feel what the story wants them to feel (`analysis`, `audit`).
- Before and after structural revisions, before submission, and when calibrating reveal timing (`audit`).
- When the user asks whether a twist is fair, an opening hooks, or an ending satisfies (`analysis`).

**When not to use:** Hand off sentence-level slop and generic-pattern detection to `$anti-slop-craft`, single-scene design to `$scene-intelligence`, the factual who-knows-what ledger to `$knowledge-state-tracking`, and macro pacing curves to `$pacing-and-tension`.

## Inputs and project memory

- **Read first (when a project exists):** `manuscript/chapters/` in reading order, `indexes/knowledge.json` (reader-parity tracking), `indexes/setups.json` (promises made), `indexes/plotlines.json` (open loops), `PROJECT.md` (intended audience + reader contract), `CREATIVE-BRIEF.md`.
- **Write / update:** reader-experience reports in `continuity/reader-experience-*.md` (or `revisions/notes-*.md`); reader-knowledge checkpoints may extend `indexes/knowledge.json` under a `reader` pseudo-entity where the project schema supports it.
- **Read-only discipline:** this skill diagnoses; it never edits manuscript or canon unless the user approves specific repairs, which then route through the owning skills.

## Workflow

1. **Reconstruct the naive reader.** Forget everything you know as the writing agent. Walk the manuscript in order, tracking after each chapter: what the reader knows (facts, names, relationships), what the reader *believes* (correct and incorrect), what the reader is currently curious about, and whom the reader has been given a reason to care about. Note the exact page positions where knowledge and belief change.
2. **Score the five channels per act:** curiosity (open questions the reader *feels*), suspense (anticipated collisions with stakes), comprehension (can the reader say what is happening and to whom), attachment (characters with earned emotional investment), and momentum (desire to read on at each chapter exit). Low scores diagnose; mixed scores locate (e.g., high curiosity + low comprehension = withheld-but-confusing).
3. **Separate mystery from murk.** Mystery = reader knows a question is live and has material to reason with. Murk = reader is missing so much they cannot form the question. Test: can the naive reader state, in one sentence, what they are wondering? If not, the withholding has overshot — clarity of the *question* must precede concealment of the *answer*.
4. **Check information flow against intention.** For every scene, note what the writer intends the reader to feel and whether the material on the page produces it: is the intended dread built from concrete threats or from adjectives? Is the intended grief grounded in attachment built earlier, or assumed? Flag intended-effect gaps with page cites.
5. **Track the reveal schedule.** List every planned revelation with its landing chapter; assess spacing (clumps read as noise), preparation (were the right crumbs planted?), and recontextualisation value (does the reveal change earlier scenes' meaning?). A reveal that changes nothing was a fact, not a beat.
6. **Test the exit conditions.** At each chapter exit, ask: does the naive reader have a reason to continue? Classify the pull (question, dread, promise, attachment, momentum) and note exits with no pull.
7. **Assess the ending from inside.** Having tracked the promises, check the ending honours, deliberately subverts, or re-negotiates them — and whether satisfaction (or intended dissatisfaction) is earned on the page. Separate "ambiguous" from "unresolved": ambiguity is two grounded readings; unresolved is neither.
8. **Report with page cites and repair routing.** Deliver findings ordered by reader impact, each mapped to the owning skill (`$pacing-and-tension`, `$anti-slop-craft`, `$scene-intelligence`, etc.) and marked read-only until the user chooses repairs.

## Craft principles and decision rules

- **The reader is always behind you.** The writer has read every draft; the reader has read none. Any judgment made with manuscript knowledge in hand is invalid — this is why the naive-reader reconstruction precedes every other step.
- **Withholding is a loan; clarity is the interest.** Concealment raises a debt of comprehension that repayment must exceed; every withheld fact needs a scheduled, prepared reveal, and the question must stay legible while the answer hides.
- **Confusion is not depth.** Difficulty readers consent to (unreliable narrator games, nonlinear structure with anchors) differs fundamentally from difficulty imposed on them (unanchored pronouns, unexplained relationships, similar names). Consent is built in the opening contract; violation later is a bug.
- **Attachment is built in units.** Readers bond through small specific competencies, desires, jokes, and acts of care witnessed on the page — not through being told a character is beloved. If a death or reunion lands flat, the deficit is upstream, usually thousands of words before the emotional scene.
- **Overload is a sequence problem, not a volume problem.** Nine new names in one chapter is fatal; nine new names across five chapters with functional tags is fine. Distribute introductions; give each new entity one vivid handle at first meeting.
- **Dramatic irony is the highest-yield investment.** The reader knowing what a character does not converts every subsequent scene into suspense for free — but it requires the reader's knowledge to be *deliberately* planted, not incidentally leaked.
- **Satisfaction is a promise ledger.** Endings are judged against promises the story made — explicitly or through genre. List the promises before judging the landing; subversion only satisfies when the original promise was felt.

## Gotchas

- **Writer-knowledge contamination** -> judging a scene "clear" because you know who "she" and "the colonel" are -> rebuild the naive reader before each audit; every clarity claim needs a first-passage test.
- **Mystery overshoot** -> hiding so much that readers cannot form questions -> keep the question live and legible; conceal answers, not the existence of the puzzle.
- **Attachment debt** -> a major emotional beat relies on feelings the text never built -> flag the upstream deficit with specific missing units (no witnessed care, no want, no cost) rather than patching the emotional scene itself.
- **Reveal clumping** -> three revelations in one chapter cancel each other -> respace across chapters, each with its own preparation and aftermath.
- **Ambiguity by omission** -> an ending called "ambiguous" that is actually unexplained -> ambiguity requires two fully supported readings on the page; if evidence for neither reading exists, it is unresolved, and only the user can decide to leave it so.
- **Tone-deaf audience fit** -> diagnosing "problems" that are the intended reader contract (deliberately unsympathetic protagonist, open ending, slow literary opening) -> check `PROJECT.md`/`CREATIVE-BRIEF.md` for the declared contract; grade against it, not against genre defaults.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/reference-check.py <project-dir>
  python3 scripts/continuity-audit.py <project-dir>
  ```
  Report file exists and links cleanly; no manuscript/canon mutations occurred during the diagnostic (validated by unchanged project records except the report itself).
- **Manual fallback checklist:**
  - Naive-reader reconstruction documented per act: knows / believes / curious about / attached to.
  - Five channels scored with page cites; every low score has a named cause.
  - Mystery-vs-murk test applied to every withheld fact; question legibility confirmed.
  - Reveal schedule table built: preparation, spacing, recontextualisation value.
  - Every chapter exit classified by pull type; zero-pull exits flagged.
  - Ending assessed against an explicit promise ledger; ambiguity vs unresolved distinguished.
  - All findings marked read-only with repair routing to owning skills.

## Resources

- Read [references/reader-audit-protocol.md](references/reader-audit-protocol.md) when running a full-manuscript reader audit, building the naive-reader table, or calibrating reveal spacing and opening hooks for a specific audience contract.

## Related skills

- `$pacing-and-tension`: Owns the momentum machinery this skill measures from the reader's side.
- `$anti-slop-craft`: Owns prose-level pattern problems that degrade reader trust.
- `$scene-intelligence`: Owns per-scene design that reader diagnostics evaluate in aggregate.
- `$knowledge-state-tracking`: Owns the character-knowledge ledger; this skill adds the reader as a tracked perspective.
- `$mystery-suspense-intrigue`: Owns fair-play mechanics whose felt effect this skill verifies.
- `$climaxes-and-resolutions`: Owns ending construction whose landing this skill assesses.
