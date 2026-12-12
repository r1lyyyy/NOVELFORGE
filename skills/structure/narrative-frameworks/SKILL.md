---
name: narrative-frameworks
description: >
  Applies optional narrative frameworks — three-act, five-act, hero's journey,
  seven-point, Freytag's pyramid, Kishotenketsu, episodic, circular, and in-medias-res
  openings — as diagnostic lenses a user can adopt or discard, never as mandatory
  templates. Use when planning story beats against a chosen model, diagnosing a
  shapeless or sagging draft, or when a user asks which structure fits their story.
  Not for nonlinear, fragmented, frame, or experimental forms (use
  nonlinear-experimental-structure), moment-to-moment pacing and tension curves
  (use pacing-and-tension), or plotline and cause-and-effect architecture (use
  plot-architecture).
---

# Narrative Frameworks

Owns the optional structural scaffolds of novel craft — three-act, five-act, hero's journey, seven-point, Freytag, Kishōtenketsu, episodic, circular, in-medias-res — and the discipline of using them as questions to ask a story rather than moulds to force it into. The user's creative intent outranks every framework in this skill.

## When to use

- When a user asks for a three-act plan, a hero's-journey outline, seven-point beats, or any named structural model (`creation`, `development`).
- When diagnosing a draft that feels shapeless, sagging, or anticlimactic by testing it against one or more frameworks as diagnostic lenses (`analysis`, `audit`).
- When a user wants to know what these frameworks actually are — and what they cost — before choosing one (`analysis`, `collaborative`).

**When not to use:** Hand off nonlinear timelines, frame narratives, fragmented or epistolary forms to `$nonlinear-experimental-structure`, chapter- and scene-level rhythm, momentum, and tension curves to `$pacing-and-tension`, and plotline invention, escalation logic, and cause-and-effect chains to `$plot-architecture`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `CANON.md`, `outlines/`, `plotlines/plot-*.md` + `indexes/plotlines.json`, `indexes/timeline.json`, and any existing `STORY-BIBLE.md` structure notes.
- **Write / update:** a chosen framework goes into `outlines/structure-notes.md` (or `STORY-BIBLE.md` structure section) tagged with the model used and which beats are canon; mark all framework suggestions not yet user-approved as `canon_status: "proposed"` — a framework is a planning aid, not canon, until the user adopts it.
- **Read-only during `analysis`/`audit`:** never reshape outlines or plotlines to fit a framework without explicit user instruction.

## Workflow

1. **Identify what the user actually asked for.** A named framework request ("outline it in three acts") is a director-mode instruction: deliver that model. An open request ("does this structure work?") means diagnose first, propose second — never retrofit a model uninvited.
2. **Interrogate the story before the model.** Extract the promise the premise makes, the central conflict, the protagonist's desire vs need, and the intended ending gravity. A framework that contradicts these is the wrong framework, however fashionable.
3. **Select candidate frameworks** (see the comparison table below) and state plainly what each would emphasise and sacrifice for *this* story. Hybridisation is legitimate: a Kishōtenketsu interior with a three-act external spine is a real shape, not a cheat.
4. **Map the chosen framework to concrete story beats** in the user's own material — named characters, real events, actual secrets — not generic beat labels. Every beat mapping must cite or propose specific project content.
5. **Flag the pressure points.** For each mapped beat, note where the story resists the framework (a midpoint that would require coincidence, a pinch point that would need a character to act against established motive). Resistance is data: either the framework flexes or it is the wrong fit.
6. **Record the decision.** Write the adopted (or explicitly rejected) framework choice, with rationale, to `outlines/structure-notes.md`; log any consequential canon-adjacent beat changes in `revisions/change-log.md` via `$change-impact-analysis`.

## Craft principles and decision rules

### Framework comparison — what each model is actually for

| Framework | Engine | Best fit | Known failure mode |
|-----------|--------|----------|--------------------|
| Three-act | Escalating problem → crisis → resolution | Commercial fiction, clear external conflict | Sagging act two; formula feel |
| Five-act | Rising action with a midpoint reversal | Tragedy, political and social novels | Beat padding; visible scaffolding |
| Hero's journey | Departure → initiation → return with transformation | Threshold-crossing quests, Bildungsroman | Mythic pomposity; forced "call" beats on unwilling stories |
| Seven-point | Hook → pinch points → midpoint shift → climax from resolution backwards | Plot-forward genre fiction | Mechanical symmetry; loses the model's ending-first design intent |
| Freytag | Exposition → climax at centre → falling catastrophe | Classic tragedy audits | Assumes single climax; poor for braided plots |
| Kishōtenketsu | ki-shō-ten-ketsu: develop → twist (not conflict) → reconcile | Quiet, observational, literary work | Western readers may read it as "nothing happening"; wrong tool for high-conflict genres |
| Episodic | Self-contained units linked by character/theme | Picaresque, serials, connected story collections | Accumulation without escalation; ending feels optional |
| Circular | Ending rhymes with or returns to the opening | Literary frames, elegiac novels | Feels contrived if the return is only literal |
| In-medias-res | Open inside crisis, backfill via scenes | Thrillers, war fiction, voice-driven literary | Confusing cold opens; exposition dumps in flashback |

### Decision rules

- **Frameworks are diagnostics, not laws.** If the user's story works and merely fails a beat sheet, the story wins. Say so explicitly.
- **Never let a framework invent plot.** A "pinch point" the story has no organic material for is a signal to change frameworks or drop the beat — not a mandate to fabricate a coincidence.
- **Ending gravity overrides models.** Ask first whether the ending is restorative, ironic, bleak, ambiguous, or open (`$climaxes-and-resolutions` owns this); the framework must serve that destination.
- **Genre asks, it does not command.** Genre readers bring structural expectations (`$genre-*` skills own those), but a story that deliberately subverts them is legitimate; mark the subversion as intentional in project notes so auditors do not "fix" it.
- **Kishōtenketsu and conflict-light stories are not defective.** Do not diagnose a quiet novel as "lacking structure" because it lacks act breaks; assess whether its own engine (development, twist, reconciliation) lands.

## Gotchas

- **Formula retrofit** -> squeezing an existing organic draft into save-the-cat beats until every scene becomes a labelled function -> kills voice and surprise; use frameworks to describe what works, and only reshape what the user agrees is broken.
- **The sagging-middle misdiagnosis** -> treating act-two drift as a beat-ordering problem when the real cause is a passive protagonist or absent antagonist pressure -> re-run the diagnosis through `$plot-architecture` before reshuffling structure.
- **Journey inflation** -> mapping hero's-journey vocabulary (threshold, mentor, abyss) onto a domestic or literary novel until the prose starts gesturing at myth -> keep framework language out of the manuscript entirely; it lives in outlines only.
- **Midpoint as coincidence** -> inserting a "false victory" that requires the antagonist to make an unmotivated error -> check against `$narrative-events-consequences` and motive canon; a framework beat never licenses unmotivated behaviour.
- **Circular literalism** -> ending by physically repeating the opening scene with no thematic delta -> the return must carry changed meaning (the place is the same, the person is not), or it reads as a loop bug.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Confirm the structure note exists, is linked from project records, and marks adopted beats with canon status; confirm no outline edits occurred during pure `analysis` runs.
- **Manual fallback checklist:**
  - The framework named and its rationale recorded in `outlines/structure-notes.md` (or the user declined one, explicitly).
  - Every mapped beat cites real project material; no beat exists only because the model requires it.
  - Pressure points where story resists framework are documented, not papered over.
  - No framework vocabulary leaked into manuscript prose.

## Resources

- Read [references/framework-beat-maps.md](references/framework-beat-maps.md) when mapping a specific model to beats, choosing between candidate frameworks for a premise, or auditing a draft against two competing models.

## Related skills

- `$nonlinear-experimental-structure`: Owns nonlinear, frame, fragmented, epistolary, and experimental forms.
- `$pacing-and-tension`: Owns chapter/scene rhythm, momentum, and tension curves within any framework.
- `$plot-architecture`: Owns plotline creation, escalation logic, and cause-and-effect chains the framework organises.
- `$climaxes-and-resolutions`: Owns climax construction and ending gravity that frameworks must serve.
- `$change-impact-analysis`: Guards downstream material when an adopted framework reorders planned beats.
