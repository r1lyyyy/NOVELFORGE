# Document & Device Craft

## Contents

- Document-type craft sheets
- Provenance record template
- Frame narrative construction
- Nested-level contracts
- Intertext provenance
- Device-load budget

## Document-type craft sheets

**Letter (historical or contemporary).** Form matters: date, salutation, postscript; hand or type; seal or stamp. Voice: the writer performing for a specific recipient — letters self-censor, flatter, and settle scores. Craft: the unsaid between lines; a postscript that undoes the body; a letter read twice across the novel meaning differently. Ledger: sender and recipient both logged.

**Diary.** Private register: no audience performance (or a secret one — the diary written knowing someone might read). Dates carry the plot. Craft: contradiction between entries; an entry that stops mid-sentence; the gap where pages were removed. Ledger: who has access (diaries are read by others — that's usually the plot).

**Email / text thread.** Timestamps, subject lines, typos left in (or corrected tellingly). Texting has its own compression: no capitals, abbreviation as register. Craft: the message sent to the wrong recipient; the read-but-unanswered gap; threads forwarded with prior context visible. Ledger: every recipient and forward.

**Transcript (police, court, institutional).** Bureaucratic form: speaker labels, timestamps, [inaudible], line numbers. Voice: stripped of narration, so subtext must live in pauses and non-answers. Craft: the answer that's not an answer; a question the questioner shouldn't know to ask (ledger check!). Ledger: who obtains the transcript and when.

**Report / case file.** Institutional voice: passive constructions, hedged conclusions, redactions. Craft: the redaction whose shape tells; an appended note that contradicts the body; file numbers that date it. Ledger: classification level, who accessed.

**Interview / oral history.** Q&A form; the interviewer's questions are characterization. Voice: spoken syntax — restarts, digressions. Craft: the interviewee correcting the premise; the question that ends the interview. Ledger: recording's fate.

**Found manuscript / memoir excerpt.** Longer-form document; needs chapter-scale register discipline. Craft: the editor's framing footnotes (an editor is a second narrator with their own agenda). Ledger: the finding chain.

## Provenance record template

```markdown
### doc-<slug>
- **Type:** letter / diary / email / transcript / report / interview / manuscript
- **Author:** <who, and why they wrote it>
- **Date written:** <story-time date>
- **Recipient / intended audience:** <who>
- **Contents summary:** <facts it carries — and facts it gets wrong>
- **Physical path:** <how it travels; who keeps it; condition (damage, redaction, missing parts)>
- **Fate:** <destroyed? archived? found by whom?>
- **Ledger entries:** readers with dates (sync to indexes/knowledge.json)
- **Setups entry:** <what it plants; where it pays off>
```

## Frame narrative construction

1. **Name the frame teller's stake:** why are they telling this *now*? (Testimony under oath; a eulogy; a confession to a stranger; a manuscript left for someone.) The reason should be a pressure, not a convenience.
2. **Give the frame its own arc:** the frame narrator must change across their interruptions (doubt deepens; a secret about themselves surfaces). Frame scenes that only re-open the inner tale are hinges, not scenes — schedule real frame events.
3. **Let the frame colour the inner tale:** the teller's bias, knowledge, and era should visibly shape the telling (details they avoid; vocabulary they impose). The reader reads *through* them.
4. **Close the frame honestly:** the ending must return to the frame with the teller's stake resolved — including the possibility that the telling failed its purpose (which is itself an ending).
5. **Synchronise truth:** the frame narrator knows the ending; their narration may leak foreknowledge (tense, mournful asides) — deliberately, logged as an irony setup. What they *omit* is a choice with a reason.

## Nested-level contracts

For each narrative level, pin:

| Level | Narrator | Audience-in-world | Era | Register | Reliability |
|---|---|---|---|---|---|
| Outer | | | | | |
| Inner | | | | | |

Rules: transitions use a ritual (object, place, interruption); levels never blend registers mid-scene; each level's narrator has distinct fingerprint (`$voice-differentiation`); the inner tale's theme must bear on the outer (doubling, contrast, or indictment). Two levels is standard; three is the practical maximum before readers lose footing.

## Intertext provenance

For every quoted or referenced text (real or invented):

- **Real texts:** verify quotation accuracy and copyright limits (short quotations with attribution; public domain for older works). The borrowing should mean: character identification, era marking, or thematic rhyme — log the intent.
- **Invented texts:** give author, date, and in-world significance in `world/` records (a novel the character wrote; a true-crime book about the case). The invented text can carry plot: its inaccuracies are a lever.
- **Two-depth legibility:** the passage must work for readers who miss the reference. If a reference is load-bearing (plot needs it), the text must summarise its content within the scene.

## Device-load budget

Per act, count active device families (frame / epistolary / nested / metafiction / intertext):

- **1 family:** clean; deep integration possible.
- **2 families:** the practical sweet spot for formally ambitious novels.
- **3 families:** only if each is doing irreplaceable thematic work; expect register-whiplash risk.
- **4+:** an anthology of devices — demote the weakest to a single appearance or cut.

Log the budget decision in `outlines/structure-notes.md` so future drafts and audits hold the line.
