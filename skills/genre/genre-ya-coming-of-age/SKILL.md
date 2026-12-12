---
name: genre-ya-coming-of-age
description: >
  Directs young adult and coming-of-age fiction: the threshold between childhood and
  adulthood, adolescent consciousness rendered from inside (not down to), firsts
  (love, loss, responsibility, defiance), adult-world friction, and the
  Bildungsroman's transformation spine. Use when the protagonist's age, voice, and
  threshold experience drive the novel — YA, middle-grade-adjacent coming-of-age,
  campus novels, or adult literary coming-of-age. Not for romance-as-spine (use
  genre-romance), or adult protagonists merely remembering youth (use
  genre-literary-fiction).
---

# Young Adult & Coming-of-Age

Owns the threshold story: a person becoming themselves against the world that made them. The genre's craft contract is double — consciousness fidelity (the adolescent mind rendered from inside: its intensity, its shame economy, its limited power) and transformation honesty (change bought through experience, not announced by narration). Whether YA commercial or adult literary, the young person is the protagonist of their own life, never a lesson.

## When to use

- Designing coming-of-age arcs: the summer that changed everything, first love and first loss, defiance of family/authority, the leaving (town, childhood, faith) (`creation`, `development`).
- Calibrating adolescent voice and consciousness for the target readership (`execution`, `modification`).
- Auditing drafts where teens sound like adults in costume, adults are cardboard, or the transformation is asserted (`analysis`, `audit`).

**When not to use:** Hand off love-story spines to `$genre-romance`, parent-child relationship mechanics to `$relationship-architecture`, and voice fingerprinting to `$voice-differentiation`.

## Inputs and project memory

- **Read first:** `PROJECT.md`/`CREATIVE-BRIEF.md` (readership: YA / adult literary), the protagonist's record (age, voice fingerprint, developmental stage), `indexes/relationships.json` (family, friends, first loves), `world/society/` (school, community, era), `indexes/setups.json` (planted thresholds).
- **Write / update:** the protagonist's developmental deltas (what experience changed); relationship records (the re-parenting that happens — friends, mentors); prose under approved execution.

## Workflow

1. **Fix the threshold and its price.** Name what the protagonist crosses from and to (childhood's protection → self-responsibility; belief → doubt; town → world), and what the crossing costs (a friendship, an innocence, a home). The threshold defines the book's question.
2. **Render consciousness from inside.** Adolescent perception is intense, self-conscious, present-tense in feeling: friendships are polities, slights are cosmologies, adults are weather systems. Inside voice, not adult voice looking back (unless the frame is retrospective — then manage then/now per `$character-pov-reliability`).
3. **Give the protagonist real, limited agency.** Young people act with constrained power: they cannot sign, drive, vote, or leave — but they watch, scheme, defy, and choose within the cage. The best beats convert constraint into agency (the lie, the test, the small sabotage); adults who solve everything are the genre's cardinal sin.
4. **Build the adult world as neither cartoon nor altar.** Parents, teachers, and authorities must be recognisably human — wrong in believable ways, right in uncomfortable ones. The coming-of-age arc includes re-seeing the adults: their limits, their own unlived thresholds.
5. **Stage the firsts with weight.** First love, first betrayal, first death, first moral choice: each first is a setup-and-payoff event with permanent character deltas. Render them specific to this person (their shame economy, their bravado) — route psychology to `$human-emotional-realism`.
6. **Let the peer world be politics.** The friend group is a state: alliances, status, exile. Track it like a court (`$group-dynamics-triangles`); betrayals here cut deepest because power is total and escape is impossible.
7. **Earn the transformation in scenes.** The person at the end must be demonstrably changed by accumulated experience — not by a revelation, a speech, or an adult's summary. Chart the delta: what they believed, what happened, what they believe now; every step of the delta needs its scene.
8. **Calibrate voice to readership honestly.** YA: intensity and immediacy, vocabulary honest to the narrator, no condescension. Adult literary coming-of-age: retrospective framing allowed, irony permitted. Record the choice; audit for drift (the teen philosophising like the author is the classic break).

## Craft principles and decision rules

- **The protagonist is the authority on their own life.** Adults may matter, but the young person's choices drive; rescue narratives forfeit the genre.
- **Intensity is honest, not histrionic.** Adolescent feeling is genuinely large; render it true without mocking it (the eye-roll from the narrator's older self is a register decision, made consciously or not at all).
- **Shame is the adolescent's currency.** More than fear or desire, shame organises teen behaviour: what must never be seen, whom to be seen with. Track each character's shame economy; plot turns on its breaches.
- **Transformation is bought, not told.** No summary can perform growing up; the delta needs its scenes. The audit question: could this change have happened without the story?
- **Adults are people.** The reveal that parents/teachers have their own unlived lives is itself a threshold beat; stage it.
- **Nostalgia is a frame choice.** Retrospective narration adds irony and loss (adult voice) but distances immediacy; choose per readership and hold the frame.

## Gotchas

- **Adult-in-costume voice** -> the teen narrating like a memoirist mid-scene -> re-voice to in-the-moment consciousness; route to `$voice-differentiation`; check register drift at chapter bounds.
- **Cardboard adults** -> parents as obstacles/angels only -> give adults their own interests, limits, and warmth; stage the re-seeing.
- **Adult rescue** -> teachers/parents solve the act's problem -> convert to protagonist agency (with the adult's help refused, missed, or paid for).
- **Asserted transformation** -> the epilogue announces growth -> chart the delta; every step needs its earning scene; cut summary growth.
- **Peer world as backdrop** -> friends without politics -> track the group's alliances/status; route to `$group-dynamics-triangles`.
- **Firsts without weight** -> first love/death as plot checkpoints -> render each first as a character-delta event with setup and permanent cost.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Developmental deltas tracked; relationship records synced; voice contract consistent.
- **Manual:** threshold and its price named; consciousness rendered from inside; protagonist agency real within limits; adults human; firsts carry permanent deltas; peer politics tracked; transformation scene-earned; readership voice calibrated without condescension.

## Related skills

- `$voice-differentiation`: Owns the adolescent voice fingerprint.
- `$human-emotional-realism`: Owns shame, intensity, and first-time psychology.
- `$group-dynamics-triangles`: Owns the peer-world politics.
- `$relationship-architecture`: Owns family and mentorship records.
- `$character-pov-reliability`: Owns retrospective-frame management.
- `$genre-romance`: Owns love-story spines within YA.
