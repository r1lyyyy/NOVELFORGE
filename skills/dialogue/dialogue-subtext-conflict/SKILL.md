---
name: dialogue-subtext-conflict
description: >
  Designs what conversations are actually about beneath their words: arguments,
  confrontations, interrogations, negotiations, flirting, confessions, deception,
  and miscommunication — engineering the real transaction under the spoken surface,
  power dynamics, escalation curves, and the information each side holds. Use when a
  scene must contain a fight, a seduction, a negotiation, an unspoken accusation, or
  a conversation where the important thing is never said directly. Not for speech
  naturalism mechanics (use natural-dialogue-craft), 3+ speaker staging (use
  group-conversation-staging), or physical action conflicts (use scene-intelligence).
---

# Dialogue Subtext & Conflict

Owns the transaction beneath the transaction. A conversation's surface is weather; its substance is the exchange running underneath — leverage tested, affection measured, guilt probed, territory claimed. This skill designs that submerged exchange: what each party wants, holds back, knows, and is willing to spend, and how the spoken lines both carry and conceal it.

## When to use

- When designing or drafting any conversation with stakes beneath the surface: arguments, confrontations, interrogations, negotiations, flirtations, confessions, deceptions (`creation`, `execution`).
- When a scene's dialogue reads correct but inert — words exchanged, nothing transacted (`analysis`, `modification`).
- When a user asks for a conversation where the important thing is never said directly, or for an argument that escalates believably (`execution`).

**When not to use:** Hand off speech mechanics (fragments, interruption, naturalism) to `$natural-dialogue-craft`, crowd staging to `$group-conversation-staging`, and two-character physical/scene-level conflict beyond talk to `$scene-intelligence`.

## Inputs and project memory

- **Read first (when a project exists):** both parties' records (wants, secrets, history), `indexes/relationships.json` (trust, resentment, power balance), `indexes/knowledge.json` (who knows what — subtext is built from knowledge asymmetry), the preceding scenes (what happened between these people last), and the scene's plot job.
- **Write / update:** relationship deltas after the scene (trust, resentment, knowledge changes); prose under approved `execution`/`modification`; knowledge ledger if information moved.
- **Never:** let a character use knowledge they don't have as leverage — a bargain struck with stolen information requires the theft to have happened on the page.

## Workflow

1. **Define the underwater transaction.** For each party, write one line each: what they consciously want from this exchange, what they *actually* want (often incompatible — to win vs to reconnect), what they're willing to say, and what they'll never say. The conversation's design is the collision of these four columns.
2. **Map the leverage.** Who needs this exchange more? Who has the exit option? Who holds information the other lacks? Power asymmetry determines line lengths, who interrupts, who asks questions, who answers them. Leverage can shift mid-scene — the shift is the scene's event.
3. **Choose the surface strategy per party.** How does each pursue the underwater goal *without naming it* (if naming is forbidden by pride, fear, or strategy)? Approaches: probing (questions that test), provocating (baiting a reaction), performing (over-ordinary behaviour), withdrawing (silence as pressure), trading (concessions sequenced), or detonating (naming it — usually a scene turn, not an opening).
4. **Build the escalation curve.** Tension in conversation is not monotonic: it advances and retreats (a joke to recover, a retreat to regroup, an accidental spike, the real fight arriving late). Chart 4–6 pressure moves with at least one de-escalation feint and one accidental escalation — the slip that reveals what strategy was hiding.
5. **Deploy knowledge asymmetry as the engine.** The strongest subtext runs on what one party knows and the other doesn't (or believes falsely): every line reads double. Verify against `indexes/knowledge.json`; the reader should know enough to hear both layers (`$irony-ambiguity-restraint` governs the reader-side gap).
6. **Land the turn.** Every subtext scene needs a moment the transaction changes state: the bluff called, the truth named or refused, an offer accepted, a door closed. The turn may be tiny (a switched-off phone) but must be unmistakable in effect; log the relationship delta it produces.
7. **Keep the surface alive.** While the underwater exchange runs, the surface conversation must be plausible speech (mechanics route to `$natural-dialogue-craft`): the mundane topic, the weather, the dishes — convincing enough that the subtext is something the reader *catches*, not something the prose announces.

## Craft principles and decision rules

- **Subtext is information asymmetry plus forbidden speech.** People speak indirectly when the direct version costs too much: status, safety, love, self-image. Design the cost, and the indirection writes itself.
- **Questions are moves, not requests.** In a loaded conversation, every question is a probe, trap, or offer; every answer is a decision about how much to reveal. Characters who answer questions fully are either trusting or naïve — both are characterizations to use deliberately.
- **The biggest line should be small.** The scene's most important statement usually arrives in the plainest clothes ("It's done, then"), while the surface noise continues. Announcing the turn with performance deflates it.
- **Arguments are about the argument, not the topic.** The dishes are never about the dishes. Choose a real topic for the surface fight that *metaphorises* the underwater one (control expressed through thermostat wars; betrayal through punctuality) — the mapping must be felt, not stated.
- **Escalation costs.** Every pressure move risks something: the provocation might detonate early, the probe might be caught. Characters who escalate must have a reason they can afford the risk — or a moment of regret that shows they didn't.
- **Silence is leverage.** The party who can wait owns the exchange. Render silence as action (the other fills it — most people can't bear four seconds) and track who breaks first; the breaker pays a toll.
- **Confessions are transactions too.** A confession seeks something — absolution, punishment, witness, release. Design what the confessor needs from the listener; the listener's response (mercy, horror, indifference) is the scene's true climax.
- **Deception needs a tell architecture.** Liars leak: over-specific details, changed subject velocity, the rehearsed phrase arriving too smooth. Decide each liar's tell and whether the other party (or only the reader) catches it.

## Gotchas

- **The named subtext** -> a character announcing the underwater transaction ("You're only saying that because you never forgave me") too early -> naming is a turn, not an opener; if the scene needs the naming, earn it as the climax after the curve.
- **Fight without stakes** -> an argument with heat but no consequence — nothing is risked, gained, or lost -> re-anchor to the four-column transaction; if no party wants anything from the exchange, cut the scene or find its real subject.
- **Both parties equally in control** -> a duel of two invulnerable debaters -> assign leverage asymmetry and make someone need the exit more; control must be capable of loss.
- **The overheard brain** -> a character using leverage from information they couldn't possess -> audit against `indexes/knowledge.json`; stolen leverage needs the theft dramatised earlier.
- **Monotonic escalation** -> volume and fury increasing linearly to the end -> insert the feint and the accidental spike; real arguments breathe, misfire, and arrive late at their subject.
- **Reader-blind subtext** -> the underwater transaction is so buried the reader misses it entirely -> ensure the reader holds the knowledge asymmetry (plant it earlier); test on a naive read; opacity for characters is fine, opacity for readers is a leak in the other direction.
- **Confession as exposition** -> a confession that exists to inform the reader, with no transaction -> give the confessor a need and the listener a cost; if no transaction exists, convert to a document or witnessed event.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  ```
  Relationship and knowledge deltas from the scene are recorded; no leverage appears from unrecorded knowledge.
- **Manual fallback checklist:**
  - Four-column transaction written (want / actually want / sayable / unsayable) per party.
  - Leverage map made; asymmetry present; any mid-scene shift is the scene's event.
  - Escalation curve has a feint and an accidental spike; the turn lands small and unmistakable.
  - Knowledge asymmetry verified against the ledger; reader holds the double-hearing.
  - Relationship deltas logged; surface conversation plausible speech.
  - Deception tells designed (if deception present); confessions have transactions.

## Resources

- Read [references/conflict-conversation-playbook.md](references/conflict-conversation-playbook.md) when building a specific conversation type (argument, interrogation, negotiation, flirtation, confession) or repairing an inert exchange.

## Related skills

- `$natural-dialogue-craft`: Owns the speech mechanics this skill's transactions ride on.
- `$group-conversation-staging`: Owns multi-party versions of these transactions.
- `$knowledge-state-tracking`: Owns the asymmetry ledger subtext is built from.
- `$relationship-evolution`: Owns the relationship records that absorb this scene's deltas.
- `$irony-ambiguity-restraint`: Owns the reader-side knowledge gap and the restraint at the turn.
- `$scene-intelligence`: Owns the scene-level objective this conversation serves.
