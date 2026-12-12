---
name: genre-satire-comedy
description: >
  Directs satire and comic fiction: social parody, farce, dark humor, comic voice,
  escalating absurdity with internal logic, the joke economy (setup, timing,
  callback), and satire's target discipline — mocking the system, not the vulnerable.
  Use when the novel's engine is humour or satirical critique, when a comic register
  must be sustained or repaired, or when farce's clockwork must be built. Not for
  tragic registers with comic relief (use genre-tragedy), or general dialogue wit
  mechanics (use natural-dialogue-craft).
---

# Satire & Comedy

Owns the funniest and most dangerous registers: comedy as structure (timing, escalation, reversal, callback) and satire as argument (a target, held to account through exaggeration and irony). The craft contract is that humour is engineered, not sprinkled — comic novels are built from running logic, comic voice, and the refusal to flinch — and that satire punches at power, never down at the wounded.

## When to use

- Designing comic novels: farce, social comedy, comic voice novels, tragicomic registers (`creation`, `development`).
- Designing satire: institutional parody, political satire, social critique through exaggeration (`creation`, `development`).
- Auditing drafts where jokes float free, the comic engine stalls, or the target drifts to the vulnerable (`analysis`, `audit`).

**When not to use:** Hand off per-character wit to `$voice-differentiation`, dialogue mechanics to `$natural-dialogue-craft`, and dark registers whose humour serves tragedy to `$genre-tragedy`.

## Inputs and project memory

- **Read first:** `PROJECT.md`/`CREATIVE-BRIEF.md` (register: farce / social comedy / satire / dark), `world/society/` + `world/politics/` (the satire's target system), `indexes/characters.json` (comic instrument roles), `STYLE-GUIDE.md` (comic voice rules), `indexes/setups.json` (planted jokes/callbacks).
- **Write / update:** setups for planted callbacks; character records for comic roles (the straight man, the engine, the chaos agent); prose under approved execution.

## Workflow

1. **Name the target and the warhead.** Satire needs a specific target (an institution, a class, a hypocrisy) and a position from which it is judged. The exaggeration must be an argument: this trait, inflated, reveals this truth. Targets that float (vaguely "society") produce jokes, not satire.
2. **Build the comic engine.** Farce runs on clockwork: a door, a lie, a schedule, and characters trapped by their own concealments — escalating by internal logic to catastrophe. Social comedy runs on manners and misrecognition. Choose the engine and obey its physics: absurdity is fine, arbitrariness is death.
3. **Cast the comic instruments.** The engine (who drives chaos), the straight (through whom we see the madness), the oblivious (who never learns), the chameleon (who adapts). Comic roles are structural, not just funny voices; every major player needs a function in the machine.
4. **Engineer jokes as structure.** Setups planted (logged in setups ledger), timing controlled (the pause before the blow), callbacks scheduled (running jokes with escalation), and the rule of three managed deliberately. A joke that pays off a plant hits harder than a joke that arrives alone.
5. **Sustain the comic voice.** The narrator's register (exaggerated precision, mock-heroic inflation, deadpan) is the book's instrument — held with discipline through dark material too. Route voice design to `$narrative-voice-style`; keep narration's wit from colonising every character (`$voice-differentiation`).
6. **Punch at power.** Audit every joke's target: institutions, hypocrisy, pretension, cruelty — not the vulnerable, the marginal, the wounded. Satire's ethics are its craft; a funny book that mocks downward is a failure regardless of laughs.
7. **Manage the tragicomic blend.** When comedy and pain share a page, sequence them deliberately: humour as defence (character psychology), the laugh that curdles (reader position), the pain that lands because the comedy built the attachment. Blend is a designed instrument, not an accident.
8. **Land the ending's verdict.** Satire ends with the target's fate — exposed, persisted, triumphant (the bleakest choice) — as its argument's conclusion; comedy ends with restored order (farce) or changed lives (social comedy). Choose the verdict; earn it through the engine.

## Craft principles and decision rules

- **Humour is engineered.** Jokes are built (setup → timing → payoff), scheduled (density per scene), and varied (voice, structure, register). A comedy that relies on one joke type fatigues within two acts.
- **Escalation by internal logic.** Absurd events must follow from the world's own rules; the moment chaos is arbitrary, the reader's trust — and laughter — stops.
- **The target is specific and upward.** Name it; exaggerate its actual mechanics; aim at power, pretension, and cruelty. Punching down is the genre's unforgivable failure.
- **The straight man is the reader's proxy.** Someone must see the madness plainly; without the straight perspective, absurdity becomes ambient and unfunny.
- **Comic voice is an instrument with settings.** Inflation, deadpan, mock-scholarship — each is chosen per project and sustained; mixing registers mid-page flattens both.
- **Callback is structure, not garnish.** Running jokes are setups with scheduled escalations; the third return, changed context, lands hardest.
- **Pain earns its laughter.** Tragicomedy works when the comedy deepens the pain (defence, denial, the joke at the funeral); the laughter must belong to someone.

## Gotchas

- **Target drift** -> satire mocking victims, not systems -> audit every joke's target; re-aim upward or cut.
- **The joke salad** -> gags without engine or escalation -> build the comic machine (farce clockwork / manners misrecognition); assign gags to its mechanics.
- **Arbitrary absurdity** -> events happen because funny -> derive chaos from established rules and concealments; absurd is not random.
- **Voice flattening** -> every character equally quippy -> assign comic instruments (one engine, one straight, one oblivious); wit is a structural role (`$voice-differentiation`).
- **Unplanted callbacks** -> running jokes with no scheduled returns -> log setups; schedule escalations in the ledger.
- **Register collision** -> deadpan narration vs slapstick narration in alternating chapters -> declare the comic voice; hold it; blends are designed, not accidental.

## Verification

- **Automated:**
  ```bash
  python3 scripts/reference-check.py <project-dir>
  ```
  Callback setups logged and scheduled; voice rules recorded in STYLE-GUIDE.
- **Manual:** target named and upward; comic engine present and obeyed; instruments cast; joke density sustained and varied; callbacks scheduled; voice held; tragicomic blends deliberate; ending's verdict earned.

## Related skills

- `$voice-differentiation` / `$narrative-voice-style`: Own who is witty and how the narrator's register holds.
- `$natural-dialogue-craft`: Owns comic timing within speech.
- `$group-dynamics-triangles`: Owns ensemble comedy chemistry.
- `$genre-tragedy`: Owns the tragic registers comedy may shade into.
- `$foreshadowing-payoff-ledger`: Owns the callback machinery.
- `$reader-experience-diagnostics`: Owns verifying the laughs land where aimed.
