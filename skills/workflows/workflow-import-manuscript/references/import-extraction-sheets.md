# Import Extraction Sheets

## Contents

- Chapter record sheet
- Character extraction sheet
- Relationship extraction sheet
- Plotline and event sheets
- Timeline and knowledge sheets
- Long-manuscript strategy
- Nonlinear and unreliable-narrator adaptations
- Import report template

## Chapter record sheet

Per chapter, record (metadata only — prose untouched):

```markdown
### ch-NN
- **Title:** <as given, or "Untitled">
- **POV:** <who; omniscient flagged>
- **Words:** <count>
- **Function:** <one line — what it accomplishes>
- **Characters present/mentioned:** <IDs>
- **Locations:** <IDs>
- **Time span:** <dates or relative markers>
- **Plotlines touched:** <IDs + what advanced>
- **Events:** <IDs>
- **Setups planted / paid:** <IDs>
- **Style notes:** <any register shifts, intentional or flagged>
```

## Character extraction sheet

```markdown
### char-<slug>
- **Names/aliases:** <all forms the text uses; alias evidence>
- **Role:** <protagonist / major / secondary / background>
- **Established facts:** age, appearance, occupation, family (each with chapter cite)
- **Status:** active / absent / missing / presumed_dead / confirmed_dead / unknown (text evidence)
- **First appearance:** ch-NN
- **Key events:** <IDs>
- **Inferred (marked):** <text-unsupplied inferences — explicitly labelled>
- **Unknown:** <what the text never supplies>
```

Rules: aliases reconciled with evidence; two name-forms of one person are one record; status changes recorded at their chapter (deaths with `death_chapter`/`death_order`).

## Relationship extraction sheet

```markdown
### rel-<slug>
- **Participants:** <char IDs>
- **Type:** <family / romantic / professional / rivalry...>
- **State as of ch-NN:** <close / strained / broken / estranged — text evidence>
- **Trajectory:** <how the text has moved it, with chapter cites>
- **Key scenes:** <IDs>
```

## Plotline and event sheets

**Plotline:**
```markdown
### plot-<slug>
- **Name:** <descriptive>
- **Status:** active / dormant / resolved / abandoned (text evidence)
- **Span:** ch-A to ch-N (or open)
- **Beats:** <major developments with cites>
```

**Event:**
```markdown
### evt-<slug>
- **What:** <one line>
- **Chapter:** ch-NN
- **Participants:** <IDs>
- **Consequences shown:** <what the text depicts as fallout>
- **Causes (as shown):** <prior events>
```

## Timeline and knowledge sheets

**Timeline:** absolute dates only when the text states them (or unambiguous references — seasons, festivals anchor relative modes). Record per chapter: span, sequence_index, and any in-text date references as anchors. Never average vagueness into invented dates.

**Knowledge ledger:** load-bearing facts only (secrets, crimes, identities, deaths): who knows, learned at which chapter/order, source (witnessed / told / inferred). Mark dramatic-irony asymmetries (reader knows, character doesn't) — these are audit gold.

## Long-manuscript strategy

For 80k+ words:

1. **Two-pass extraction:** pass one — chapter records only (fast, structural); pass two — entity extraction from chapter records' notes.
2. **Batch by movement:** import in arcs of 10–15 chapters; verify batch records before proceeding; report batch progress.
3. **Character triage:** full records for named-and-active; stub records (name + first appearance) for one-scene figures; promote stubs later if they recur.
4. **Consistency sweep at the end:** after extraction, cross-check statuses/descriptions across chapters; flag contradictions as a batch, not mid-stream.

## Nonlinear and unreliable-narrator adaptations

- **Nonlinear drafts:** record both the text's chapter order and the reconstructed story-time order (marked inferred where reconstruction is interpretive); knowledge ledger keys to story-time, not reading order.
- **Unreliable narrators:** record what the text *asserts* and what other textual evidence *contradicts*; flag claims-vs-evidence gaps — never silently take the narrator's word as canon.
- **Documents/letters within the text:** extract as events with in-world provenance noted; their contents enter knowledge only for characters who read them (on-page evidence).

## Import report template

```markdown
# Import Report — <project> — <date>

**Source:** <files, word count> **Scope:** <chapters imported>
**Prose status:** untouched (records only)

**Extracted:**
| Entity | Count | Notes |
|---|---|---|
| Chapters | n | incl. n POV-labeled |
| Characters | n (n stubs) | aliases reconciled: <list> |
| Relationships | n | |
| Plotlines | n (n open) | |
| Events | n | |
| World rules | n | |
| Open setups | n | |

**Timeline:** <absolute / relative — anchors used>
**Knowledge ledger:** n load-bearing facts tracked

**Flags (in-source, unresolved):**
- <contradiction> (ch-X vs ch-Y) — awaiting user adjudication
- <ambiguous death / status> — recorded as <status>, cite attached

**Suggested next steps:** audit / continue / targeted revision
```
