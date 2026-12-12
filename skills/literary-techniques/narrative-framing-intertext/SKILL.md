---
name: narrative-framing-intertext
description: >
  Builds frame stories, nested narratives, epistolary and documentary devices —
  letters, transcripts, case files, emails, interviews — plus metafictional and
  intertextual elements, ensuring every device has a world-logical provenance, a
  distinct register, and narrative work that prose scenes could not do. Use when a
  user wants documents woven into the novel, a story-within-a-story, a found
  manuscript, or self-aware narration. Not for nonlinear timeline arrangement (use
  nonlinear-experimental-structure), voice design of narrators (use
  voice-differentiation), or knowledge-ledger tracking of document contents (use
  knowledge-state-tracking).
---

# Narrative Framing & Intertext

Owns the devices that let a novel quote itself and the world: frame stories that wrap a tale in a teller, documents that carry plot as artefacts, nested narratives that double themes, metafiction that knows its own seams, and intertext that borrows other texts' gravity. The discipline is provenance and function — every document has a physical and biographical history inside the story world, and every device performs work ordinary scenes cannot.

## When to use

- When designing or drafting frame narratives, story-within-story structures, or found-manuscript conceits (`creation`, `development`, `execution`).
- When writing epistolary content: letters, diaries, emails, transcripts, reports, interviews, social-media threads (`execution`).
- When a user wants metafictional play or intertextual reference (a novel quoting a real or invented book) (`creation`, `development`).

**When not to use:** Hand off the *arrangement* of scenes in time to `$nonlinear-experimental-structure`, the design of who narrates and how reliably to `$character-pov-reliability`/`$voice-differentiation`, and tracking who has read which document to `$knowledge-state-tracking`.

## Inputs and project memory

- **Read first (when a project exists):** `indexes/knowledge.json` (document circulation), `indexes/timeline.json` (document dates and delivery lags), `world/` records (institutions that would produce the documents), `CANON.md`, and the viewpoint characters' records (their access to the documents).
- **Write / update:** document records (author, date, recipient, physical location, fate) in `events/` or a dedicated `world/documents/` section per project schema; knowledge-ledger entries for every reader of every document; setups entries for documents planted before payoff; prose under approved `execution`.
- **Never:** let a document exist without provenance — an artefact nobody wrote, mailed, kept, or found breaks the world contract.

## Workflow

1. **Choose the device by function.** Name the work the device performs that prose cannot: a letter *dates and voices*; a transcript *proves*; a frame narrator *interprets and doubts*; a nested tale *doubles a theme*. If prose scenes can do the same work cheaper, cut the device.
2. **Establish provenance for every document.** Who wrote it, when, why, to whom; how it travelled; who kept it; how the narrative gets access to it; what condition it is in (water damage, redaction, missing pages — gaps are content). Record in the document record; unprovenanced documents are ghosts.
3. **Design the register shift.** Each document must sound unlike the surrounding narration — bureaucratic prose, teenage texting, Victorian epistolary formality — and like its *author* per `$voice-differentiation`. Register shift is the device's texture; sameness is its failure.
4. **Wire the knowledge plumbing.** A document's contents are facts in the world: track who has read it, when, and what they now know in `indexes/knowledge.json`. Delivery lags, misdeliveries, and suppressed documents are plot machinery — date every document and honour the postal age's speed.
5. **Build frames with a teller who matters.** The frame narrator needs a reason to tell (grief, testimony, apology, legal obligation), a stake in the telling, and a vantage that colours the inner tale. Their frame scenes must advance the frame's own stakes, not merely hinge the story.
6. **Nest with thematic doubling.** In story-in-story structures, the inner tale should interrogate the outer (a told fable that indicts its teller; a manuscript whose author is the frame narrator's lost person). Track each level's narrator, audience, and era; mark transitions with ritual (a place, an object, an interruption).
7. **Calibrate metafiction to the contract.** Self-aware narration (addressing the reader, doubting the telling) must be established early and consistent; a single metafictional wink in an otherwise sincere novel reads as error. Record the licence level in `STYLE-GUIDE.md`.
8. **Audit device load.** Count devices per act: documents, frames, nested levels. Beyond two or three active device families the novel becomes an anthology of gimmicks; demote devices to single appearances or cut.

## Craft principles and decision rules

- **Documents are evidence, not decoration.** Place each document where it contradicts, confirms, re-dates, or costs something. A letter that merely adds atmosphere is a deleted scene in costume.
- **Imperfection is credibility.** Real documents are partial: damaged, self-serving, wrong about facts the novel knows. A too-perfect document reads as authorial mouthpiece; give documents bias, error, and gaps.
- **The frame earns the story by standing in judgment of it.** A frame narrator who is a transparent window adds only pages; the best frames make the reader ask why this person is telling this story *now* — and answer by the end.
- **Epistolary lags are plot.** Letters arrive late, into changed circumstances; emails sit unread; a document's arrival can be the event. Honour the chronology with `$timeline-chronology`; a reply that crosses an ocean in a day in 1890 breaks the world.
- **Intertext must be legible at two depths.** A borrowed text (real or invented) should work for readers who miss the reference and mean more to those who catch it. Invented intertexts need their own provenance (author, date, why it matters here) in `world/` records.
- **Nested levels need separate contracts.** Each narrative level carries its own narrator reliability, register, and stakes; readers must never be confused about which level they are in — signal transitions mechanically (typography, headers, ritual phrases) if levels alternate.
- **Metafiction serves theme, not cleverness.** The self-aware seam should express the novel's question (who tells stories and why; whether telling is betrayal), not perform authorial wit.

## Gotchas

- **Ghost documents** -> an artefact with no author, date, or path into the narrative -> build the provenance record; a document the narrator "happens to find" without chain of custody breaks the world.
- **Uniform register bleed** -> letters and transcripts in the novel's own narrative voice -> re-voice each document per its author's fingerprint; the register shift *is* the device.
- **Knowledge plumbing leak** -> a character quotes a document they never saw, or the whole cast knows a suppressed letter's contents -> sync `indexes/knowledge.json` for every document reader; add the transfer scene or close the leak.
- **Frame abandonment** -> the frame narrator opens the book, then vanishes for 300 pages -> schedule frame-interruptions (the frame has its own life and stakes); a forgotten frame is a broken promise in the setups ledger.
- **Postal anachronism** -> delivery speeds impossible for the era -> check document dates against `$timeline-chronology`; lags are usable plot, anachronisms are bugs.
- **Device pileup** -> frame + epistolary + nested tale + metafiction all active -> demote to the two families the story's theme actually needs; log the decision in structure notes.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Zero knowledge leaks around documents; document dates consistent with chronology; document records linked.
- **Manual fallback checklist:**
  - Every device named with its function (the prose-scene work it alone performs).
  - Every document has provenance: author, date, recipient, path, condition, fate.
  - Register shift verified: documents sound like their authors, not the narration.
  - Knowledge ledger synced for every reader of every document; delivery lags honoured.
  - Frame narrator has reason, stake, vantage — and frame scenes of their own.
  - Device families limited; metafiction licence (if any) recorded in STYLE-GUIDE.

## Resources

- Read [references/document-device-craft.md](references/document-device-craft.md) when drafting specific document types, engineering frame transitions, or designing nested-level contracts and intertext provenance.

## Related skills

- `$nonlinear-experimental-structure`: Owns the arrangement-in-time this skill's devices are placed within.
- `$voice-differentiation`: Owns the author fingerprints documents must be re-voiced with.
- `$knowledge-state-tracking`: Owns the ledger of who has read what.
- `$timeline-chronology`: Owns the dating and delivery-lag arithmetic documents depend on.
- `$character-pov-reliability`: Owns frame-narrator design and doubt.
- `$mystery-suspense-intrigue`: Owns fair-play clue mechanics when documents are clues.
