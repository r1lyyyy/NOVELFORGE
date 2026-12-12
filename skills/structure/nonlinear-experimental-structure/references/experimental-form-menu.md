# Experimental & Nonlinear Form Menu

## Contents

- How to use this menu
- Out-of-order chronology family
- Frame and nested story family
- Document-based family (epistolary and collage)
- Fragment and constraint family
- Reverse and cyclical family
- Interior-extreme family
- Reader-contract calibration scale
- Form-selection decision path

## How to use this menu

Each entry names the form, the effect it buys, the cost it charges the reader, and the project-memory obligations it creates. Forms combine, but see the parent SKILL.md's hybridisation discipline. "Reader contract" means what the reader must agree to do (hold doubt, tolerate confusion, decode documents) — it must be set in the first 10–20 pages, never demanded retroactively.

## Out-of-order chronology family

- **Braided timelines (2–3 eras):** alternate past/present strands that converge in meaning if not in scene. *Buys:* echo, causality revealed late. *Costs:* two casts to track. *Memory obligations:* `sequence_index` per strand, shared anchors (objects, places) logged in `indexes/timeline.json`.
- **In-medias-res with backfill:** open mid-crisis, feed the past through scenes (not summary). *Buys:* immediate stakes. *Costs:* exposition pressure. *Obligation:* backfill scenes carry their own dramatic present, never lecture.
- **Anachronic collage:** scenes ordered by association (an object, a phrase) rather than time. *Buys:* the narrator's actual mind as structure. *Costs:* maximal orientation load. *Obligation:* the associational key must be visible — the reader should sense the ordering principle even if they cannot name it.

## Frame and nested story family

- **Single frame:** a present-tense teller wraps the main tale. *Buys:* hindsight irony, reliability doubt. *Costs:* frame scenes must earn their page time. *Obligation:* record the frame narrator's knowledge perimeter — they know the ending, so their narration must leak that knowledge honestly.
- **Story-in-story (2+ levels):** a tale inside a tale, each level with its own narrator and stakes. *Buys:* thematic doubling, meditation on storytelling itself. *Costs:* reader investment splits. *Obligation:* transitions between levels need ritual (a place, an object, an interruption) and level-appropriate voice shifts.
- **Found-manuscript:** the text we read is a document in the world (a diary found, a report filed). *Buys:* immediacy, unreliability for free. *Costs:* plausibility upkeep (why was this written? why preserved?). *Obligation:* the document's physical provenance belongs in `world/` or `events/` records.

## Document-based family (epistolary and collage)

- **Pure epistolary:** letters, emails, texts, diary entries only. *Buys:* voice, dated immediacy, dramatic irony between correspondents. *Costs:* no scene-level narration; events off-page must be inferred. *Obligation:* a sender/recipient/date system tracked in `indexes/timeline.json`; delivery lags must be honoured (no instant replies across an ocean in 1890).
- **Hybrid collage:** documents interleaved with prose scenes. *Buys:* evidentiary texture, register contrast. *Costs:* rhythm risk. *Obligation:* each document placed to contradict, confirm, or re-date adjacent prose; log its function in the chapter record.
- **Document-as-clue architecture:** the assembly of documents *is* the mystery mechanism. *Buys:* reader as investigator. *Costs:* the ledger must be perfectly fair. *Obligation:* every document gets a `setups` entry; run `$mystery-suspense-intrigue` fair-play audit.

## Fragment and constraint family

- **Numbered fragments:** hundreds of short numbered sections. *Buys:* propulsive skip; white space as suspense. *Costs:* cumulative-portrait burden — fragments must accumulate into a whole. *Obligation:* track which fragments advance which plotline; no fragment may be pure repetition.
- **Formal constraint (lipogram, one-sentence chapters, second person throughout):** *Buys:* form enacts theme. *Costs:* voice monotony risk. *Obligation:* constraints live in `STYLE-GUIDE.md` as canon; audits must not "fix" them.
- **White-space structure (empty chapters, missing sections):** absence as event. *Buys:* reader imagination does the labor. *Costs:* must be earned by what surrounds it. *Obligation:* record what the gap conceals in `CANON.md` as deliberately_ambiguous or as hidden truth with a revelation date.

## Reverse and cyclical family

- **Reverse chronology:** scenes run backward from death/end to beginning. *Buys:* motive revealed as detonation; tragedy felt as inevitability. *Costs:* suspense inverts — tension comes from *why*, not *what*. *Obligation:* consequences shown before causes; check `sequence_index` runs opposite to story order everywhere.
- **Cyclical/loop:** the same span retold with variations. *Buys:* accumulation, fatalism, or hope. *Costs:* variation fatigue. *Obligation:* each loop must change one true thing (knowledge, choice, cost) logged per iteration.

## Interior-extreme family

- **Stream of consciousness:** unfiltered associative flow. *Buys:* total subjectivity. *Costs:* readability; voice discipline. *Obligation:* belong to `$interiority-free-indirect` craft rules; anchor jumps with associative triggers the reader can trace.
- **Second-person narration:** "you" as protagonist or accuser. *Buys:* complicity, unease. *Costs:* sustaining "you" for a novel strains the device. *Obligation:* define who speaks and why they address "you" — the answer is usually a plot fact.

## Reader-contract calibration scale

| Level | Reader tolerance | Typical forms | Anchor density |
|-------|------------------|---------------|----------------|
| 1 — Commercial | Follows jumps if each is signed and dated | Braided timelines, in-medias-res | Datelines, named headers, ages |
| 2 — Upmarket | Tolerates withheld dates, doubled timelines | Hybrid collage, single frame | Season/age cues, object callbacks |
| 3 — Literary | Accepts sustained ambiguity and association-driven order | Anachronic collage, fragments | Sparse: voice and recurrence carry the map |
| 4 — Experimental | Agrees to decode, reread, and sit in confusion | Constraint, white-space, pure documents | Near-none; the form itself is the contract |

State the intended level in `outlines/structure-notes.md`; audits should grade orientation against the declared level, not a universal standard.

## Form-selection decision path

1. Does the story's *meaning* change if told out of order? (If no: stay linear or find a thematic reason.)
2. Is the disorientation aimed at an effect — irony, grief, dread, complicity — the user can name? (If no: revisit intent.)
3. Who narrates, and why are they telling? (Frames and documents need a teller with a stake.)
4. What is the minimum contract level that achieves the effect? (Always choose the *least* disorienting sufficient form.)
5. What true chronology, knowledge ledger, and anchor system must exist before drafting? (Build these first — they are the invisible scaffolding the visible experiment stands on.)
