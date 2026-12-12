# Epistemic Ledger Patterns (`indexes/knowledge.json`)

## Contents

- [Canonical JSON entry structure](#canonical-json-entry-structure)
- [Decomposing compound secrets](#decomposing-compound-secrets)
- [Modeling mistaken beliefs and belief revisions](#modeling-mistaken-beliefs-and-belief-revisions)
- [Delayed discovery cascade pattern](#delayed-discovery-cascade-pattern)
- [Dramatic irony vs withheld mystery](#dramatic-irony-vs-withheld-mystery)
- [Scene-level omniscience audit protocol](#scene-level-omniscience-audit-protocol)

## Canonical JSON entry structure

Each tracked fact in `indexes/knowledge.json` lives inside `facts[]` using stable `sec-*` IDs and controlled `knowledge_epistemic_state` values (`knows`, `suspects`, `mistaken`, `unaware`, `concealing`):

```json
{
  "id": "sec-forged-harbor-manifest",
  "summary": "Marcus forged the October harbor manifest to hide a weapons shipment.",
  "truth_status": "true",
  "canon_status": "canon",
  "reader_knows_at_order": 40,
  "evidence_present": ["doc-october-manifest", "ink-mismatch-ch04"],
  "evidence_concealed": ["original-cargo-stub"],
  "related_plotlines": ["plot-missing-ledger"],
  "character_states": {
    "char-marcus-hale": {
      "state": "concealing",
      "learned_at_order": 5,
      "learned_in_chapter": "backstory",
      "source_channel": "perpetrator",
      "notes": "Actively steers Elena toward blaming the port clerk."
    },
    "char-elena-vance": {
      "state": "mistaken",
      "learned_at_order": 30,
      "learned_in_chapter": "ch-003",
      "source_channel": "misled_by_char-marcus-hale",
      "believed_version": "The port clerk altered the manifest for bribe money.",
      "belief_history": [
        {"order": 10, "state": "unaware", "chapter": "ch-001"},
        {"order": 30, "state": "mistaken", "chapter": "ch-003", "note": "Accepted Marcus's cover story"}
      ]
    },
    "char-tomas-reed": {
      "state": "suspects",
      "learned_at_order": 40,
      "learned_in_chapter": "ch-004",
      "source_channel": "inspected_ink_blot_in_customs_office",
      "notes": "Knows the manifest is forged; suspects someone with commissioner-level access."
    }
  }
}
```

## Decomposing compound secrets

Never lump a multi-part mystery into a single fact ID when characters uncover pieces at different times. Split by discoverable claim:

| Atomic fact ID | Exact proposition | Why separate it |
|----------------|-------------------|-----------------|
| `sec-manifest-forged` | The October manifest was altered after signing | Investigators can confirm the forgery long before knowing *who* did it |
| `sec-marcus-forged-manifest` | `char-marcus-hale` personally altered the manifest | Prevents an investigator who knows about the forgery from prematurely suspecting Marcus |
| `sec-manifest-motive-extortion` | Marcus forged it because his sister was threatened | Allows a character to learn Marcus's guilt while remaining `mistaken` about his motive |

## Modeling mistaken beliefs and belief revisions

When a character shifts from `mistaken` (or `unaware` / `suspects`) to `knows` at `timeline_order = 80`:

1. Keep the prior phase in `belief_history` with its exact `order` range so auditing Chapters 3–7 still evaluates them under their old false premise.
2. Update top-level `state` to `"knows"` and set `learned_at_order: 80`, `learned_in_chapter: "ch-008"`, and `source_channel` to the exact on-page revelation.
3. Never set `learned_at_order` to an earlier chapter just because the character had a hunch — hunch belongs in `belief_history` under `state: "suspects"`.
4. If a fact itself is genuinely uncertain in-universe (`truth_status: "deliberately_ambiguous"`), record each character's personal conviction (`mistaken` vs `suspects` vs `knows` of their own subjective interpretation) without forcing canonical ground truth.

## Delayed discovery cascade pattern

When a major off-page event occurs at `timeline_order = 120` (for example, `evt-dockside-murder` killing `char-marcus-hale`), build a propagation schedule before writing the next three chapters:

| Character | Location at order 120 | Discovery channel | `learned_at_order` | Behavior before learning |
|-----------|-----------------------|-------------------|-------------------:|--------------------------|
| `char-dock-watchman` | `loc-pier-nine` | Direct witness | 120 | Immediate alarm; notifies harbor police |
| `char-elena-vance` | `loc-precinct-four` | Police dispatch call | 125 | Continues normal investigation until call arrives |
| `char-clara-hale` | `loc-northern-farm` | Sealed letter / courier | 155 | Writes Marcus an ordinary warm letter in Chapter 13 (tragic irony!) |
| `char-antagonist` | `loc-uptown-club` | Hired killer's coded signal | 122 | Quietly destroys linked records before police arrive |

This table turns mechanical continuity discipline into powerful human drama: Clara writing an ordinary letter while the reader already knows Marcus is dead creates organic tragedy without a single melodramatic adjective.

## Dramatic irony vs withheld mystery

Track the delta between `reader_knows_at_order` and the POV character's `learned_at_order`:

- **Dramatic irony (`reader_knows_at_order < pov.learned_at_order`):** Reader sees the bomb under the table; POV walks in calmly. Discipline: do NOT let the POV's narration wink at the reader or feel unexplained foreboding unless an on-page sensory cue justifies it.
- **Fair-play mystery (`reader_knows_at_order == pov.learned_at_order`):** Reader and detective discover evidence simultaneously. Discipline: every clue cited in the deduction must appear in `evidence_present` at an earlier `timeline_order`.
- **Withheld POV secret (`pov.learned_at_order < reader_knows_at_order`):** First-person or tight-third POV conceals something they already know (common in thrillers or retrospective narration). Discipline: never cheat with direct lies in objective third-person; use selective focus, omission, or documented unreliable-narrator framing (`$character-pov-reliability`).

## Scene-level omniscience audit protocol

When reviewing a drafted chapter (especially after a POV switch), run these five line-level probes:

1. **Name & label test:** Does the narration or dialogue call any person, place, or object by a name or role the POV has not yet learned?
2. **Motive-reading test:** Does the POV assert *why* another character did something without observing concrete evidence or guessing explicitly?
3. **Emotional timing test:** Does anyone exhibit grief, relief, anger, or suspicion triggered by an event that has not yet reached them?
4. **Dialogue echo test:** Does Character B repeat phrasing, metaphors, or details from a private conversation Character A had in another chapter?
5. **Counterfactual test:** If you delete the secret from the story temporarily, does every line spoken by an `unaware` character still make total psychological sense? If not, they are leaking authorial knowledge.
