---
name: genre-science-fiction
description: >
  Directs science fiction: hard SF, space opera, speculative technology, near-future,
  cyberpunk, and first-contact storytelling — where a speculative premise and its
  consequences drive plot, character, and theme. Use when the story turns on
  technology, science, futures, or alien difference, and when auditing for
  consequence discipline and premise integrity. Not for designing the underlying
  magic/tech rule systems (use fictional-systems-rules), dystopian societies as
  subject (use genre-dystopian-post-apocalyptic), or fantasy (use genre-fantasy).
---

# Science Fiction

Owns the literature of the speculative "if": if this technology existed, if this science were true, if we met them — then what? SF's craft contract is consequence discipline: a premise honoured through its second and third-order effects on society, psychology, and plot. Whether the science is rigorous (hard SF) or operatic (space opera), the rules must be consistent and the consequences must be paid.

## When to use

- Designing SF novels in any register: hard SF, space opera, near-future, cyberpunk, first contact, time manipulation (`creation`, `development`).
- Auditing drafts for premise discipline: forgotten consequences, convenience tech, tonal drift between rigor and opera (`analysis`, `audit`).
- Integrating speculative systems into prose without infodump (`execution` — with `$world-consistency-integration`).

**When not to use:** Hand off the underlying system's rule design to `$fictional-systems-rules`, societal-dystopia craft to `$genre-dystopian-post-apocalyptic`, and empirical research of real science to `$domain-research-protocol`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `world/rules/` (the speculative systems' canon), `world/` society/politics records (consequences already established), `indexes/characters.json`, `research/` (real-science findings, tier-tagged), `CANON.md`.
- **Write / update:** rules canon for every system (capabilities, limits, costs); consequence records in `world/society|politics/`; setups for planted tech; prose under approved execution.

## Workflow

1. **State the premise as an "if...then" contract.** Name the speculative change and its immediate consequence. Then trace second-order effects (economy, law, family, language, war) and third-order (psychology, art, religion). The premise is a stone in a pond — the genre's material is the rings.
2. **Classify the register and set the rigor dial.** Hard SF (extrapolation defended, numbers plausible), near-future (one or two changes from now), space opera (myth logic, rigor in service of momentum), cyberpunk (high tech, low life, corporate weather). The dial may differ per system but must be declared and consistent.
3. **Honour the limits.** Every capability needs its constraint (FTL costs delta-v and years; uplift intelligence has maintenance bills; immortality has its exclusion). Limits create plot: scarcity, race conditions, desperation. Audit for convenience drift — tech that does whatever the scene needs.
4. **Pay the societal consequences.** If cheap energy exists, geopolitics changed; if minds upload, inheritance law changed. The commonest SF failure is a dazzling premise in an unchanged world. Trace consequences into `world/` records and let characters live inside them.
5. **Ground the alien (or the future human) in real difference.** Difference must be structural (biology, timescale, sensory world, value system), not costume (forehead ridges + human courtship). Derive behaviour from the difference's logic.
6. **Serve the human story.** SF's subject is people under changed conditions: the astronaut's marriage, the clone's legal personhood, the translator's loyalty at first contact. The speculation is the lens, not the subject; verify each act turn turns on character, not on tech convenience.
7. **Explain through use.** Technology lands in prose via operation, cost, and failure — not via lecture. Route integration craft to `$world-consistency-integration`; log system facts to rules canon as they appear.

## Craft principles and decision rules

- **The premise is a debt.** Every capability introduced borrows against consequences the story must eventually pay. Track the debt; audit for unpaid rings (tech that changed nothing).
- **Limits are the plot.** What the tech *cannot* do generates the story's pressure; unlimited tools end stories before they start.
- **One magic word per box.** In hard registers, a hand-wave must be declared as a deliberate stage door (recorded in CANON), not smuggled per scene.
- **Difference deserves derivation.** Aliens and AIs act from their structure; when they act like humans in costumes, the story's speculation has collapsed into metaphor with paint.
- **Scale discipline.** Choose the story's human scale (a crew, a family, a station) and keep the cosmic stakes reaching down into it; galaxy-spanning plots must still turn on someone's choice at a console.
- **Research is a floor, not a ceiling.** Real science sets plausibility's floor; the speculation builds above it — but never below what known facts forbid without declared departure.

## Gotchas

- **Convenience tech** -> capabilities appearing when needed, absent when inconvenient -> write the limits into rules canon; audit each scene's tech use against them.
- **The unchanged world** -> dazzling premise, identical society -> run the consequence trace (2nd/3rd order); populate `world/` with the rings.
- **Infodump opening** -> chapter one as a physics lecture -> open in operation and cost; explanation through use; route craft to `$world-consistency-integration`.
- **Costume aliens** -> difference as makeup -> derive behaviour from structural difference; test: could this scene's alien logic be predicted from their biology/values?
- **Rigor drift** -> hard-SFI precision in act one, opera physics by act three -> declare the dial per system; audit tone at act boundaries.
- **Scale whiplash** -> galaxy stakes resolved by one person's lucky console -> pre-place the human pivot; make the choice's authority believable (authority, access, standing).

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Systems canon consistent; no unlogged rule changes; research links resolve.
- **Manual:** premise stated as if/then with traced 2nd/3rd-order effects in world records; limits declared and honoured; no convenience tech; aliens/AIs derived from structure; act turns turn on character choice; explanation through use only.

## Related skills

- `$fictional-systems-rules`: Owns the speculative systems' rule architecture.
- `$world-consistency-integration`: Owns weaving tech into prose without infodump.
- `$genre-dystopian-post-apocalyptic`: Owns societal-collapse and surveillance registers.
- `$domain-research-protocol`: Owns real-science verification.
- `$reader-experience-diagnostics`: Owns checking comprehension of the speculative load.
- `$world-society-culture`: Owns the changed society's texture.
