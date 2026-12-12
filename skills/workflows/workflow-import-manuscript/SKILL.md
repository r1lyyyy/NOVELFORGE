---
name: workflow-import-manuscript
description: >
  End-to-end workflow for ingesting an existing draft or completed manuscript into
  NOVELFORGE persistent memory: surveying the material, initializing the project
  skeleton, extracting characters/relationships/plotlines/world/events into records,
  building the timeline and knowledge ledger from the text itself, and leaving the
  prose untouched — read-and-record only. Use when a user brings existing chapters,
  a full draft, or scattered notes and wants NOVELFORGE to track them going forward,
  or before running full audits on unindexed material. Not for revising imported
  prose (use workflow-revise-chapter), or analyzing without wanting persistent
  records (use manuscript-audit-diagnostics directly).
---

# Workflow: Import Manuscript

Owns the conversion of existing writing into NOVELFORGE's persistent memory — without changing a word of it. The workflow reads the manuscript as evidence, builds the project skeleton around it, extracts every trackable entity into records and indexes, and ends with the manuscript fully auditable by NOVELFORGE's tools. Its discipline is read-only fidelity: records describe what the text establishes, inferences are marked as inferences, and the prose is never touched.

## When to use

- When a user brings existing chapters, a complete draft, or a manuscript-in-progress and wants it tracked, auditable, and continuable in NOVELFORGE (`creation` of records, `analysis` of text).
- Before running `$continuity-auditing` or `$manuscript-audit-diagnostics` on unindexed material.
- When resuming work on a novel that was written outside NOVELFORGE.

**When not to use:** Hand off revising the imported text to `$workflow-revise-chapter`, fresh audits to `$manuscript-audit-diagnostics`, and continuing the novel after import to `$workflow-continue-writing`.

## Inputs and project memory

- **Read (the raw material):** the manuscript files as given (`.md`/`.txt`, any order), plus any supplied notes, outlines, story bibles, or research documents the user provides — all treated as evidence with source hierarchy (user statements > manuscript text > notes).
- **Write (records only — never the manuscript):** `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, `STORY-BIBLE.md` (initial), `characters/` + `indexes/characters.json`, `relationships/` + index, `plotlines/` + index, `events/` + index, `world/` records + `world-rules.json`, `timelines/` + `timeline.json`, `knowledge.json`, `setups.json`, and the chapter records under `manuscript/chapters/` metadata.

## Workflow

1. **Survey the material and confirm the contract.** Inventory what was supplied (chapters, notes, incomplete files), read a sample to identify genre/register/POV/tense, and confirm with the user: import scope (everything? chapters 1–14?), and that prose will not be altered. Ask only what materially affects the import; infer the rest and mark inferences.
2. **Initialize the project skeleton.** Run `python3 scripts/init-project.py <project-dir>` (or construct per `shared/project-schema/project-layout.md`); record title (or working title), genre, audience, and status in `PROJECT.md`; note the manuscript's declared or observed style in `STYLE-GUIDE.md`.
3. **Read the manuscript in order, building chapter records.** Per chapter: number/title, POV, word count, one-line function, characters present, locations, time span, plotlines touched, events occurring. Record as chapter metadata so audits can navigate without re-reading everything.
4. **Extract characters into records.** Every named character gets a `char-*.md` + index entry: description as established by the text (age, appearance, occupation), status (active/absent/confirmed_dead per the text — deaths recorded with `death_chapter`/`death_order`), first appearance, and textual evidence for each claim. Unnamed-but-recurring figures get minimal records. Mark all text-unsupplied details as unknown — never fill biographies with invention during import.
5. **Extract relationships, plotlines, and events.** Relationships: participants, type, state as of the latest chapter, evidence. Plotlines: name, status (active/dormant/resolved per the text), chapter span. Events: significant occurrences with chapter, participants, consequences shown. All records cite chapters — provenance is the import's backbone.
6. **Build the timeline and knowledge ledger.** Timeline: absolute dates if the text supplies them; otherwise relative ordering with `sequence_index` (do not invent dates the author left vague). Knowledge ledger: who knows which load-bearing facts, learned where (chapter/order), marking dramatic-irony asymmetries the text establishes.
7. **Capture world rules and setups.** World: geography, institutions, and any supernatural/technical rules the text establishes (each rule cited to chapter). Setups: planted-but-unpaid items (guns introduced, promises made) as `open` entries — these feed every future audit.
8. **Verify and report.** Run `python3 scripts/validate-project.py` + `reference-check.py` on the new project; deliver an import report: chapters indexed, entities extracted (counts), timeline mode, open setups found, and any contradictions *within the source text* flagged for the user (not fixed). Then hand off: audit (`$manuscript-audit-diagnostics`), revision (`$workflow-revise-chapter`), or continuation (`$workflow-continue-writing`).

## Craft principles and decision rules

- **The text is the only authority.** Import records what the manuscript establishes — nothing more. Inferences (likely ages, implied relationships) are marked inferred; gaps stay gaps until the user fills them.
- **The prose is inviolate.** This workflow writes records only; any temptation to fix a typo or smooth a sentence mid-import is a violation. Repairs route through revision workflows after import.
- **Provenance or it didn't happen.** Every extracted fact cites its chapter; audits downstream depend on this. An uncited import record is a liability.
- **Contradictions are flagged, not resolved.** If chapter 3 says blue eyes and chapter 12 says green, both are recorded with citations and flagged — the user decides which is canon (`$canon-management`).
- **No invention during extraction.** Character motivations, backstory, and world history the text doesn't supply are unknown, not guessed — invented import data poisons every future audit.
- **Timeline honesty.** Never convert the author's deliberate vagueness into invented dates; relative chronology is a first-class mode.

## Gotchas

- **Inventing backstory** -> filling character records with plausible details the text never states -> record unknowns as unknown; inference marked as inference; the user supplies what they want recorded.
- **Editing during import** -> "just fixing" the manuscript while reading -> records only; prose untouched; report copyedit findings as flags.
- **Timeline fabrication** -> assigning dates to deliberately vague chronology -> use relative mode; ask the user only if the ambiguity blocks a real task.
- **Duplicate entities** -> "Miriam" and "M. Kessler" imported as two characters -> reconcile aliases during extraction (text evidence required); note the alias in the record.
- **Death misread** -> a staged/ambiguous death imported as confirmed -> classify by the text's actual evidence; presumed/unknown statuses exist for a reason (`$character-death-legacy` semantics apply).
- **Contradiction silent-merge** -> conflicting descriptions averaged into one -> record both with citations; flag for user adjudication.
- **Setup amnesia** -> planted items ignored during import -> log open setups; they are future audits' raw material.

## Verification

- **Automated (after import):**
  ```bash
  python3 scripts/validate-project.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  python3 scripts/continuity-audit.py <project-dir>
  ```
  Project valid; records linked; continuity audit runs clean *as a baseline* (pre-existing contradictions are reported to the user, not counted as import errors).
- **Manual fallback checklist:**
  - Import contract confirmed (scope; prose untouched).
  - Project skeleton initialized; PROJECT/CANON/STYLE-GUIDE populated.
  - Every chapter has a record (POV, function, participants, events).
  - Every named character has a cited record; aliases reconciled.
  - Relationships, plotlines, events extracted with citations.
  - Timeline mode honest (relative where dates are vague); knowledge ledger built.
  - World rules and open setups captured.
  - In-source contradictions flagged to the user, not resolved.

## Resources

- Read [references/import-extraction-sheets.md](references/import-extraction-sheets.md) when extracting from difficult material — very long manuscripts, heavily nonlinear drafts, or manuscripts with unreliable narration — or when structuring the import report.

## Related skills

- `$manuscript-audit-diagnostics`: Owns the full audit that typically follows import.
- `$workflow-continue-writing`: Owns resuming the novel after import.
- `$workflow-revise-chapter`: Owns revising imported prose.
- `$canon-management`: Owns adjudicating contradictions the import flags.
- `$knowledge-state-tracking`: Owns the ledger semantics this workflow populates.
- `$timeline-chronology`: Owns the relative/absolute chronology modes.
