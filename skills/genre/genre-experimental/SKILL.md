---
name: genre-experimental
description: >
  Directs experimental and avant-garde fiction: formal constraint as meaning,
  anti-plot structures, conceptual forms (a novel as list, footnotes, game,
  instruction set), typographic play, and radical voice experiments — always serving
  a discoverable artistic purpose. Use when the user wants form itself to carry the
  novel's meaning, when planning constraint-based work, or when auditing that
  experiments remain legible as design rather than noise. Not for nonlinear but
  conventional-scene narratives (use nonlinear-experimental-structure), or ordinary
  literary registers (use genre-literary-fiction).
---

# Experimental Fiction

Owns the radical contract: fiction where form is the argument. The experimental novel makes the reader's experience of the text part of the text's meaning — a novel as taxonomy, as game, as erasure, as footnote war — and its craft is paradoxically the strictest: experiments succeed through precision of rules, honesty of purpose, and the reader's negotiated orientation. Constraint without meaning is gimmick; meaning without constraint is mess.

## When to use

- Designing experimental structures: conceptual forms, constraint systems (lipograms, Oulipo-style procedures), typographic/pagination play, radical narrators (`creation`, `development`).
- Auditing experiments: does the form serve the meaning, are the rules consistent, can a willing reader find the contract (`analysis`, `audit`).
- Calibrating how much orientation the reader receives and where (`development`).

**When not to use:** Hand off nonlinear scene arrangement within recognizable scenes to `$nonlinear-experimental-structure`, voice craft to `$voice-differentiation`/`$interiority-free-indirect`, and framing devices to `$narrative-framing-intertext`.

## Inputs and project memory

- **Read first:** `PROJECT.md`/`CREATIVE-BRIEF.md` (the experiment's declared purpose), `STYLE-GUIDE.md` (constraint rules as canon), `outlines/structure-notes.md` (form's blueprint), `indexes/setups.json` (planted patterns), `CANON.md`.
- **Write / update:** the constraint constitution in `STYLE-GUIDE.md` (rules, exceptions policy); structure blueprints; setups for planted patterns; prose under approved execution.

## Workflow

1. **State the experiment's purpose in one sentence.** What does the form make the reader *feel or understand* that conventional form cannot? ("Reading as accumulating grief"; "the archive's violence against lives.") If no sentence exists, the project has a style, not yet an experiment — develop the purpose first.
2. **Write the constraint constitution.** The rules are the novel's spine: what the form permits, forbids, and never breaks; how exceptions work (declared, logged, rare). Oulipo discipline: constraint generates, not limits. Record in `STYLE-GUIDE.md` — audits hold every chapter to it.
3. **Design the reader's contract and orientation.** Experimental does not mean cruel: decide what the reader is told up front (a preface, a key, a title that teaches), what they must decode, and where confusion is designed vs accidental. The contract is set early; retroactive demands are failures.
4. **Build the form's machinery.** Every conceptual form needs engineering: the list-novel's taxonomy logic, the footnote-novel's two-channel narrative, the erasure's source text ethics, the game's state machine. Blueprint the machinery in structure notes before drafting; verify each unit performs its formal function.
5. **Let content and form argue productively.** The form should press against the content (a bureaucratic form telling a love story; footnotes engulfing the text as colonial archives engulf lives). The friction is the meaning; harmony reads as decoration.
6. **Budget legibility.** Radical form still needs rhythm: unit length, pattern recognition, periodic payoffs (the pattern's third instance, the rule's one sanctioned break). Chart where the reader breathes; unbroken difficulty is not depth.
7. **Audit for drift and gimmick.** Does the experiment hold across the whole (or does it revert to conventional scenes when tired)? Does any device exist without formal purpose? Does the purpose sentence still describe the book? Route repairs through `$change-impact-analysis` if structure moves.

## Craft principles and decision rules

- **Constraint generates.** The best experiments derive their invention from the rule's pressure; if the rule never forces surprising choices, it is not working — tighten it.
- **Purpose outranks novelty.** The form exists for the one sentence of purpose; any device not serving it is cut regardless of cleverness.
- **The reader is a collaborator, not a victim.** Design orientation (keys, patterns, titles, white space) as deliberately as difficulty; the contract must be findable by a willing reader.
- **Machinery before prose.** Conceptual forms are engineered objects; blueprint the mechanism, then write. Improvised experiments collapse midway.
- **Friction is the meaning.** Form and content should grind productively; pure harmony is décor, pure noise is abandonment.
- **Exceptions are canon events.** A sanctioned rule-break (the one italicised chapter, the missing page) is a planted, logged, purposeful act — never drift.
- **Anti-plot is still pressure.** Works without conventional plot need an alternative engine (accumulation, obsession, taxonomy, entropy); name the engine and drive it.

## Gotchas

- **Gimmick drift** -> the experiment as costume over conventional writing -> test each unit: does the form change what the content means? If not, re-derive.
- **The forgotten constitution** -> rules drifting chapter by chapter -> audit against the STYLE-GUIDE constitution; log or revert violations.
- **Reader cruelty** -> disorientation with no contract or orientation -> design the on-ramp (title, key, early pattern); verify a naive reader can enter.
- **Mid-novel reversion** -> experiments abandoning form under fatigue -> check the blueprint at act boundaries; either re-commit or consciously evolve the form (logged).
- **Purpose rot** -> the project no longer matches its purpose sentence -> re-state the purpose with the user; prune or rebuild devices against it.
- **Engine-less anti-plot** -> accumulation without pressure -> name the alternative engine and chart its escalation.

## Verification

- **Automated:**
  ```bash
  python3 scripts/reference-check.py <project-dir>
  ```
  Constitution, blueprints, and setups linked; exception log current.
- **Manual:** purpose sentence exists and still describes the work; constitution written and honoured (exceptions logged); reader contract designed and findable; machinery blueprinted; form-content friction productive; legibility budget charted; no device without purpose.

## Resources

- Read `references/experimental-formats-playbook.md` for annotated/footnote novels, documentary collage, Oulipian constraints, ergodic/hypertext digital layouts, and polyphonic forms.

## Related skills

- `$nonlinear-experimental-structure`: Owns nonlinear arrangement of conventional scenes.
- `$narrative-framing-intertext`: Owns documents, frames, and found-text devices.
- `$voice-differentiation` / `$interiority-free-indirect`: Own radical voice craft.
- `$change-impact-analysis`: Owns the impact trace when structure moves.
- `$reader-experience-diagnostics`: Owns verifying orientation and contract.
- `$genre-literary-fiction`: Owns the conventional-literary baseline experiments depart from.
