---
name: interiority-free-indirect
description: >
  Crafts interior life on the page: free indirect discourse, interior monologue,
  psychic-distance shifts, associative memory, and stream of consciousness — rendered
  in the character's own idiom rather than the narrator's. Use when a scene needs
  deeper access to a viewpoint mind, when narration reads as generic or ventriloquised,
  or when a user asks for more interiority. Calibrates distance along the
  objective-to-deep continuum and keeps thought shaped like thought. Not for dialogue
  mechanics (use natural-dialogue-craft), unreliable-narrator design (use
  character-pov-reliability), or POV rotation architecture (use multi-pov-architecture).
---

# Interiority & Free Indirect Discourse

Owns the rendering of minds: how a novel moves a reader from watching a character to inhabiting one. Free indirect discourse — narration sliding into the character's idiom without quotation marks or announcement — is the instrument; psychic distance is the control surface; associative memory and thought-shape are the materials. The discipline is that thought on the page must sound like *this* mind thinking, under *this* pressure — not like prose observing a person from the outside.

## When to use

- When drafting or deepening interior passages: thought, perception, memory, self-deception, rationalisation (`execution`, `modification`).
- When narration reads flat, generic, or like a camera observing — and the scene needs the character's mind in the telling (`analysis` → approved `modification`).
- When designing stream-of-consciousness passages or controlled associative memory sequences (`creation`, `execution`).

**When not to use:** Hand off dialogue to `$natural-dialogue-craft`, narrator design and unreliability to `$character-pov-reliability`, POV-rotation structure to `$multi-pov-architecture`, and voice *fingerprints* across a cast to `$voice-differentiation` (this skill applies them to a single mind's interior).

## Inputs and project memory

- **Read first (when a project exists):** the target scene, the viewpoint character's record (`characters/active/char-*.md` — psychology, verbal habits, current knowledge), `indexes/knowledge.json` (the mind may only think what it knows), `STYLE-GUIDE.md` (narration contract, tense), and the preceding chapter (emotional continuity: what this mind just lived through).
- **Write / update:** prose under approved `execution`/`modification`; interiority notes in `revisions/notes-*.md`; emotional-state updates in character records if the scene changes the character's baseline.
- **Never:** let the interior exceed the character's knowledge perimeter — thought is knowledge-bound (`$knowledge-state-tracking`).

## Workflow

1. **Establish the mind's current state.** Before writing interiority, fix what this character knows, wants, fears, and just experienced (emotional continuity from the previous scene). Interiority without state is wallpaper; the same event produces different thought depending on whether the mind is vigilant, exhausted, or rehearsing a lie.
2. **Choose the psychic distance.** Place the passage on the continuum — external report → external with colouring → close third with idiom → free indirect → interior monologue → stream of consciousness — and decide the scene's home position and permitted movements. Distance should move for reasons: crisis pulls closer, control pushes out.
3. **Render free indirect by the character's rules.** Convert narrated perception into the character's idiom: their lexicon, their syntax under stress, their evasions and self-interruptions. The test: delete the dialogue attribution and the thought tags — the passage should still read as *this person*. Exclamations and questions may drop into narration uncased ("Where had the money gone, then. Somewhere ordinary, surely.").
4. **Shape thought like thought.** Real cognition loops, deflects, bargains, and loses the thread: use self-correction, denial that reveals, rehearsal of future conversations, attention lock (the mind returning to one detail), and the thing not thought about pressing at the edge. Avoid essay-in-the-head: thought is fragmented, self-serving, and often wrong.
5. **Wire memory associatively.** Memory enters through triggers available in the scene (a smell, a phrase, a gesture) — not through narrator decision. The association reveals the mind's preoccupations; what the memory *fails* to reach is as telling as what it finds. Keep flashbacks' facts consistent with `indexes/timeline.json`.
6. **Calibrate the stream.** Full stream of consciousness is a high-cost device: use for defined passages (crisis, dissolution, drugged or dreaming states), keep anchors (sensory returns, body position) so the reader can re-surface, and make the associations traceable. For most novels, free indirect with monologue bursts is the workhorse; reserve stream for its earned moments.
7. **Maintain the narration/dialogue wall.** Interior idiom may colour narration (it is the mind's own telling), but other characters' dialogue keeps their voices. Verify a drafted passage doesn't lend the viewpoint's wit or lexicon to another speaker's mouth.
8. **Check emotional continuity at exit.** The scene's interiority should leave the character changed in a trackable way (a decision, a suppressed truth, a new fear); record the delta in the chapter record so the next scene inherits the state.

## Craft principles and decision rules

- **Interiority is drama, not description.** A mind in the scene must be *doing* something: deciding, avoiding, lying to itself, rehearsing. Thought that only annotates the action ("she was nervous as she waited") adds distance, not depth — replace with the specific shape of the nervousness.
- **The idiom is the intimacy.** Free indirect works when narration borrows the character's word-hoard — the plainspoken farmer thinks in weather and labour, the hypochondriac in symptoms. Borrowing *vocabulary* is what closes distance; borrowing only *attention* leaves the reader at arm's length.
- **Self-deception is the deepest vein.** Minds lie: rationalisation, minimisation, rehearsals of imaginary arguments, certainty about other people's motives. Render the lie in its own logic — the reader sees through it because the text stays inside it, not because narration winks.
- **Movement is meaning.** A single scene can travel the continuum — objective wide shot, then sudden plunge into free indirect at the wound — and the plunge is the emphasis. But land the movement: arbitrary drifting in and out reads as error, not music.
- **Thought obeys the knowledge ledger.** A mind cannot think a fact it hasn't learned; suspicion is rendered as suspicion (wrong specifics), not as secret knowledge. Check `indexes/knowledge.json` before deep interiority on secondary characters.
- **Fragmentation is a dosage drug.** Fragments, run-ons, and missing punctuation express pressure — in doses. A chapter of unrelieved fragmentation is unreadable; use pressure-syntax at peaks and reconstructive syntax after them.
- **Memory is an event, not a flashback default.** Ask whether the memory changes the present scene (a decision shifts, a lie hardens). If it only informs the reader, convert to a brief trace (a phrase, an image) and move on.

## Gotchas

- **Essay-in-the-head** -> characters thinking in tidy paragraphs with topic sentences -> rewrite as loops, bargains, and interruptions; break the logic where a real mind would lose it.
- **Ventriloquised narrator** -> interiority in the author's clever register rather than the character's -> strip the passages to content, re-render in the character's lexicon and syntax; verify with the tag-deletion test.
- **Omniscient leak** -> the mind thinking facts it hasn't learned -> check `indexes/knowledge.json`; convert secret knowledge into misreading (suspicion with wrong specifics).
- **Uniform depth** -> every scene at maximum psychic distance -> fatigue; set the scene's home distance and move for reasons; wide shots are legitimate and make the plunges mean.
- **Stream without anchors** -> full flow with no sensory or positional returns -> add re-surfacing anchors (a recurring external sound, body sensation) so the reader can re-enter the world.
- **Memory as detour** -> flashbacks that stop the scene's clock without changing anything -> cut or compress to a trace; if the memory must inform the reader, find the scene where it can *do* something.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/prose-audit.py <target>
  ```
  No knowledge-perimeter violations in interior passages; slop flags reviewed for interiority sections (generic emotion is the common leak).
- **Manual fallback checklist:**
  - Tag-deletion test passed: passages read as the character without attribution.
  - Psychic distance chosen per scene, with movement that has reasons.
  - Thought shaped (loops, deflections, rehearsal) — no essay-in-the-head.
  - Memory entries triggered associatively and consistent with the timeline.
  - Knowledge perimeter respected; suspicion rendered as suspicion.
  - Emotional delta recorded; next scene inherits the state.

## Resources

- Read [references/psychic-distance-guide.md](references/psychic-distance-guide.md) when calibrating the distance continuum for a specific scene, building stream-of-consciousness passages, or converting flat narration into free indirect discourse.

## Related skills

- `$voice-differentiation`: Owns the voice fingerprints this skill applies to a single mind's interior.
- `$character-pov-reliability`: Owns narrator design and unreliability governing what interiority may mislead.
- `$multi-pov-architecture`: Owns the rotation structure across multiple minds.
- `$knowledge-state-tracking`: Owns the knowledge perimeter interiority must obey.
- `$human-emotional-realism`: Owns the psychology that thought-shape must honour.
- `$timeline-chronology`: Owns the timeline facts memory and flashback must respect.
