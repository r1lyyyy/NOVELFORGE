---
name: manuscript-formatting-prep
description: >
  Prepares manuscripts for presentation: standard manuscript format, chapter
  formatting, scene-break conventions, front and back matter, author notes, content
  warnings, and ebook/print preparation basics. Use when a finished or near-finished
  manuscript needs clean formatting for submission, beta readers, or export, or when
  a user asks how to format chapters, title pages, or warnings. Not for query letters
  and submission strategy (use query-submission-packages), mechanical error
  correction (use copyedit-and-proofread), or current publishing-market advice (use
  publishing-paths-strategy).
---

# Manuscript Formatting & Prep

Owns the presentation layer: turning a finished manuscript into a clean, professional document that submission readers, beta readers, and conversion tools can process without friction. Formatting never changes content — its craft is convention (standard manuscript format), clarity (front/back matter, warnings), and consistency (scene breaks, chapter heads) — applied identically across the whole document.

## When to use

- When preparing a manuscript for submission, beta reading, or archive: standard format, title page, chapter heads, scene breaks (`modification` — presentation only).
- When a user asks for content warnings, author notes, front/back matter, or reading-order apparatus (`creation`, `modification`).
- When preparing files for ebook/print conversion basics (`modification`).

**When not to use:** Hand off query letters and agent packages to `$query-submission-packages`, synopses and blurbs to `$pitch-synopsis-blurbs`, current market/format requirements to `$publishing-paths-strategy` (research when needed), and text errors to `$copyedit-and-proofread`.

## Inputs and project memory

- **Read first:** the final manuscript (post-`$copyedit-and-proofread`), `PROJECT.md` (title, byline decisions), `STYLE-GUIDE.md` (intentional stylistic conventions that look like format errors — dialect, invented spellings), and any target's stated requirements (agent guidelines, platform specs — research current ones via web when available).
- **Write / update:** formatted manuscript files (a copy — never overwrite the working draft); a formatting log in `revisions/notes-*.md`; front/back matter files under `manuscript/`.

## Workflow

1. **Work on a copy.** Duplicate the manuscript; formatting edits apply to the copy. The working draft remains the project's source of truth; the formatted version is a build artifact, dated and labelled.
2. **Apply standard manuscript format.** Confirm the target's requirements first (agents/publishers publish guidelines; platforms have specs) — when none specified, apply the standard convention: legible serif font, double-spaced, indented paragraphs (or first-line indents per convention), header with name/title/page number, chapter heads on new pages, no decorative formatting. When web research is available, verify current conventions; when not, note the source of the convention used.
3. **Normalise chapter apparatus.** Consistent chapter numbering/headings (words vs numerals — pick one system), consistent scene-break markers (one symbol, used identically), consistent POV/time-jump handling within chapters. Inconsistencies here are the most common formatting defect.
4. **Assemble front and back matter.** Title page (title, byline, contact as appropriate to target); optional: copyright notice, epigraph (with rights-checked attribution — flag quotations for rights review), dedication. Back matter: acknowledgements, author's note, "about the author" placeholders. Order follows the target's convention (trade vs submission differ).
5. **Prepare content warnings and author notes.** Content warnings: derive from the manuscript's actual content (graphic violence, sexual content, self-harm, abuse) — specific enough to be useful, styled per the target's norms; confirm scope with the user (warnings are an authorial-voice decision, not an editorial imposition). Author notes: drafted from `PROJECT.md`, approved by user.
6. **Prepare conversion basics.** For ebook: strip decoration to semantic structure (headings, scene-break markers), one space conventions, no manual spacing hacks. For print: page-size-agnostic clean structure. Flag (do not perform) professional typesetting/conversion as a downstream step unless the user wants a DIY pass.
7. **Deliver with a formatting log.** Report: conventions applied and their source, deviations requested by the user, warnings' content, and what remains target-specific (each agent/publisher may require tweaks). The log makes the build reproducible.

## Craft principles and decision rules

- **Formatting is invisible when right.** The reader should never notice it; every decorative flourish is a candidate for removal unless the target's convention welcomes it.
- **The target's requirements outrank defaults.** Agent guidelines, publisher specs, and platform rules override house conventions — research them current (web when available), record them, follow them exactly.
- **Content warnings are authorial decisions.** The editor derives candidates from the text and states norms; the author decides scope and phrasing. Never impose or suppress warnings silently.
- **Rights hygiene on quotations.** Epigraphs, song lyrics, and long quotations need rights attention — flag them; do not silently include potentially unlicensed material.
- **Semantic structure over visual hacks.** For conversion longevity: real headings, real scene breaks, no spacing-as-structure. Visual hacks break on reflow and typesetting.
- **One system, whole document.** Chapter apparatus, breaks, and number styles: one decision, applied everywhere; the log records it.

## Gotchas

- **Formatting the working draft** -> irreversible decorative edits in the source file -> always work on a dated copy; keep the draft canonical.
- **Stale conventions** -> formatting per remembered rules, not current requirements -> verify target guidelines (web when available); record source and date of conventions applied.
- **Warning imposition** -> editor adding/removing warnings by taste -> derive candidates; user decides scope and phrasing.
- **Rights-blind epigraphs** -> unlicensed lyrics/quotations included -> flag all third-party text for rights review.
- **Visual-hack structure** -> tabs, spaces, blank-line art instead of semantic structure -> convert to semantic headings/markers; the conversion step will thank the file.
- **Inconsistent scene breaks** -> three different break styles -> normalise to one; log the choice.
- **Dialect "corrections"** -> formatting pass altering intentional spellings -> check `STYLE-GUIDE.md` protected list; formatting never touches voice.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/verify-workflow.py <project-dir> --stage publish --strict
  python3 scripts/export-manuscript.py <project-dir> --format epub --strict-preflight
  ```
  Front/back matter files linked; export succeeds with zero unresolved draft markers.
- **Manual checklist:**
  - Work performed on a dated copy; draft untouched.
  - Target requirements checked (or convention source recorded); applied exactly.
  - Chapter apparatus and scene breaks: one system throughout.
  - Front/back matter complete and ordered per target convention.
  - Content warnings derived from text; scope approved by user.
  - Third-party quotations flagged for rights.
  - Semantic structure preserved for conversion; no visual hacks.
  - Formatting log delivered: conventions, sources, deviations, remaining target-specific steps.

## Resources

- Read `references/typesetting-and-distribution.md` for format profiles (EPUB 3, Standard Manuscript Format DOCX, print-ready CSS `@page` HTML, interactive HTML, Markdown), front/back matter assembly, and pre-release distribution checklists.

## Related skills

- `$copyedit-and-proofread`: Owns the error-free text this skill formats.
- `$query-submission-packages`: Owns the submission package this formatted file ships in.
- `$publishing-paths-strategy`: Owns current market requirements research.
- `$pitch-synopsis-blurbs`: Owns the synopsis/blurb documents.
- `$series-bible-production`: Owns the series-level apparatus.
- `$dialect-multilingual-speech`: Owns the protected voice spellings formatting must not touch.
