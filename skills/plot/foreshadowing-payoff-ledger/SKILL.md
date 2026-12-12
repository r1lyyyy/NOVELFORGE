---
name: foreshadowing-payoff-ledger
description: >
  Manages indexes/setups.json for foreshadowing, Chekhov's guns, planted clues,
  thematic callbacks, reader versus character awareness, and subtlety calibration
  so setups feel natural when planted and satisfying when paid off. Use when
  planting early clues, auditing forgotten setups or unearned payoffs, dialing
  down heavy-handed telegraphing, or tracking setup-to-payoff chains across a long
  novel. Not for full whodunit deduction architecture (use mystery-suspense-intrigue),
  engineering twist mechanics (use twists-reversals-reveals), auditing character
  secret omniscience (use knowledge-state-tracking), or symbolic prose imagery (use
  imagery-metaphor-symbolism).
---

# Foreshadowing & Payoff Ledger

Owns the longitudinal bookkeeping and craft calibration of setups and payoffs in `indexes/setups.json`. A novel earns its late surprises, emotional callbacks, and climactic turns by planting quiet causal or thematic seeds early—neither telegraphed with flashing arrows nor pulled from thin air at the last minute. This skill tracks every `setup-*` across its full lifecycle (`planted`, `reinforced`, `paid_off`, `subverted`, `abandoned`) and audits both forgotten plants and unearned payoffs.

## When to use

- Planting foreshadowing for a future betrayal, skill, object, vulnerability, world rule, or emotional turn (`creation`, `introduction`).
- Calibrating subtlety when a clue feels too obvious (spoils the twist) or too obscure (feels like a cheat on payoff) (`development`, `modification`).
- Auditing a draft for forgotten Chekhov's guns, unreinforced long-range plants, or late payoffs lacking prior groundwork (`audit`, `analysis`).
- Marking setups as `paid_off`, `subverted`, or deliberately `abandoned` (`resolution`, `removal`).

**When not to use:** Hand off investigative suspect matrices and fair-play mystery architecture to `$mystery-suspense-intrigue`, twist/reversal design to `$twists-reversals-reveals`, character-by-character secret knowledge audits to `$knowledge-state-tracking`, and figurative motifs or recurring metaphors to `$imagery-metaphor-symbolism`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `indexes/setups.json`, `indexes/plotlines.json`, `indexes/timeline.json`, `indexes/knowledge.json`, and relevant chapters where setups are planted, reinforced, or paid off.
- **Write / update (only for creation/introduction/modification/resolution, never during pure analysis/audit):**
  - Create or update entries in `indexes/setups.json` (`id`: `setup-*`, `description`, `status`, `canon_status`, `planted_chapter`, `planted_order`, `intended_payoff`, `payoff_chapter`, `payoff_order`, `reader_awareness`, `character_awareness`, `subtlety_note`, `related_plotlines`).
  - Link major setups to `plotlines/plot-*.md` (`Related setups/payoffs`) and scene cards (`manuscript/scenes/sc-*.md`) where applicable.
  - Record deliberate abandonment or structural shift of canon setups in `revisions/change-log.md`.

## Workflow

1. **Inspect existing setups and chapter range.** Read `indexes/setups.json` and `indexes/timeline.json` to see what is currently `planted` or `reinforced` and how many chapters have elapsed since each plant.
2. **Classify the setup class.** Identify what kind of promise is being planted:
   - **Causal / tactical setup:** An object, skill, physical weakness, architectural quirk, or world rule that will later decide an outcome.
   - **Psychological / relational setup:** A habit, micro-hesitation, unspoken boundary, or past scar that later explains a dramatic choice or betrayal.
   - **Promise / anticipation setup:** An explicit question, threat, or prophecy the reader expects answered.
   - **Subverted expectation:** A deliberate setup engineered to pay off in an unexpected direction (`status: subverted`) rather than straightforwardly.
3. **Separate reader awareness from character awareness.** Record both fields explicitly in `indexes/setups.json`:
   - What does the *reader* notice (`subliminal`, `noticed_mundane`, `noticed_suspicious`, `explicit_promise`)?
   - What do the *characters* notice (`unnoticed`, `dismissed`, `remembered_by_char-x`, `deliberately_hidden`)?
4. **Calibrate subtlety and double duty.** Ensure every planted detail serves an immediate, organic purpose in its home scene (characterization, humor, atmosphere, routine friction) so it blends naturally into prose instead of hanging like a neon sign.
5. **Plan reinforcement spacing.** For long-range payoffs (15+ chapters away), decide whether the setup needs a light mid-book reinforcement (`status: reinforced`) so the reader remembers its existence without realizing its destination—or whether a single sharp early image carries enough resonance on its own.
6. **Audit bidirectional coverage.**
   - *Forward pass (Orphan check):* Every `planted` or `reinforced` setup approaching the ending must either pay off, subvert intentionally, or be reviewed for deliberate `abandoned` status (never accidentally forgotten).
   - *Backward pass (Unearned-payoff check):* Every major climactic tool, revelation, reversal, or character break in the late chapters must trace backward to at least one `planted_order` strictly earlier than `payoff_order`.
7. **Sync `indexes/setups.json` and run verification.**

## Craft principles and decision rules

### The subtlety calibration spectrum

| Level | Reader experience at plant | Reader experience at payoff | Risk |
|-------|---------------------------|-----------------------------|------|
| **Under-planted (Ghost)** | Invisible or omitted entirely | "Where did that come from?" — feels arbitrary or retconned | Breaks trust; feels like deus ex machina |
| **Camouflaged (Sweet spot for twists)** | Registered as character texture, routine, or minor friction | "Oh—of course! It was right there in Chapter 2" | Requires honest framing and clean detail |
| **Echoed (Sweet spot for emotional/thematic payoffs)** | Recognized as a meaningful motif, habit, or promise | Deep catharsis as an early small moment swells into significance | Over-echoing turns poetic resonance into repetition |
| **Telegraphed (Heavy-handed)** | "The author definitely wants me to notice this knife" | Flat confirmation; zero discovery pleasure | Signals AI/formulaic writing ("she would regret that later") |

### Techniques to camouflage a setup naturally

- **Bury inside action or irritation:** Introduce the crucial key, allergy, or habit while a character is annoyed about something unrelated.
- **Give it an early small payoff:** Use the detail once for a minor, mundane problem early in the novel so the reader considers its narrative job "done"—then bring it back at ten times the stakes later.
- **Disguise via character voice:** Let a biased POV notice the exact fact and dismiss it for an in-character reason (snobbery, affection, fatigue, self-deception).
- **Skip the portentous narrator chime:** Cut closing sentences like *"He didn't know then how much that mistake would cost him"* unless the book's deliberate voice is omniscient folkloric or retrospective memoir (`STYLE-GUIDE.md`).

### Not every detail is a Chekhov's gun

Resist the sterile fallacy that every mentioned object must fire later. Textured worlds contain ordinary background details (a cracked mug, a passing tram, a neighbor's dog) that exist purely for lived-in reality. Register items in `indexes/setups.json` only when they carry **structural narrative intent** (plot, mystery, reversal, character turn, or thematic callback)—not every piece of furniture in a room.

## Gotchas

- **Inverted timeline order** -> A setup's `payoff_order` occurs earlier than or equal to `planted_order` after chapters are reordered -> Always verify `planted_order < payoff_order` in `indexes/setups.json` after structural edits via `continuity-audit.py`.
- **The orphaned gun** -> A conspicuously emphasized object or ominous warning in Chapter 3 is never mentioned again because the plot pivoted in Chapter 11 -> Either trim the heavy emphasis in Chapter 3, pay it off obliquely (`subverted`), or log an explicit editorial cut (`abandoned`) and revise the plant out.
- **Over-explaining the callback** -> At payoff time, the narrator pauses to remind the reader verbatim of Chapter 2's scene -> Trust concrete detail and parallel phrasing; if the plant was memorable or lightly reinforced, the reader's own recognition creates the charge.
- **Confusing foreshadowing with spoiler narration** -> Foreshadowing tells the reader *what will happen* instead of creating conditions that make the eventual outcome resonant -> Plant causes, vulnerabilities, and patterns rather than narrator announcements.
- **Back-patching without ripple checks** -> Adding a late setup into Chapter 2 to earn a Chapter 18 climax accidentally contradicts Chapter 5's knowledge state -> Run `$change-impact-analysis` whenever retroactively planting setups in completed chapters.

## Verification

- **Automated (when Python and project directory are available):**
  - `python3 scripts/validate-project.py <project-dir> --strict` — validates `setup_status` enums (`planted`, `reinforced`, `paid_off`, `subverted`, `abandoned`) and schema keys.
  - `python3 scripts/continuity-audit.py <project-dir>` — detects setups paid off before being planted, setups referencing nonexistent plotlines, and unpaid setups near manuscript completion.
- **Manual fallback checklist:**
  - Every major climax tool, twist, and decisive character break traces back to an earlier `setup-*` entry.
  - Every `planted` setup performs immediate scene-level work (no awkward standalone "clue paragraphs").
  - Long-gap setups (15+ chapters) are either vividly memorable or lightly reinforced.
  - `reader_awareness` and `character_awareness` are tracked separately and match `indexes/knowledge.json`.

## Related skills

- `$twists-reversals-reveals`: Designing the reframing and payoff mechanics built on these setups.
- `$mystery-suspense-intrigue`: Clue taxonomy, red herrings, and fair-play deduction chains.
- `$climaxes-and-resolutions`: Auditing that all core story promises pay off or deliberately stay open by the ending.
- `$imagery-metaphor-symbolism`: Organic thematic motifs and recurring visual echoes.
- `$continuity-auditing`: Running full-project consistency checks across setups, knowledge, and timeline.
