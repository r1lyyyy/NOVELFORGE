---
name: knowledge-state-tracking
description: >
  Maintains per-character epistemology in indexes/knowledge.json, tracking who
  knows, suspects, is mistaken about, is unaware of, or conceals each fact or
  secret, along with learned_at_order, discovery channel, belief shifts, and
  reader awareness. Use when auditing scenes for accidental character omniscience,
  staging delayed discovery of deaths or betrayals, or tracking lies and dramatic
  irony. Not for designing secret psychology (use character-secrets-knowledge)
  or full multi-dimension audits (use continuity-auditing).
---

# Knowledge State Tracking

Prevents accidental character omniscience — the single most pervasive continuity failure in multi-POV and long-form fiction. This skill owns the project's epistemic ledger (`indexes/knowledge.json`), recording exact per-character belief states (`knows`, `suspects`, `mistaken`, `unaware`, `concealing`), chronological acquisition timestamps (`learned_at_order`), how each character learned or inferred a fact, how beliefs evolve or turn out wrong, and when the reader learns the truth (`reader_knows_at_order`).

## When to use

- Before drafting or revising any scene involving secrets, investigations, off-page events, betrayals, hidden identities, or multi-POV handoffs.
- After an off-page death, crime, betrayal, or revelation to model staggered discovery rather than instant telepathic awareness across the cast.
- When auditing a chapter or manuscript for leaked information, premature grief, unprompted suspicion, or broken mystery fair-play.
- Whenever a character lies, withholds evidence, or forms a plausible but wrong hypothesis (`mistaken`).

**When not to use:** Hand off the psychological design of *why* a character keeps secrets or the dramatic staging of confessions to `$character-secrets-knowledge`, clue/red-herring mystery plotting to `$mystery-suspense-intrigue`, and non-epistemic continuity checks (injuries, ages, travel, world rules) to `$continuity-auditing`.

## Inputs and project memory

- **Read first:** `indexes/knowledge.json`, `indexes/timeline.json` (for `timeline_order` and `referenced_secrets_used`), `indexes/events.json` (`information_revealed`, `information_concealed`), and the relevant `characters/*/char-*.md` and `relationships/rel-*.md` (`secrets_between`).
- **Write / update (whenever a scene reveals, conceals, distorts, or corrects information):**
  - `indexes/knowledge.json` (`facts[]` with `character_states`, `learned_at_order`, `learned_in_chapter`, `source_channel`, `belief_history`, `reader_knows_at_order`).
  - `indexes/timeline.json` (`referenced_secrets_used` on the drafted chapter entry).
  - `indexes/events.json` (`information_revealed` and `information_concealed`).
  - `relationships/rel-*.md` + `indexes/relationships.json` (`secrets_between` when asymmetry shifts a relationship).

## Workflow

1. **Snapshot the POV and scene epistemic boundary.** Before drafting or auditing a chapter at `timeline_order = T`, filter `indexes/knowledge.json` for every character present in the scene. Split facts into four active buckets at `T`: `knows` (`learned_at_order <= T`), `suspects`, `mistaken` (with exact false belief recorded), and `unaware` (strictly off-limits).
2. **Enforce strict epistemic discipline on prose.** Inspect dialogue, interior monologue, word choice, emotional reactions, and physical micro-behaviors:
   - An `unaware` character cannot flinch at a clue's true meaning, avoid a traitor prematurely, or mourn an off-page death before receiving word.
   - A `mistaken` character must act consistently on their *wrong* theory until new evidence overturns it.
   - A `concealing` character behaves with asymmetric tension (deflection, careful phrasing, selective honesty) without silently broadcasting the secret to unaware listeners.
3. **Model every information transfer explicitly.** Information never teleports between chapters or POVs. Whenever a character's state changes (`unaware -> suspects`, `suspects -> knows`, `mistaken -> knows`, `knows -> concealing`), record:
   - `learned_at_order` (matching the event's `timeline_order`).
   - `learned_in_chapter` and `event_id`.
   - `source_channel` (witnessed directly, told by `char-*`, read document, overheard, deduced from specific evidence).
   - Prior belief archived in `belief_history` (never overwrite history without a trace).
4. **Separate reader awareness from character awareness.** Track `reader_knows_at_order` independently so dramatic irony (reader knows, POV unaware) and withheld mystery (character knows/conceals, reader unaware) stay razor-sharp across chapters.
5. **Propagate delayed discovery cascades.** After major off-page events (character death, arrest, betrayal, destruction of a place), enumerate every connected character and map *when* and *how* each one will actually hear about it — leaving distant or isolated characters explicitly `unaware` or `mistaken` until a courier, call, letter, or witness reaches them.
6. **Sync and verify.** Update `indexes/knowledge.json` and `indexes/timeline.json` (`referenced_secrets_used`), then run `scripts/continuity-audit.py` to catch any `learned_at_order > chapter.timeline_order` leaks.

## Epistemic states and audit rules

| `epistemic_state` | Meaning | Allowed prose behavior | Common omniscience leak |
|-------------------|---------|------------------------|-------------------------|
| `knows` | Character holds the verified or accepted truth (`learned_at_order <= T`) | May act, plan, confront, or grieve directly | Knowing extra details beyond what their `source_channel` actually conveyed |
| `suspects` | Character holds an unconfirmed hypothesis based on partial clues | May probe, hesitate, test, or hedge | Acting with 100% certainty or naming facts they had no clue to infer |
| `mistaken` | Character believes a specific falsehood (`believed_version` recorded) | Acts logically *from the false premise* | Accidentally behaving as if they secretly know the real truth |
| `unaware` | Character has zero access to the fact at `timeline_order = T` | Must behave completely untouched by the fact | Telepathic dread, unearned suspicion, or "convenient" phrasing echoing another POV |
| `concealing` | Character knows the fact and deliberately hides or distorts it | Controlled evasion, cover stories, guarded micro-reactions | Accidentally letting an unaware POV "read their mind" without observable tell |

### Craft principles for epistemic realism

- **Granular partial knowledge beats binary truth.** Real people rarely know a secret whole. Split compound secrets into distinct facts (`sec-ledger-forged` vs `sec-marcus-forged-ledger`) so Character A can know the ledger is fake while still being `mistaken` about who forged it.
- **Channel determines fidelity.** Hearing a rumor third-hand delivers a distorted version (`mistaken` or `suspects`), not the exact transcript witnessed by another POV two chapters ago.
- **POV vocabulary reflects POV knowledge.** Even third-person limited narration must never borrow names, labels, or motives known only to another POV (e.g., calling an unnamed stranger "the assassin" before the POV has reason to suspect them).

## Gotchas

- **Cross-POV bleed (narrator forgets which head it is in)** -> POV B subconsciously references an object, motive, or off-page conversation only POV A witnessed in the previous chapter -> run a per-scene fact whitelist from `indexes/knowledge.json` before drafting POV B.
- **Telepathic grief or alarm after an off-page death** -> surviving characters show up mourning or suspicious before any witness, letter, or news could reach them -> check `learned_at_order` and travel/communication lag for every survivor after an off-page event.
- **Binary secret modeling hiding partial truth** -> marking a character `knows` on a giant compound secret causes them to blurt out the culprit's name when they only found the murder weapon -> decompose compound secrets into atomic `sec-*` entries.
- **Overwriting mistaken beliefs when truth arrives** -> erasing a character's old `mistaken` state breaks audits of earlier chapters where they acted on that error -> keep chronological transitions in `belief_history` (or record `learned_at_order` alongside prior belief window).
- **Forgetting `referenced_secrets_used` in `indexes/timeline.json`** -> `scripts/continuity-audit.py` cannot verify chapter-level epistemic legality if the chapter doesn't list secrets referenced -> update `referenced_secrets_used` whenever a chapter relies on a tracked `sec-*` fact.

## Verification

- **Automated (when Python is available):** Run `python3 scripts/continuity-audit.py <project-dir>` and `python3 scripts/validate-project.py <project-dir> --strict`. Confirm zero epistemic omniscience violations (`learned_at_order > chapter.timeline_order`) and valid `knowledge_epistemic_state` enums.
- **Manual fallback checklist:**
  - List every secret, off-page event, or private motive touched in the chapter.
  - For each speaking/POV character, verify their `state` at the chapter's `timeline_order` permits that thought, line, or reaction.
  - Verify no character reacted to a hidden motive without an observable on-page cue.
  - Verify `reader_knows_at_order` matches what the reader has genuinely been shown on page.

## Resources

- Read `references/epistemic-ledger-patterns.md` for concrete `indexes/knowledge.json` JSON templates, delayed-discovery cascade patterns, and multi-POV dramatic irony examples.

## Related skills

- `$character-secrets-knowledge`: owns the psychological architecture of secrets, unreliable memories, and reveal craft.
- `$continuity-auditing`: integrates epistemic checks into full-manuscript continuity audits.
- `$timeline-chronology`: provides the `timeline_order` backbone and communication/travel lag times that gate discovery.
- `$character-pov-reliability`: manages POV filters, psychic distance, and deliberate unreliable narration.
- `$mystery-suspense-intrigue`: plans fair-play clues, red herrings, and investigative deduction arcs.
