---
name: group-conversation-staging
description: >
  Stages conversations with three or more speakers: dinner-table and council scenes,
  ensemble banter, family rows, meetings and interrogations with panels — controlling
  turn-taking, spatial blocking, speaker clarity, subgroup side-conversations, and
  the group dynamics (coalitions, scapegoating, the silent bloc) that only exist
  with a crowd. Use when more than two characters share a conversational scene, when
  readers lose track of who is speaking, or when a group scene flattens into
  ping-pong. Not for two-person exchanges (use natural-dialogue-craft), the
  transaction beneath the talk (use dialogue-subtext-conflict), or voice fingerprints
  themselves (use voice-differentiation).
---

# Group Conversation Staging

Owns the crowd: scenes where three, six, or twelve mouths share one room. Group conversation is a different physics from dialogue — the room itself is a character, attention is a currency, subgroups form and dissolve, and the writer must keep every reader oriented about who is speaking, where bodies are, and which of several simultaneous currents is the scene's spine. This skill provides the staging grammar.

## When to use

- When drafting or revising any 3+ speaker scene: family dinner, council chamber, squad room, party, courtroom gallery, group therapy, wedding table (`execution`, `modification`).
- When readers (or the author) lose track of who is talking, or the scene reads as two people with an audience (`analysis`, `audit`).
- When a user wants ensemble chemistry, coalition dynamics, or a crowd turning on one person (`creation`, `execution`).

**When not to use:** Hand off two-person exchanges to `$natural-dialogue-craft`, what any of the exchanges *mean* to `$dialogue-subtext-conflict`, and making each voice distinct to `$voice-differentiation` (this skill assumes fingerprints exist and stages their deployment).

## Inputs and project memory

- **Read first (when a project exists):** all participants' records and voice fingerprints (`STYLE-GUIDE.md`), `indexes/relationships.json` (alliances, feuds — the room's fault lines), `indexes/knowledge.json` (who knows what — group scenes leak information; know what each person can hear), the location record (`world/geography/` — room geometry feeds blocking), and the scene's plot job.
- **Write / update:** relationship deltas (group scenes shift alliances), knowledge ledger (overheard lines!), prose under approved `execution`/`modification`.
- **Never:** let a character react to a line they demonstrably could not hear (back turned, another room) without the text establishing how it carried.

## Workflow

1. **Cast the room.** List every present character with their agenda, knowledge, and alliances. Assign roles: the scene's owner (whose stakes drive), the catalyst (who detonates), the coalition pairs, the swing voice (whose allegiance can tip), the silent bloc (present, withholding — withholding is participation). Anyone without a role is scenery: consider cutting them from the scene.
2. **Block the space.** Fix the geometry — who sits where, who stands, sight lines, exits, the kitchen doorway. Blocking is not furniture description; it is the grammar of who can address whom, who is excluded, who can leave. Track it consistently through the scene (bodies don't teleport; `world/geography/` record should support the space).
3. **Choose the scene's spine.** A group scene can hold one main current plus one undertow, not five. Name the main current (the decision, the confrontation, the reveal) and at most one undertow (a side conversation, a silent negotiation). Everything else is texture: single lines that colour without demanding tracking.
4. **Control the turn-taking physics.** In groups, the floor is contested: use address forms ("Dad said—", "You always—") to hand the floor explicitly; use the room's attention (everyone looked at _) to mark the powerful turn; let the owner or the loudest hold long speeches while others interject. Vary: rapid multi-voice bursts (2–4 short lines), then a long block, then silence.
5. **Stage subgroups honestly.** Side conversations happen: two people dropping into murmur while the main current runs. Render as one audible fragment + narrated exclusion (what the POV can't hear is content too — log it if it's plot-relevant). Never let side conversations resolve plot off-screen if the POV is present.
6. **Manage speaker clarity ruthlessly.** Tag by address and action more than by "said": unique verbal registers, physical business tied to specific bodies, spatial cues ("from the end of the table"). Run the no-tags test: strip every dialogue tag; if attribution collapses, re-stage with blocking cues.
7. **Use the group as pressure system.** What crowds do that pairs can't: majority pressure (the vote, the laughter that silences), scapegoating (the room needs one guilty party), the piling-on and the single dissent that changes the temperature, public knowledge transfers (an announcement to the room is a knowledge event — ledger it), and exits (someone leaving splits the scene's chemistry — staged departures are turns).
8. **Land the scene's event and log the deltas.** The group scene must change something traceable: a decision, an alliance, a public secret. Log relationship deltas (alliances formed/broken), knowledge transfers (who heard what), and any departures/arrivals in the scene record.

## Craft principles and decision rules

- **The room outnumbers the reader.** Five named speakers is the practical ceiling for full participation; beyond that, cast roles (owner, catalyst, swing, bloc) and let the rest be texture with at most single lines. A reader juggling nine voices tracks none of them.
- **Attention is dialogue.** Who the room looks at, who it stops looking at, whose joke dies in silence — attention beats are speech acts. Render them as deliberately as lines.
- **Exclusion is content.** What the POV cannot hear (the murmur, the other room) is a staging opportunity: suspicion, asymmetry of knowledge, the sense of a life going on elsewhere. But plot-critical facts overheard must be ledgered (`knowledge-state-tracking`).
- **Crowds amplify and distort.** Statements made to groups become commitments (no private walk-back); humor at someone's expense before witnesses is an attack, not banter; a group's temperature can turn in one line. Use the amplifier for public stakes.
- **Blocking must pay rent.** Every spatial arrangement should enable a story beat: the seat that forces two enemies together, the doorway that lets the catalyst arrive late, the far end of the table where the silent bloc sits. Geometry with no function is set-dressing; cut it.
- **Two-person physics still apply underneath.** Any two lines in the group scene are still a two-person exchange with moves and countermoves (`$dialogue-subtext-conflict`); the crowd changes the stakes of each move, not its nature.
- **Comings and goings are beats.** Arrivals redistribute attention (and sometimes knowledge); departures unblock conversations ("He's gone — now tell me"). Stage them as events, not logistics.

## Gotchas

- **Talking heads with name tags** -> six speakers alternating lines with only "said" to distinguish -> re-stage: address forms, tied business, spatial cues; run the no-tags test until attribution survives stripping.
- **The two-person scene with furniture** -> a crowd present but only two voices exchange -> give the room its function: reactions, interjections, the silent bloc's pressure; or honestly reduce the cast present.
- **Ping-pong equality** -> everyone gets one line each, rotationally, like a roundtable reading -> break rotation: long blocks for the owner, interjections from the catalyst, silence from the bloc; rotation is a rehearsal artifact, not a scene.
- **Telepathic audience** -> a character reacts to a murmur across the room or a line said behind a closed door -> verify audibility against blocking; establish the carry (a raised voice, a name) or remove the reaction.
- **Unledgered announcements** -> information given "to the room" never recorded per-person -> group knowledge transfers are knowledge events for every listener; sync the ledger for each.
- **Geometry drift** -> who sits where changes mid-scene without movement -> track bodies like props; re-block consciously at scene turns and note the move.
- **Undertow overload** -> three side conversations plus the main current -> one undertow maximum; move the rest to another scene or render as one-line texture.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  ```
  Knowledge ledger synced for group transfers; relationship deltas recorded; no unheard-line reactions flagged.
- **Manual fallback checklist:**
  - Room cast with roles (owner/catalyst/swing/bloc); no roleless speakers beyond texture.
  - Blocking fixed at start, consistent throughout, geometry serves beats.
  - One main current + at most one undertow; texture lines don't demand tracking.
  - No-tags attribution test passed.
  - Subgroups rendered with exclusion logged; no off-screen plot resolution before the POV.
  - All knowledge transfers ledgered per listener; attention beats used as speech acts.
  - Scene event landed; alliance/relationship deltas recorded.

## Resources

- Read [references/group-scene-playbook.md](references/group-scene-playbook.md) when staging a specific group scene type (dinner, council, squad, party), repairing speaker confusion, or engineering a crowd-turn (scapegoating, vote, public reveal).

## Related skills

- `$natural-dialogue-craft`: Owns the two-person mechanics underlying every exchange in the crowd.
- `$dialogue-subtext-conflict`: Owns the transaction beneath any pair of lines.
- `$voice-differentiation`: Owns the fingerprints that make speakers distinguishable pre-staging.
- `$knowledge-state-tracking`: Owns the ledger every group transfer must sync.
- `$scene-intelligence`: Owns the scene objective and stakes the group scene serves.
- `$relationship-evolution`: Owns the alliance records group scenes shift.
