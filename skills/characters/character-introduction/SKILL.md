---
name: character-introduction
description: >
  Plans and executes a character's transition from planned or unintroduced status
  into active manuscript presence. Manages first mention versus actual physical
  entrance, narrative function, entrance circumstances, initial reader impression,
  information revealed versus withheld, relationship anchoring, subtle foreshadowing,
  and lifecycle synchronization in project indexes. Use when bringing a planned
  character into a chapter for the first time or auditing premature mentions. Not
  for inventing a character from scratch (use character-creation), full prose style
  drafting (use prose-craft-composition), or returning an absent character after a
  long gap (use character-disappearance-return).
---

# Character Introduction

Stages a character's arrival in the manuscript so the reader grasps immediately who they are in the room, how they disrupt or anchor existing relationships, and what questions they open—while strictly separating off-page mentions from actual physical entrances in project continuity.

## When to use

- Use when introducing a `planned` or `unintroduced` character into a chapter or scene for the first time (`introduction` operation).
- Use when deciding whether a character should be mentioned in earlier chapters before walking on page.
- Use when revising a flat, overloaded, or forgettable character entrance that dumps biography instead of creating immediate presence.

**When not to use:** Hand off inventing the character's core profile and ID to `$character-creation`, returning a previously active character after absence to `$character-disappearance-return`, long-term clue tracking to `$foreshadowing-payoff-ledger`, and full chapter prose craft to `$prose-craft-composition`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, the target `characters/active/char-*.md`, `indexes/characters.json`, `indexes/timeline.json` (target chapter `timeline_order`), `indexes/setups.json` (any setups tied to the character), `relationships/rel-*.md` for characters already in the scene, and the preceding chapter (`manuscript/chapters/ch-*.md`) for tone and pacing.
- **Write / update (only after entrance is drafted or canonically slotted, never during pure brainstorming):**
  - Update `characters/active/char-*.md`: fill `## Narrative function` (entrance circumstances, initial impression, revealed vs withheld), update frontmatter (`first_mention_chapter`, `introduction_chapter`, `last_appearance_chapter`, `current_location`, `status: "introduced"` or `"active"`), and append a row to `## Lifecycle & history log`.
  - Sync `indexes/characters.json` with `status`, `first_mention_chapter`, `introduction_chapter`, `introduction_order`, `last_appearance_chapter`, and `current_location`.
  - Update `indexes/timeline.json` (`present_characters`) and `revisions/change-log.md`.

## Workflow

1. **Verify lifecycle preconditions.** Check `indexes/characters.json` to confirm the character's current status is `planned` or `unintroduced`. If already `active`, `absent`, `missing`, or `confirmed_dead`, stop—this is not a first introduction (route to `$character-disappearance-return` or `$character-death-legacy`).
2. **Separate first mention from physical entrance.**
   - If the character is only *named, rumored, or glimpsed in a photo/letter* in an earlier chapter, record `first_mention_chapter` while keeping `status: "unintroduced"` and `introduction_chapter: null`.
   - Advance `status` to `"introduced"` (and `"active"` once participating across scenes) *only* when the character physically enters the narrative timeline (or speaks live on page in a real-time call/broadcast).
3. **Design the entrance brief.** Define five explicit decisions before drafting:
   - **Entrance action:** What the character is actively doing—or interrupting—the moment the POV perceives them.
   - **Initial reader impression:** The first emotional read (warmth, unease, competence, irritation, curiosity) and whether it is *aligned* with their real nature or a deliberate social mask.
   - **Information budget (reveal vs withhold):** 2–3 concrete details revealed immediately (one physical/sensory anchor, immediate social role, one telling behavioral cue) versus backstory, secrets, and motives strictly held back for later chapters.
   - **Relationship anchor:** How at least one established character reacts to their arrival (body language, hesitation, familiarity, deference, annoyance).
   - **Subtle future hook:** If the character carries a major future arc (e.g., future betrayal, romance, hidden kinship), seed one ordinary, plausibly benign detail now rather than flashing neon suspicion.
4. **Calibrate to POV and pacing.** Filter every observed detail through the active POV character's attention and vocabulary (`STYLE-GUIDE.md`). A tired surgeon notices posture and skin tone; an anxious teenager notices clothes and status markers.
5. **Execute or integrate into scene.** Draft the entrance beats (pairing with `$prose-craft-composition` and `$natural-dialogue-craft` if in `execution` mode) so the character alters the scene's energy rather than pausing it for a profile card.
6. **Synchronize project records.** Update `characters/active/char-*.md`, `indexes/characters.json`, `indexes/timeline.json` (`present_characters`), and any linked setup in `indexes/setups.json` if an entrance foreshadowing detail was planted.

## Craft principles and decision rules

- **Action before inventory.** A character introduced mid-decision—arguing with a delivery driver, quietly moving a fragile vase away from a drunk guest, failing to unlock a jammed locker—imprints faster than three paragraphs describing their cheekbones, height, and childhood.
- **Use contrast between expectation and arrival.** If earlier chapters planted `first_mention_chapter` rumors ("everyone says Uncle Tomas is a saint"), let his physical entrance complicate that expectation subtly (sharp eyes, impatient fingers, an unexpectedly dry joke).
- **Respect the reader's working memory.** Introducing more than two new named characters in one scene blurs identity unless each owns a sharply distinct sensory anchor, social role, and immediate stake in the room.
- **Withholding builds magnetism.** Holding back a character's true agenda, past wound, or full affiliation creates forward pull. A character who explains their whole life story during their entrance leaves the reader nowhere to discover them.
- **Avoid the "suspicious future traitor" tell.** When introducing a character destined to betray the protagonist later, do *not* give them cold smiles, lingering shadows, or cryptic ominous lines on page one. Anchor them first in genuine usefulness, charm, shared humor, or earned trust so the later turn actually hurts.

### Entrance strategy chooser

| Narrative need | Best entrance mode | What to reveal | What to withhold |
|----------------|--------------------|----------------|------------------|
| **Future confidant or slow-burn bond** | Shared mundane friction or quiet competence under pressure | Reliability, distinct cadence, one small vulnerability | Deep backstory, hidden loyalties |
| **Hidden antagonist / future betrayer** | Helpful, legible, slightly unremarkable or genuinely warm | Authentic shared goal, subtle boundary or small white lie | True allegiance, secret leverage |
| **Catalyst / disruptor** | Interrupts an established routine or power balance | Immediate provocation, physical/social signature | Full motive behind the disruption |
| **Long-awaited figure (pre-mentioned)** | Enters undercutting or reframing earlier rumors | One detail confirming the legend, one detail contradicting it | What really happened during their off-page past |

## Gotchas

- **Pre-introduction appearance bug** -> having a character act or speak in Chapter 2 while `introduction_chapter` says Chapter 4 (or never updating `status` from `unintroduced`) -> fails continuity auditing; verify `timeline_order` of first actual presence matches `introduction_order`.
- **Conflating mention with entrance** -> marking `status: "introduced"` when someone merely mentions the character over dinner -> causes later chapters to treat an unmet stranger as already introduced; use `first_mention_chapter` for mentions and reserve `introduction_chapter` for physical entrance.
- **The resume-dump entrance** -> freezing a scene for four paragraphs of eye color, clothing catalog, career summary, and tragic history -> kills momentum; distribute biography across Chapters 4–8 and keep the entrance to 2–3 sharp anchors.
- **Telegraphing the endgame twist** -> giving a future villain ominous lighting or unmotivated malice on introduction -> destroys suspense and insults the reader; make the first impression serve the *present* chapter honestly.
- **POV-breaking physical description** -> describing a newcomer's secret scar, hidden motive, or features the POV character could not see from across a dim room -> violates limited POV and `indexes/knowledge.json`.
- **Untracked flashback introductions** -> introducing a character first inside a flashback (`is_flashback: true`) without noting whether the reader met them before their present-timeline entrance -> record both `introduction_chapter` (reading sequence) and `introduction_order` (chronological order) accurately in `indexes/characters.json`.

## Verification

- **Automated (when Python and a NOVELFORGE project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/timeline-check.py <project-dir>
  ```
  Confirm zero pre-introduction appearance errors, valid `status` (`introduced` or `active`), accurate `introduction_chapter` and `introduction_order`, and clean `present_characters` sync in `indexes/timeline.json`.
- **Manual fallback checklist:**
  - `first_mention_chapter` (if any) is strictly distinct from `introduction_chapter`.
  - Character's physical anchors match `characters/active/char-*.md` with zero contradictions.
  - At least one existing character reacts to or frames the newcomer's arrival.
  - Information withheld list is respected—no premature exposition dump.
  - `## Lifecycle & history log` in `char-*.md` records the entrance milestone.

## Related skills

- `$character-creation`: Creates the character profile and `char-*` ID prior to introduction.
- `$character-disappearance-return`: Handles re-entering a previously introduced character after a prolonged absence.
- `$relationship-architecture`: Records the newly active bond anchored during the entrance.
- `$foreshadowing-payoff-ledger`: Logs subtle entrance details intended to pay off in later chapters.
- `$prose-craft-composition`: Executes publication-grade prose for the actual entrance scene.
