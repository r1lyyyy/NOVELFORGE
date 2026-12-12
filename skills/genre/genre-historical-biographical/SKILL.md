---
name: genre-historical-biographical
description: >
  Directs historical fiction and biographical fiction: period immersion through
  material culture and consciousness, real events and real figures dramatised with
  documented fact kept distinct from invention, and the past rendered on its own
  terms rather than in modern costume. Use when writing in or about a documented
  period, dramatising real historical figures, or auditing anachronism and
  fact-vs-invention discipline. Not for researching the period's facts (use
  historical-period-accuracy and domain-research-protocol), fantasy pasts (use
  genre-fantasy), or war-fiction combat craft (use genre-political-war).
---

# Historical & Biographical Fiction

Owns the art of the documented past: worlds built from evidence, voices that belong to their century, and real lives dramatised without betrayal. The genre's contract is double fidelity — to the period's material and mental world, and to the recorded record where the record exists. Its central discipline is provenance: every significant fact is known, inferred, or invented, and the story knows which is which even when the reader never sees the seams.

## When to use

- Designing historical novels in any period, and biographical fiction dramatising real figures (`creation`, `development`).
- Auditing drafts for anachronism (objects, idiom, attitudes), costume-deep period, or silent distortion of the record (`analysis`, `audit`).
- Integrating documented events with invented private lives (`development`, `execution`).

**When not to use:** Hand off factual research itself to `$historical-period-accuracy` + `$domain-research-protocol` (this skill consumes their findings), invented secondary worlds to `$genre-fantasy`, and war's tactical register to `$genre-political-war`.

## Inputs and project memory

- **Read first:** `PROJECT.md`, `research/` (tier-tagged findings from the research skills), `world/history/` (the period canon: events, figures, material culture), `world/society/` (period social texture), `indexes/characters.json` (real vs fictional persons), `CANON.md` (documented-fact anchors).
- **Write / update:** canon entries for documented facts used; provenance notes (known/inferred/invented) on significant story facts; real-figure records with their documented vs dramatised aspects; prose under approved execution.

## Workflow

1. **Define the period contract.** Which years, whose perspective, how much documented record exists. Establish the fidelity policy with the user: strict (documented only), dramatised (invented interiority, recorded events honoured), or loose (history as backdrop). Record the policy — audits grade against it, not against perfection.
2. **Build the period from material culture up.** The past convinces through its ordinary furniture: money and its worth, food and its seasons, work and its tools, transport and its times, light and its expense. Populate `world/` from research findings; the extraordinary details of real daily life outperform any invented grandeur.
3. **Restore the period's consciousness.** People of the past believed their world differently — religion, hierarchy, honour, science, fatalism. Render minds inside their era's assumptions (including its bigotries where present, without endorsing them), and resist modernising attitudes for comfort. Free indirect discourse in period idiom is the strongest tool (`$interiority-free-indirect`).
4. **Manage real figures with provenance.** For each documented person: what the record establishes, what is inferred, what is invented. Dramatise the interior with restraint consistent with the record's shape; where the invention bends the known arc, flag it as deliberate departure. Living persons and their descendants raise ethical stakes — flag and defer to the user.
5. **Weave the documented and the invented.** Public events (battles, laws, coronations) are fixed stars; private lives move between them. Schedule the invented plot against the documented calendar (`$timeline-chronology`); the two must interlock so history feels causal, not scenic.
6. **Mind language and idiom.** Dialogue avoids both modern slang and phoney archaism: period-appropriate lexicon in transparent syntax. Route deep dialect/period speech to `$dialect-multilingual-speech`; verify idioms' dates via `$historical-period-accuracy`.
7. **Audit for anachronism and record-distortion.** Sweep objects, institutions, idioms, and attitudes against research; run `$historical-period-accuracy`'s anachronism matrix. Distortions of record are either flagged as deliberate departures (logged in CANON) or fixed.

## Craft principles and decision rules

- **Provenance is the genre's spine.** Known / inferred / invented — three tags maintained for significant facts. The discipline prevents both accidental distortion and the false confidence that reads as fake.
- **The period's ordinariness is its exoticism.** Readers travel through prices, chores, and table manners more than through battles; render daily life with the specificity of lived routine.
- **Period minds, not costume minds.** Characters reason within their era's available frameworks; a medieval peasant does not think in modern psychology's terms. The refusal to modernise is respect.
- **History is weather, not wallpaper.** Documented events should press on private lives (conscription, taxes, riots) so the past feels causal; scenic history (a ball, a coronation) must still cost someone something.
- **Dramatising real people is trusteeship.** The record bounds the invention; silence in the record is space, not licence to contradict what is known. Ethical sensitivity for living legacy is a real constraint — surface it, never bury it.
- **Research shows; lecture hides.** Findings enter through need and perception; the archive-dump chapter is the genre's classic failure (`$world-consistency-integration` owns delivery craft).

## Gotchas

- **Costume period** -> tricorn hats over modern minds -> run the consciousness audit: does anyone reason outside their era's frameworks? Deepen or flag.
- **Anachronism bleed** -> idioms, objects, institutions ahead of their date -> verify via `$historical-period-accuracy`; fix or log as deliberate.
- **Record betrayal** -> documented events/figures contradicted silently -> provenance check; contradictions become flagged deliberate departures or corrections.
- **The archive dump** -> research delivered as lecture -> route facts through need, conflict, and perception; compress with `$line-and-prose-edit`.
- **Modernising mercy** -> giving period characters modern values for comfort -> hold the period view where the record supports it; complexity may be added, not anachronistically replaced.
- **Timeline collision** -> invented plot contradicting the documented calendar -> interlock against `$timeline-chronology`; adjust.

## Verification

- **Automated:**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Documented-fact canon consistent; calendar interlock valid; research links resolve.
- **Manual:** fidelity policy recorded; provenance tags maintained; material culture specific; period consciousness held; real figures within record bounds (departures flagged); history causal not scenic; anachronism sweep clean.

## Related skills

- `$historical-period-accuracy` / `$domain-research-protocol`: Own the research this genre consumes.
- `$timeline-chronology`: Owns the documented calendar interlock.
- `$dialect-multilingual-speech`: Owns period idiom and speech rendering.
- `$interiority-free-indirect`: Owns period-consciousness interiority.
- `$world-consistency-integration`: Owns delivering research without infodump.
- `$canon-management`: Owns logging deliberate departures from record.
