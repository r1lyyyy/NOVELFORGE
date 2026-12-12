---
name: scene-intelligence
description: >
  Designs and diagnoses individual scenes across purpose, POV anchor, spatial
  grounding, emotional carryover, objective, conflict or micro-tension, stakes,
  information delta, relationship shift, atmosphere, pacing, and entry/exit
  momentum—explicitly validating quiet, atmospheric, and transitional scenes when
  purposeful. Use when planning a scene card, fixing a flat or bloated scene, or
  checking what a scene actually accomplishes. Not for drafting finished prose (use
  prose-craft-composition), multi-chapter pacing curves (use pacing-and-tension),
  rewriting an existing scene's sentences (use targeted-scene-chapter-revision), or
  dialogue subtext craft (use dialogue-subtext-conflict).
---

# Scene Intelligence

Owns the internal architecture of a single scene—the fundamental unit where plot, character psychology, atmosphere, and reader experience actually happen on the page. Every scene should earn its real estate by shifting *something* from State A to State B: external position, character knowledge, relational distance, emotional weather, thematic perception, or tonal rhythm. Crucially, this skill rejects the rigid writing-workshop dogma that every scene needs an overt fight or disaster: **quiet, atmospheric, reflective, comedic, and transitional scenes are essential instruments** when designed with conscious purpose.

## When to use

- Planning a scene card (`manuscript/scenes/sc-*.md`) before drafting a chapter (`creation`, `development`).
- Diagnosing why a scene feels saggy, redundant, emotionally disconnected, or artificially melodramatic (`analysis`, `audit`).
- Calibrating entry timing (where to start), the scene's internal turn, and exit momentum (where to cut) (`development`, `modification`).
- Designing a quiet, breathing-room, or transitional scene so it deepens resonance without turning inert (`creation`, `development`).

**When not to use:** Hand off drafting finished prose to `$prose-craft-composition`, chapter-to-chapter macro rhythm to `$pacing-and-tension`, surgical rewrites of already-drafted chapters to `$targeted-scene-chapter-revision`, and spoken-word tension or blocking to `$dialogue-subtext-conflict` and `$group-conversation-staging`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `STYLE-GUIDE.md`, the immediately preceding scene/chapter (for emotional carryover and spatial continuity), relevant `indexes/characters.json` entries (especially `active_injuries`, `current_location`), `indexes/relationships.json`, `indexes/knowledge.json`, and `indexes/setups.json`.
- **Write / update (only when creating/updating scene cards, never during pure analysis):**
  - Create or update `manuscript/scenes/sc-<ch>-<num>.md` (with YAML metadata: `id`, `chapter_id`, `timeline_order`, `pov_character`, `location`, `present_characters`, `scene_type`, `canon_status`).
  - Do not mutate canonical `indexes/` from a speculative scene card (`canon_status: tentative_canon`) until the scene is actually drafted or confirmed as canon.

## Workflow

1. **Check carryover before opening the curtain.** Read the end of each participating character's *previous* on-page appearance. What unresolved emotion, physical injury, fatigue, secret, or preoccupation do they walk into this room carrying?
2. **Identify the scene type and core shift (State A -> State B).** Never force every scene into a "goal -> conflict -> disaster" box. Pick the scene mode that serves the novel's current need:
   - **Dramatic / kinetic scene:** Active opposing objectives clash; tangible plot or status position shifts.
   - **Relational / subtext scene:** Surface activity is ordinary, while trust, affection, resentment, or power subtly recalibrates underneath.
   - **Quiet / atmospheric / aftermath scene:** External plot pauses so emotional cost registers, sensory world deepens, or a character's internal stance shifts silently.
   - **Investigative / revelatory scene:** New information, contradiction, or mystery deepens or reframes understanding.
   - **Transitional / bridge scene:** Compresses travel, elapsed time, or shifting seasons while carrying a crisp tonal or thematic pivot (keep brief and purposeful).
3. **Audit the twelve scene dimensions.** Check each dimension proportionally—not every dimension carries equal weight in every scene, yet ignoring carryover, POV filter, or exit timing weakens almost any scene:
   1. *Purpose / shift* (State A -> State B)
   2. *POV anchor & psychic distance* (whose lens governs perception, and how close?)
   3. *Spatial & temporal grounding* (where, when, weather/light/sound—unless deliberate disorientation)
   4. *Emotional carryover* (what lingers from the prior beat)
   5. *Objective / immediate preoccupation* (even in quiet scenes, a person wants *something*—warmth, silence, distraction, forgiveness)
   6. *Conflict or micro-tension* (overt opposition, internal ambivalence, ticking clock, unspoken elephant, or poignant fragility)
   7. *Stakes* (what matters—emotionally, relationally, or materially—if this moment tilts)
   8. *Emotional movement* (the internal turn or deepening across the scene)
   9. *Information delta* (what POV, other characters, and reader learn—or pointedly *fail* to notice)
   10. *Relationship shift* (micro-movement in `rel-*` trust, distance, or leverage)
   11. *Pacing & atmosphere* (tempo, sensory texture, silence, physical business)
   12. *Entry & exit timing* (enter when tension or atmosphere is already alive; exit before explaining the point)
4. **Verify epistemic and physical honesty.** Cross-check `indexes/knowledge.json` and `indexes/characters.json`: no character acts on knowledge they lack, and active injuries/fatigue constrain physical movement naturally.
5. **Trim throat-clearing and tail-explaining.** Look at the first two paragraphs and last two paragraphs of the scene plan or draft: can the scene open closer to the live pulse and end a beat *earlier* on an image, line, or silence that lets the reader feel the shift?
6. **Record scene card (if planning) or deliver targeted diagnosis (if auditing).**

## Craft principles and decision rules

### Validating quiet, atmospheric, and transitional scenes

A common AI mistake is injecting manufactured bickering, sudden ambushes, or dramatic misunderstandings into quiet chapters because of a naive "every scene needs conflict" rule. Quiet scenes are vital—they prevent emotional numbness, let grief or joy breathe, and make later chaos matter. Evaluate a quiet scene by four genuine standards instead of artificial conflict:

| Test for a quiet scene | Strong quiet scene | Inert filler scene |
|------------------------|--------------------|--------------------|
| **Micro-tension / undercurrent** | Holds unspoken grief, fragile peace, sensory awe, anticipation, or subtle misalignment | Completely flat; nothing is at stake even internally |
| **Specific perception** | Anchored in character-filtered detail (what *this* person notices reveals who they are) | Generic travelogue or interchangeable weather report |
| **Emotional / tonal shift** | Deepens bond, crystallizes dread, lets aftermath settle, or resets tempo deliberately | Repeats an emotional note already fully played in the previous scene |
| **Placement rhythm** | Contrasts deliberately with adjacent high-pressure chapters | Stacks three consecutive low-energy scenes while urgent plot clocks freeze unacknowledged |

### The "Double-Purpose" economy rule

Scenes gain literary density when they carry two simultaneous layers—for example, a logistical errand (buying provisions, repairing a boat, waiting in a clinic) paired with an unspoken relational fracture, a quiet clue plant (`setup-*`), or a physical reminder of an earlier trauma. Avoid single-track "exposition delivery rooms" where two characters sit at a table solely to trade plot updates.

### Entry late, exit sharp (without cliffhanger gimmickry)

- **Entry:** Skip routine greetings, walking down corridors, and ordering coffee unless the ritual itself reveals character power or atmosphere. Ground the reader in *place, body, and live preoccupation* within the opening lines.
- **Exit:** Not every scene needs a shock cliffhanger. Strong exits include an unanswered question, an irrevocable small gesture, an emotional chill, an ironic contrast with the next scene, or a quiet image that crystallizes the shift without stating it outright.

## Gotchas

- **Manufactured conflict in a breather scene** -> Forcing two allies to have a petty, out-of-character argument just to satisfy a "conflict per scene" checklist -> Replace artificial bickering with genuine micro-tension (aftermath exhaustion, unspoken worry, fragile warmth under a looming clock).
- **Zero-delta repetition scene** -> Two characters re-discuss a problem they already agreed on in the previous chapter without new information, emotional shift, or obstacle -> Cut the scene, merge its one useful line elsewhere, or inject a real complication or disagreement.
- **White-room syndrome** -> Characters talk in an ungrounded void with zero physical environment, sensory texture, or blocking -> Anchor every scene in concrete physical space and give characters natural tactile business tied to the setting.
- **Carryover amnesia** -> A character ends Scene 1 devastated or furious and enters Scene 2 briskly cheerful with zero transition -> Explicitly inspect the character's previous scene ending before designing Scene 2's opening beat.
- **The explanatory tail** -> The scene hits its true emotional turn, then lingers for three extra paragraphs summarizing what the character "realized" -> Cut immediately after the resonant gesture, line, or physical shift.

## Verification

- **Automated (when Python and project directory are available):**
  - `python3 scripts/continuity-audit.py <project-dir>` — once drafted, checks POV knowledge boundaries, character presence, and active injury compliance.
- **Manual fallback checklist (aligned with `shared/quality-rubrics/scene-chapter-rubric.md`):**
  - Clear State A -> State B shift (plot, knowledge, emotional weather, relationship, or tonal rhythm).
  - POV anchor clear; zero knowledge leaks against `indexes/knowledge.json`; active injuries respected.
  - Emotional carryover from each character's previous scene is intact.
  - Quiet/atmospheric scenes pass the micro-tension, specificity, and placement-rhythm tests rather than being padded with fake arguments.
  - Scene opens past throat-clearing and exits before over-explaining its own point.

## Related skills

- `$prose-craft-composition`: Turning the scene blueprint into publication-grade prose.
- `$pacing-and-tension`: Placing high-intensity and quiet scenes across a multi-chapter rhythm.
- `$dialogue-subtext-conflict`: Designing unspoken tension inside spoken exchanges.
- `$description-atmosphere-tone`: Sensory immersion and setting mood without purple prose.
- `$targeted-scene-chapter-revision`: Executing localized edits on an already-drafted scene.
- `$knowledge-state-tracking`: Auditing strict character epistemic boundaries inside the scene.
