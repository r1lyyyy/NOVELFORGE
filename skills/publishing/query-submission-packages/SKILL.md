---
name: query-submission-packages
description: >
  Builds query letters and submission packages: the query's hooks-personal-creds
  architecture, house-personalisation, agent/publisher targeting, submission
  mechanics (attachments, formats, etiquette), and package assembly per target
  requirements. Use when a user asks for a query letter, help submitting to agents
  or publishers, or assembling a submission package. Not for synopses and blurbs
  themselves (use pitch-synopsis-blurbs), current market research (use
  publishing-paths-strategy), or manuscript formatting (use manuscript-formatting-prep).
---

# Query & Submission Packages

Owns the professional letter and its envelope. The query is a business document with one job: convince a busy reader that this manuscript, by this writer, fits their list right now — in roughly 250–400 words. Its craft is three tight parts (the hook, the book, the writer), zero flannel, and exact compliance with each target's stated requirements. The package is the query plus everything the target asked for, in the format they asked for it.

## When to use

- When a user asks for a query letter, cover letter for a publisher, or pitch email (`creation`, `modification`).
- When assembling submission packages per target guidelines (`creation` — with research).
- When revising queries that fail (vague hook, resume dump, rule-breaking) (`analysis`, `modification`).

**When not to use:** Hand off synopsis/blurb writing to `$pitch-synopsis-blurbs`, agent/market research to `$publishing-paths-strategy`, and manuscript formatting to `$manuscript-formatting-prep`.

## Inputs and project memory

- **Read first:** `PROJECT.md`/`CREATIVE-BRIEF.md`, the finished pitch documents (logline, synopsis, blurb from `$pitch-synopsis-blurbs`), `manuscript/` (word count, genre — accurately counted and categorised), and the target's actual guidelines (researched current via web when available).
- **Write / update:** query drafts and package manifests under `manuscript/submissions/` per project schema; a submission log (who, what, when, response) — never overwrite prior submissions' records.

## Workflow

1. **Verify the manuscript's sales facts.** Accurate word count (standard count of the final manuscript), correct genre/comps framing, completion status (agents expect complete fiction). Misstated basics are instant credibility damage.
2. **Research the target's live requirements.** Each agent/publisher publishes guidelines (what to send, how, to what address, response expectations). Research current guidelines via web when available; record source and date in the submission log. Requirements outrank all conventions.
3. **Build the query's three parts.** *Hook/personalisation* (1–3 lines): why this agent, concretely (their list, a comp they sold, their stated wish) — specific or absent. *The book* (the core): logline-adjacent pitch of protagonist, conflict, stakes in the book's own voice; may echo 1–2 comps with positioning logic. *The writer* (2–4 lines): relevant credentials only (publications, expertise, nothing apologetic). Close with the book's title, word count, genre, and thanks.
4. **Match voice and length.** ~250–400 words total; the pitch paragraphs should sound like the book (literary vs commercial is audible). Cut every sentence that does none of the three jobs — biography chronology, apologies, flattery, summaries of themes.
5. **Assemble the package per guidelines.** Exactly the requested materials (query, synopsis pages, first pages/chapters) in the requested format (attachment vs pasted, file naming, formatting per `$manuscript-formatting-prep`). Extra materials are not generosity; they are noncompliance.
6. **Log and track the submission.** Record target, date, materials, and any response — the log prevents accidental simultaneous-override violations and powers follow-ups (polite status queries only after the target's stated window).
7. **Revise from evidence.** On rejections-with-feedback or pattern silence, revise the query's weakest part (usually the hook's specificity); never mass-blast unmodified. Each revision is versioned in the log.

## Craft principles and decision rules

- **The query is a business letter wearing the book's voice.** Professional mechanics (address, accuracy, compliance) plus pitch paragraphs in the manuscript's register — neither a memo nor an apology.
- **Specificity is the whole game.** "I enjoyed your blog" is filler; "your list's literary thrillers with unhinged narrators" is targeting. If personalisation isn't specific, omit it.
- **Compliance is credibility.** Agents read thousands of queries; following stated requirements exactly is the cheapest possible signal of professionalism.
- **Credentials mean published/relevant.** Writing degrees, unfinished novels, and praise from friends are not credentials; silence about them is stronger.
- **One book, one pitch.** Mentioning a different finished manuscript "in case this doesn't fit" splits focus; the query sells the one book.
- **Rejection is data.** Revise from patterns (silence = hook problem usually); track what changed and what happened; keep the log honest.

## Gotchas

- **The resume dump** -> full biography chronology -> cut to 2–4 relevant lines; the book is the credential.
- **The vague personalisation** -> "I've long admired your list" -> name the concrete overlap or omit the line entirely.
- **Guideline drift** -> sending per remembered conventions -> research current guidelines per target; record source/date in the log.
- **The lying word count** -> rounded-down or category-misstated basics -> count from the final manuscript; state genre honestly.
- **Attachment chaos** -> wrong format, missing requested pages, files named randomly -> assemble per guidelines; `$manuscript-formatting-prep` first; name files conventionally.
- **Mass-blast revision failure** -> identical rejected query to fifty more targets -> diagnose the weakest part from evidence; revise and version before resending.
- **Simultaneity violations** -> ignoring exclusives or response windows -> the log tracks offers/exclusives; honor stated windows; flag conflicts to the user.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/reference-check.py <project-dir>
  ```
  Submission log and package manifests linked; no orphaned files.
- **Manual checklist:**
  - Word count, genre, completion status verified from the final manuscript.
  - Target guidelines researched (source/date recorded) and followed exactly.
  - Query: three parts present, 250–400 words, voice-matched, zero flannel.
  - Personalisation specific or absent; credentials relevant or omitted.
  - Package materials exactly as requested; formats correct.
  - Submission logged (target, date, materials); exclusivity windows tracked.
  - Revisions versioned; no unmodified mass-blasting.

## Related skills

- `$pitch-synopsis-blurbs`: Owns the synopsis/blurb documents the package carries.
- `$publishing-paths-strategy`: Owns target research and market strategy.
- `$manuscript-formatting-prep`: Owns the formatted files attached.
- `$series-bible-production`: Owns series apparatus some targets request.
- `$canon-management`: Owns logging the submission record as project decisions.
