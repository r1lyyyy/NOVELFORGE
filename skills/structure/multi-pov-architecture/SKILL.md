---
name: multi-pov-architecture
description: >
  Designs multi-protagonist and rotating-POV novels: choosing who earns a viewpoint,
  sequencing POV chapters, engineering clean handoffs, balancing screen time, keeping
  each narrator's voice and knowledge distinct, and preventing head-hopping and
  accidental omniscience. Use when a story has several viewpoint characters, rotating
  first-person or third-limited chapters, ensemble casts, or dual timelines with
  different narrators. Not for deciding narrative distance inside a single POV (use
  character-pov-reliability), unreliable-narrator craft itself (use
  character-pov-reliability), or nonlinear time structures (use
  nonlinear-experimental-structure).
---

# Multi-POV Architecture

Owns the architecture of novels told through several minds: which characters earn a camera, in what rotation, with what information walls between them, and how the reader keeps four or eight threads straight without a character list. POV is an information contract with the reader — this skill designs the contract and polices its enforcement.

## When to use

- When planning or revising a novel with multiple viewpoint characters, rotating chapters, or ensemble narration (`creation`, `development`, `modification`).
- When diagnosing why readers confuse narrators, skim certain POV threads, or the rotation feels mechanical (`analysis`, `audit`).
- When adding or removing a POV thread to an existing rotation (`modification` — trace impact with `$change-impact-analysis` first).

**When not to use:** Hand off psychic-distance calibration and narrator reliability within one viewpoint to `$character-pov-reliability`, timeline mechanics across POV tracks to `$timeline-chronology`, and braided *plotlines* (as opposed to viewpoint threads) to `$multi-strand-plotting`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md` (declared POV scheme), `indexes/characters.json` (status + location per POV per chapter), `indexes/knowledge.json` (who knows what — POV walls!), `indexes/timeline.json` (simultaneous tracks), `indexes/plotlines.json`, `STYLE-GUIDE.md` (voice signatures), and chapter records in `manuscript/chapters/`.
- **Write / update:** the POV rotation plan in `outlines/` (chapter -> POV map with rationale); `indexes/characters.json` `pov_chapters`; chapter records' `pov` field; voice signatures in `STYLE-GUIDE.md` if a new narrator enters.
- **Never:** give a non-POV character knowledge of events from another POV's chapters unless a transfer scene exists (`$knowledge-state-tracking`).

## Workflow

1. **Interrogate every candidate POV.** A viewpoint must earn its camera: unique information no other thread holds, a distinct voice, an arc that changes, and stakes that would be invisible from outside. Merge or demote candidates that fail two or more tests — most ensemble novels over-count POVs by half.
2. **Define each narrator's instrument.** For each POV, record: pronoun and tense, psychic distance default, knowledge perimeter, voice fingerprint (syntax, lexicon, what they notice — `$voice-differentiation`), and what they systematically misread. Distinct instruments are what make rotation legible.
3. **Design the rotation with intent, not arithmetic.** Choose a cycle (strict A-B-C, weighted A-B-A-C, escalating) that serves tension: cut away at peaks to build appetite, return at rises, and let the weakest thread borrow structure from the strongest. Never rotate merely to be fair.
4. **Engineer handoffs.** At every POV switch, close the outgoing scene on a hook or turn, then open the incoming one with an instant mooring: narrator identity within a paragraph, time-and-place anchor, and a different textual rhythm than the chapter just ended.
5. **Police the information walls.** Track what each POV knows in `indexes/knowledge.json`; dramatic irony across POVs is designed (reader knows, character doesn't), but character-to-character knowledge must transfer on the page. Audit for accidental telepathy every session.
6. **Balance screen time against importance, not equality.** Protagonist threads may justly dominate; a POV that exists for one revelation should be a cameo, a letter, or a cut. Re-balance whenever a thread's share no longer matches its structural load.
7. **Audit cross-track continuity.** Simultaneous events witnessed by two POVs must match in weather, timing, and background detail; run `scripts/continuity-audit.py` and `scripts/timeline-check.py`, then verify each POV thread's individual arc advances — rotation is not a substitute for progress.

## Craft principles and decision rules

- **Fewer POVs, deeper wells.** Every added viewpoint dilutes intimacy with all others. The test for a new POV: what breaks if this thread is told from outside? If the answer is "nothing," tell it from outside.
- **Rotation is a tension instrument.** The cut-away is a cliffhanger's cousin: leave thread A at maximum appetite, spend thread B deepening a different pressure, return when A's question has ripened. Mechanical A-B-C rotation by page count is the mark of a scaffold nobody removed.
- **Voices must survive with the labels removed.** Strip chapter headers: a fluent reader should still identify the narrator within a page by syntax, diction, and perception habits — not by who they are with.
- **Head-hopping is a contract breach, not a style crime.** Sliding into another mind mid-scene teaches readers that no mind is safe to invest in. One consciousness per scene, unless a deliberate omniscient contract is declared project-wide in `STYLE-GUIDE.md`.
- **POV threads must collide.** Threads that never share scenes, objects, or consequences are separate novellas wearing a trenchcoat. Schedule convergences; track them in `indexes/plotlines.json`.
- **Not every narrator deserves the same distance.** A close thread can sit deep in one narrator's skull and hover wider over another; variety of distance across POVs is legitimate instrumentation when deliberate.

## Gotchas

- **Head-hopping drift** -> mid-scene slips into a second character's thoughts in third-limited -> breaks the POV contract invisibly; scan each scene for sentences only another mind could know, and re-anchor to the scene's single owner.
- **Sameness of voice** -> five narrators who all deliver the same aphoristic cadence -> readers rely on headers; rebuild voice fingerprints in `STYLE-GUIDE.md` and differentiate via what each narrator notices and refuses to say (`$voice-differentiation`).
- **Dead thread walking** -> a POV that hasn't advanced its own arc in 80 pages but still consumes rotation slots -> cut it to occasional, merge it into another thread, or promote its material to a non-POV character.
- **Telepathic ensemble** -> POV B references events from POV A's chapters nobody could have reported -> check `indexes/knowledge.json` for a missing transfer scene; add the messenger, letter, or confrontation that carries the information.
- **Convergence mush** -> all threads collide in one climax chapter that must service eight storylines -> stage convergences across the final act instead; each collision should resolve one thread's pressure, not all at once.
- **Simultaneity contradictions** -> POV A's chapter shows rain during the meeting; POV B's retelling of the same meeting shows sun -> reconcile shared scenes against `indexes/timeline.json` and `indexes/events.json` immediately; shared events need a canonical event record.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/validate-project.py <project-dir>
  ```
  Zero knowledge leaks between POVs, zero simultaneity contradictions, chapter `pov` fields consistent with the rotation plan.
- **Manual fallback checklist:**
  - Every POV passes the earns-its-camera test; merges/demotions documented.
  - Rotation plan exists with intent rationale; no chapter slots in without a reason.
  - Handoffs: outgoing hooks, incoming moorings, rhythm contrast at every switch.
  - Voice test passed: narrators identifiable without headers.
  - Every thread's own arc advanced in the last three of its chapters; convergence points scheduled and tracked.

## Resources

- Read [references/rotation-patterns.md](references/rotation-patterns.md) when choosing a rotation scheme for a specific cast size, repairing a mid-draft rotation that stopped working, or planning convergence staging for 4+ threads.

## Related skills

- `$character-pov-reliability`: Owns psychic distance, narrator bias, and unreliability within a single viewpoint.
- `$voice-differentiation`: Owns the speech and thought fingerprints that keep narrators distinct.
- `$knowledge-state-tracking`: Owns the per-character knowledge walls multi-POV must never breach.
- `$timeline-chronology`: Owns simultaneous-track timing and elapsed-time consistency.
- `$multi-strand-plotting`: Owns the plotline braiding that POV threads usually carry.
- `$change-impact-analysis`: Guards downstream chapters when adding, removing, or reordering POV threads.
