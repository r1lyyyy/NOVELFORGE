# Structural Diagnosis Manual

## Contents

- The architecture map (what to build before diagnosing)
- Finding catalogue: symptom → cause → repairs
- Invasiveness ladder
- Seam-writing protocol
- Subplot triage
- Third-act rebuild procedure

## The architecture map

Before any diagnosis, assemble (from chapter records + indexes, or by reading):

| Chapter | POV | Plotlines active | Promises made | Promises paid | Word count | Time span | Function |
|---|---|---|---|---|---|---|---|

Plus a one-line "function" per chapter ("delivers the alibi", "breaks the alliance", "delays"). Chapters with no function are candidates; chapters whose function duplicates a neighbour are merge candidates. This map is the diagnosis's evidence base — every finding must cite it.

## Finding catalogue

**F1 — Passive protagonist.** *Symptom:* events happen to them; they react for whole acts. *Verify:* list their self-initiated actions per act; <1 per act is diagnosis confirmed. *Root cause:* no concrete want, or want without cost for pursuing it. *Repairs (ranked):* (a) sharpen want + add refusal cost in existing scenes; (b) convert two reactive chapters into pursuit chapters; (c) replace the protagonist (last resort, user decision).

**F2 — Dead middle.** *Symptom:* chapters 8–20 have no pressure growth. *Verify:* the map's promise columns go quiet. *Root cause:* promises from act one forgotten; antagonist offstage. *Repairs:* (a) escalate one forgotten promise per movement; (b) give the antagonist visible progress offstage; (c) midpoint reframe (new information re-prices the goal). Route curve work to `$pacing-and-tension`.

**F3 — Unearned climax.** *Symptom:* resolution arrives via coincidence, rescue, or villain error. *Root cause:* the protagonist's agency and the story's plants were insufficient. *Repairs:* (a) plant 2 crumbs earlier (setups ledger); (b) give the protagonist a costly choice that produces the resolution; (c) rebuild the climax sequence (`$climaxes-and-resolutions` owns design).

**F4 — Competing subplots.** *Symptom:* two threads alternate as "the real story"; reader investment splits. *Repairs (ranked):* (a) demote one to texture (single scenes, no arc); (b) merge (the threads share a antagonist/asset/climax); (c) cut one with orphan audit — rehome its contributions (clues, relationships, payoffs) to the survivor.

**F5 — Broken third act.** *Symptom:* the act opens without the pieces its climax needs (allies unreconciled, information undelivered, stakes abstract). *Rebuild procedure:* see below.

**F6 — Theme announced, never earned.** *Symptom:* narration/characters state the theme; scenes don't produce it. *Repairs:* (a) cut announcements; (b) convert each announcement into an earning scene (event that makes the theme arise); (c) route motif work to `$imagery-metaphor-symbolism`.

**F7 — Promise bankruptcy.** *Symptom:* setups ledger shows planted items never paid, or payoffs never planted. *Repairs:* pay (add payoff scenes), plant (add setups), or formally withdraw (user decision, log as abandoned). Never leave silent.

**F8 — Structural contract violation.** *Symptom:* the draft betrays the declared premise/audience contract (the quiet literary novel grew a shootout; the mystery withheld its fair clues). *Repairs:* re-align to contract, or get the user to consciously amend the contract (record in `PROJECT.md`).

## Invasiveness ladder

Rank every proposed repair; present lowest first:

1. **In-scene repair** — sharpen want, plant a crumb, add a cost. No structure moves.
2. **Local re-scene** — rewrite one scene's outcome/approach.
3. **Insert/delete scenes** — connective tissue changes; order intact.
4. **Reorder chapters** — sequence changes; seams reopen.
5. **Merge/demote/cut subplot** — load-bearing rehoming required.
6. **Rebuild an act** — multiple chapters reconceived.
7. **Change the ending** — the destination itself moves; everything upstream re-audits.

Rule: never jump two rungs without explicit user instruction. A user asking "fix the ending" has authorised at most rungs 1–5 in service of the ending, not a new ending.

## Seam-writing protocol

After any reorder/move/cut, every joint gets:

1. **Entrance audit:** does the chapter still make sense knowing what now precedes it? (References, mood, knowledge.)
2. **Knowledge check:** characters' knowledge states at the new position (`indexes/knowledge.json`); fix transfers.
3. **Callback sweep:** every callback/setup crossing the seam still points at existing material.
4. **Connective tissue:** write the 1–3 sentences (or a new bridge scene) that carry time, place, and state across the seam — measured, not repeated exposition.
5. **Reread the seam block** (chapter before + after) as a reader before signing off.

## Subplot triage

For each subplot, score: spine contribution (does it change the main plot?), character work (does it develop a principal?), theme (does it carry the question?), and reader affection (evidence: does the reader-side audit show engagement?). Then:

- **4 high scores:** promote or expand — it's under-served.
- **2–3:** integrate — braid its next beat into a main-line scene instead of owning chapters.
- **0–1 with one asset:** rehome the asset (clue, relationship, reversal) and cut.
- **0–1 with no asset:** cut; archive; log.

## Third-act rebuild procedure

1. **Lock the destination:** from `$climaxes-and-resolutions` — what must be true in the final state? What promises *must* be paid?
2. **Inventory the act's raw material:** existing chapters, what they deliver, what they assume.
3. **Reverse-design the runway:** from the climax backwards, list what must be in place (information delivered, relationships at what temperature, assets positioned, stakes concretised) and by which chapter.
4. **Map existing material onto the runway;** identify gaps and misplacements.
5. **Choose repairs per gap** (invasiveness ladder); sequence: plants → repositions → rewrites → new scenes.
6. **Execute with impact analysis** (`$change-impact-analysis`); seam-write every joint.
7. **Verify:** promise ledger pays; knowledge states align; the destination lands. Deliver the change report.
