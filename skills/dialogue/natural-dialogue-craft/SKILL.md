---
name: natural-dialogue-craft
description: >
  Crafts natural spoken conversation: realistic turn-taking, interruptions, silence,
  half-finished sentences, mishearing, small talk that carries freight, and removing
  "As you know" exposition, speechifying, and tidy serve-and-return patterns. Use
  when dialogue reads stilted, expository, too articulate, or too equal, or when a
  user asks for dialogue that sounds like real people talking. Every exchange must
  still serve the scene's purpose. Not for what conversations are about beneath the
  words (use dialogue-subtext-conflict), staging 3+ speakers (use
  group-conversation-staging), or accent/dialect rendering (use
  dialect-multilingual-speech).
---

# Natural Dialogue Craft

Owns the mechanics of speech as it is actually spoken — halting, oblique, interrupted, responsive to who is in the room and what just happened — as opposed to dialogue as tidy written exchange. Real talk is inefficient: people talk past each other, answer the wrong question, trail off, repeat themselves, and leave the important thing unsaid. This skill installs those mechanics while keeping every exchange load-bearing for the scene.

## When to use

- When drafting or revising any dialogue-heavy scene (`execution`, `modification`).
- When dialogue reads stilted, too on-the-nose, too articulate, or symmetrical — "nobody talks like this" (`analysis`, `audit`).
- When a user asks for dialogue that "sounds real", with interruption, silence, and natural messiness (`execution`).

**When not to use:** Hand off subtext, argument strategy, and what the conversation is *for* to `$dialogue-subtext-conflict`, scenes with 3+ speakers to `$group-conversation-staging`, and accent/dialect/multilingual rendering to `$dialect-multilingual-speech`.

## Inputs and project memory

- **Read first (when a project exists):** the scene's context (what happened immediately before — emotional carry-in), participating characters' records and voice fingerprints (`STYLE-GUIDE.md`), `indexes/knowledge.json` (who knows what — the most common exposition sin is characters telling each other known facts), `indexes/relationships.json` (power and intimacy shape speech).
- **Write / update:** prose under approved `execution`/`modification`; dialogue notes in `revisions/notes-*.md`.
- **Never:** let a character state what both speakers already know for the reader's benefit — that is the "As you know" sin and it is always a structural problem (the information belongs in narration, action, or a scene where it is genuinely new).

## Workflow

1. **Define the exchange's job before writing a line.** Every conversation changes something: information moves, a relationship shifts, a decision forms, tension rises. Name the delta; dialogue that changes nothing is a candidate for cutting regardless of how natural it sounds.
2. **Set the speech conditions.** Who is present (power, intimacy, audience), where (private/public — public speech is guarded), when (time pressure, tiredness), and what each speaker wants from the exchange. These conditions govern everything: the same person speaks differently to their boss, their child, and a stranger at a funeral.
3. **Write the flow, then roughen it.** Draft the exchange's logical spine, then apply spoken-speech mechanics: contractions; fragments; answers to the wrong question; trailing off; restarting; overlapping speech; verbal fillers *in moderation* (a "well" or "anyway" placed for character, not sprinkled as grit); mishearing that redirects.
4. **Break the serve-and-return symmetry.** Real exchanges are asymmetric: one person monologues while the other goes quiet; a question lands unanswered because the answerer is looking at something; a subject is dropped mid-thread and picked up later. Vary line lengths dramatically; let one speech run and unravel while another is three words.
5. **Deploy silence and avoidance as speech.** The most powerful line is often no line: a character turning to the window, refilling a glass, answering a different question. Render beats (physical action between lines) sparingly and meaningfully — every beat is a punctuation decision about time and pressure.
6. **Move exposition off the tongues of the informed.** Audit every information transfer: if both speakers know the fact, it must not be spoken (recast into action, narration, or a scene with someone who genuinely doesn't know). If one knows and one doesn't, make the telling *cost* something or *mean* something (a confession, a warning, a trap).
7. **Check the exits and entries.** Conversations should start mid-momentum (after the greeting, or breaking into one) and end before everything is resolved — people leave conversations with things unsaid. Entering late and leaving early are the two oldest dialogue efficiencies, and both are usually correct.
8. **Read aloud and re-voice.** Final pass: read the exchange as each character; catch lines no human would say (lexicon violations, impossible syntax under the scene's pressure) and lines that exist only to inform the reader. Route persistent voice problems to `$voice-differentiation`.

## Craft principles and decision rules

- **Dialogue is action.** Every line is a move in a transaction: to get, to deflect, to wound, to soothe, to test. If a line makes no move, it is filler — cut or give it a move.
- **People are bad at saying the thing.** The gap between what a character needs to say and what they actually say is where character lives. Let them approach the real subject sideways, flinch, and retreat — the retreat is the beat.
- **Interruption reveals power.** Who finishes whose sentences, who talks over whom, who gets cut off without redress — this maps the relationship better than any description. Use interruptions deliberately as relationship data.
- **Miscommunication is engine, not accident.** Characters hear through their own preoccupations: a neutral question heard as accusation, comfort heard as pity. Design mishearings from established psychology (`$human-emotional-realism`), not randomly.
- **Small talk is rarely small.** Weather, food, and logistics are the surface under which real transactions occur ("You eating?" is not about food). Write the mundane lines while the real exchange happens underneath — routing for that belongs to `$dialogue-subtext-conflict`, but naturalism's job is making the surface convincing.
- **Speech is register-flexible by audience.** The same character code-switches: looser at home, guarded at work, clipped under fear. Encode flex rules in the voice fingerprint; uniform speech across audiences is robotic.
- **Exposition must be contested.** When information must travel via dialogue, make it contested: the teller resists, the hearer disbelieves, the telling costs. An undisputed information delivery is a news bulletin, not a scene.

## Gotchas

- **"As you know" exposition** -> characters explaining shared history or facts to each other ("As you know, brother, our father died in the mine") -> cut; move the fact to narration or action, or bring in someone who genuinely doesn't know; if the fact must be spoken, make the telling charged.
- **The speechified monologue** -> a character delivering three polished paragraphs of backstory or philosophy -> break it: listeners interrupt, the speaker loses the thread, or the monologue gets cut off at the revealing moment.
- **Symmetric wit** -> every line answered with equal cleverness -> assign speed by character; most speakers should be slower, duller, or quieter than the novel's designated talkers.
- **Beat-padding** -> an action beat after every line of dialogue (he sighed, she crossed her arms) -> beats are punctuation for pressure; use where time must pass or attention must shift, not as default seasoning.
- **Overheard exposition by phone** -> the "call Mom" scene where a character recaps plot for the reader's benefit -> replace with the scene that actually matters, or make the recap contested and costly.
- **Greeting-and-goodbye fidelity** -> scenes that begin with hellos and end with goodbyes -> cut both: enter late, leave early; the reader fills the ceremony.
- **Realism over readability** -> transcribing speech so faithfully (every um, half-word, and tangent) that the scene becomes unreadable -> natural dialogue is *shaped* speech: the illusion of spontaneity with the fat trimmed; keep roughness where it characterises, cut where it merely clerks.

## Verification

- **Automated (when Python is available):**
  ```bash
  python3 scripts/prose-audit.py <target>
  ```
  Review dialogue-adjacent flags (uniform beats, tidy constructions); treat as leads, judged in context.
- **Manual fallback checklist:**
  - Every exchange has a named delta (what changed because it happened).
  - No character speaks a fact both parties already know; exposition is contested or relocated.
  - Line lengths asymmetric; serve-and-return broken at least once per substantial exchange.
  - Silence, interruption, and avoidance used as speech; beats meaningful, not default.
  - Each speaker obeys their voice fingerprint and flex rules; blind attribution holds.
  - Scene starts mid-momentum and exits before full resolution (unless the full resolution *is* the scene's event).
  - Read-aloud pass complete; no impossible-under-pressure lines remain.

## Resources

- Read [references/spoken-speech-mechanics.md](references/spoken-speech-mechanics.md) when you need the full mechanics repertoire (interruption notation, overlap, trailing, repair), a stilted-dialogue repair procedure, or guidance on balancing realism against readability for a specific register.

## Related skills

- `$dialogue-subtext-conflict`: Owns what the conversation is about beneath its surface — arguments, negotiations, confessions.
- `$group-conversation-staging`: Owns 3+ speaker scenes, blocking, and turn management.
- `$dialect-multilingual-speech`: Owns accent, dialect, code-switching, and non-English speech rendering.
- `$voice-differentiation`: Owns the per-character fingerprints dialogue must obey.
- `$human-emotional-realism`: Owns the psychology that mishearings and deflections arise from.
- `$knowledge-state-tracking`: Owns who-knows-what, the ledger that exposition sins violate.
