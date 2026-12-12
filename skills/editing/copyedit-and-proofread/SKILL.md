---
name: copyedit-and-proofread
description: >
  Performs mechanical editing and proofreading: grammar, spelling, punctuation
  style, tense and POV consistency, name and spelling consistency across the
  manuscript, timeline/label hygiene, and final pre-submission error sweeps —
  without touching meaning, voice, or content decisions. Use when a manuscript needs
  a copyedit or final proofread, when names/tenses/punctuation styles have drifted,
  or as the last pass before delivery. Not for sentence craft (use line-and-prose-edit),
  story problems (use developmental-structural-edit), or AI-pattern tics (use
  anti-ai-pattern-revision).
---

# Copyedit & Proofread

Owns the mechanical layer: the pass where "good writing" is no longer the question — correctness, consistency, and cleanliness are. Copyediting enforces one internal system (tense, POV, punctuation style, hyphenation, capitalisation, names) across the whole manuscript; proofreading is the final zero-defect sweep on the delivery copy. Neither touches meaning, voice, or content — judgment calls discovered during this pass get flagged, not fixed.

## When to use

- When a manuscript needs a copyedit — after structural and line work are complete (`modification`).
- When names, spellings, tenses, or punctuation styles have drifted across chapters (`audit` → approved `modification`).
- As the final proofread before delivery or submission (`audit` → approved `modification`).

**When not to use:** Hand off sentence craft to `$line-and-prose-edit`, story architecture to `$developmental-structural-edit`, prose-pattern tics to `$anti-ai-pattern-revision`, and dialect/voice systems to `$dialect-multilingual-speech`/`$voice-differentiation` (this skill enforces their recorded conventions; it does not redesign them).

## Inputs and project memory

- **Read first:** `STYLE-GUIDE.md` (the mechanical conventions: tense, POV, punctuation style, number/abbreviation rules, the dialect glossary), `indexes/characters.json` (canonical name spellings), `indexes/timeline.json` and `indexes/locations.json` (label hygiene), and the full manuscript in chapters.
- **Write / update:** a style-sheet update in `STYLE-GUIDE.md` (decisions made during the pass — hyphenation choices, capitalisation rulings); the manuscript text under approved `modification`; a copyedit report in `revisions/notes-*.md`.
- **Never:** "fix" a voice fingerprint, dialect spelling, or deliberate stylistic choice recorded in the style guide — those are canon, not errors.

## Workflow

1. **Build the style sheet before touching text.** Extract from `STYLE-GUIDE.md` and the manuscript's own dominant practice: tense per thread, POV per chapter, dialogue punctuation system, dash/ellipsis conventions, number style, capitalisation (terms of art, invented titles), hyphenation list, and the character/location name canon. Ambiguities get decided once, recorded, then applied everywhere — consistency outranks any single "correct" choice.
2. **Run the mechanical error sweep.** Per chapter: grammar errors, misspellings (including name misspellings against the canon), doubled words, agreement errors, punctuation faults. Fix mechanically; flag anything where the "error" might be voice (contractions in formal narration, fragments in a fragmenting mind).
3. **Run the consistency passes, in order:** (a) *Tense* — verify per-chapter tense matches the plan; flag flashback/present-tense insertions that lack signalling. (b) *POV* — verify each chapter's POV matches the rotation record; flag head-hops (report, don't silently rewrite — routing belongs to `$multi-pov-architecture`). (c) *Names and places* — every proper noun checked against canon (aliases included: a character known by two names is consistent per scene's knowledge state). (d) *Timeline labels* — datelines, ages, seasons match `indexes/timeline.json`. (e) *Mechanical style* — punctuation, capitals, hyphenation per the style sheet.
4. **Check cross-references and typography.** Chapter numbers/letters in sequence, part-title consistency, epigraph attributions, contents entries matching final chapter titles, any in-text references to chapters/parts ("as we saw in Chapter 3" — usually cut, always verified).
5. **Proofread the delivery copy.** On the final formatted file (not the working draft): fresh eyes pass for typos, dropped words, duplicated lines, broken formatting, missed track-changes; read names and numbers aloud (they're where eyes fail); verify front/back matter (title page, contents, acknowledgements) against the final text.
6. **Deliver the copyedit report.** Categories fixed (counts), style-sheet rulings made, flagged items (voice-ambiguous "errors", judgment calls for the author), and remaining known limitations. A copyedit without a report is an unauditable edit.

## Craft principles and decision rules

- **Consistency outranks correctness.** Where style authorities disagree (serial commas, ellipsis style), the manuscript's own dominant practice or the style sheet wins — one system applied everywhere beats scattered "correctness".
- **The style sheet is the law.** Every decision made during the pass is recorded in `STYLE-GUIDE.md` before being applied, so the ruling survives sessions and survives the author's later questions ("why did this change?").
- **Voice is not an error.** Fragments, contractions, non-standard grammar in dialogue, and stylised repetition are fingerprints (`$voice-differentiation`, `$dialect-multilingual-speech`); the style sheet marks them protected. The copyedit fixes the *typo* in dialect, never the *dialect*.
- **Flag, don't fix, judgment calls.** Ambiguous meanings, possible continuity issues, "is this character's eye colour right?" — these route to the owning skills (`$continuity-auditing`) as flags. Mechanical edits never silently resolve semantic questions.
- **Names are the highest-risk class.** Characters renamed mid-draft, place names with variants, invented titles with spelling drift — verify against `indexes/` canon every time; a correct-looking wrong name is the classic proofreading escape.
- **Proofread the copy, not the memory.** The final pass happens on the actual delivery file; every earlier "I'll fix that later" is re-verified in place, because late assembly introduces new errors.

## Gotchas

- **Voice laundering by spellcheck** -> "correcting" dialect, voice fragments, or invented-term spellings to standard -> check the style sheet's protected list before every non-obvious correction; flag instead of fix when unsure.
- **Ruling amnesia** -> deciding ellipsis style in chapter 4 differently from chapter 14 -> style sheet first, then apply; any decision not in the sheet will drift.
- **The renamed character** -> a character renamed mid-draft retains the old name in three chapters -> sweep all name variants (including descriptions and dialogue references) against the index canon; aliases checked per knowledge state.
- **Tense-drift in flashbacks** -> inserted flashbacks or present-tense passages without signalling -> verify the transition grammar; flag missing markers rather than rewriting the passage's design.
- **Numbers and dates** -> ages, years, and dates inconsistent with the timeline index -> reconcile against `indexes/timeline.json`; flag conflicts to `$timeline-chronology` rather than picking a winner silently.
- **Late-assembly regressions** -> fixes from earlier passes lost when files are merged/reformatted -> proofread the delivery copy fresh; verify every earlier fix survived assembly.
- **Silent copyedit** -> hundreds of mechanical changes with no report -> always deliver the category report; unauditable edits break author trust and hide mistakes.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  ```
  Zero broken references; timeline labels reconciled; project records consistent with the edited manuscript.
- **Manual fallback checklist:**
  - Style sheet built/updated first; all rulings recorded in `STYLE-GUIDE.md`.
  - Tense/POV/names/timeline/style passes each completed manuscript-wide, in order.
  - Voice-protected items preserved; ambiguous "errors" flagged, not fixed.
  - Cross-references and typography verified against final chapter structure.
  - Delivery copy proofread fresh (names/numbers read aloud); front/back matter checked.
  - Copyedit report delivered: counts, rulings, flags, limitations.

## Resources

- Read [references/style-sheet-template.md](references/style-sheet-template.md) when building the project style sheet, adjudicating a mechanical style question, or structuring the copyedit report.

## Related skills

- `$line-and-prose-edit`: Owns the craft pass that precedes this one.
- `$developmental-structural-edit`: Owns the architecture pass that precedes both.
- `$continuity-auditing`: Owns semantic consistency (facts, states) this skill flags but does not fix.
- `$timeline-chronology`: Owns the timeline canon that label hygiene reconciles to.
- `$voice-differentiation` / `$dialect-multilingual-speech`: Own the protected voice systems this pass must not damage.
- `$manuscript-formatting-prep`: Owns the formatting conventions applied to the delivery copy.
