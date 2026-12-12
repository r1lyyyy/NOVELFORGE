# Clue, Red Herring & Suspense Engine Design

## Contents

- [Clue taxonomy](#clue-taxonomy)
- [Fair-play concealment without cheating](#fair-play-concealment-without-cheating)
- [The Rule of Three for deduction chains](#the-rule-of-three-for-deduction-chains)
- [Designing honest red herrings](#designing-honest-red-herrings)
- [Suspect and faction incentive grids](#suspect-and-faction-incentive-grids)
- [Suspense escalation engines](#suspense-escalation-engines)
- [Mystery continuity audit traps](#mystery-continuity-audit-traps)

## Clue taxonomy

Relying solely on physical objects ("the monogrammed cufflink") makes investigations feel mechanical. Blend five distinct clue classes across the novel:

| Clue class | What it is | Best narrative concealment | Example |
|------------|------------|----------------------------|---------|
| **Physical / forensic** | Tangible trace, damage, residue, missing item | Bury inside sensory setting detail or routine task | A wet umbrella in an entryway on a night when rain stopped at 9:15 p.m. |
| **Behavioral / psychological** | Reflex, overreaction, slip of phrasing, body language | Anchor in plausible emotion (grief, stress, rudeness) | A grieving spouse instinctively correcting the *wrong* detail about the victim's coat |
| **Documentary / systemic** | Ledger mismatch, timestamp, routing record, metadata | Present alongside an urgent distraction or bureaucratic tedium | A shipping manifest dated before a hurricane rerouted the vessel |
| **Negative / absence clue** | Something expected that is *not* there (the dog that didn't bark) | Let the reader see normal routine earlier so the absence registers only on reflection | No mud on boots after a supposed walk across the orchard |
| **Temporal / alibi clue** | Travel-time impossibility, weather shift, public broadcast | Embed in background world texture (radio, tide, train schedule) | A witness citing a streetlamp outage that didn't happen until the next evening |

## Fair-play concealment without cheating

To hide a clue in plain sight while staying 100% honest with the reader, choose one of five legitimate misdirection techniques:

1. **Emotional camouflage:** Deliver the clue during an intense emotional exchange (an argument, a funeral, an embarrassment) so the reader reads the moment for character tension rather than evidentiary value.
2. **Double duty:** Give the clue an immediate, mundane purpose in the scene—a prop used for comedy, characterization, or worldbuilding—so it never flashes a neon "CLUE" sign.
3. **Wrong-question framing:** Let the investigator ask a plausible but slightly skewed question ("Who stole the key?") while the clue quietly answers the real question ("Who didn't need a key at all?").
4. **Delayed anchor (Split Clue):** Plant Half A (an odd ordinary fact) in Chapter 3 and Half B (the context that makes Half A damning) in Chapter 14. Neither half screams guilt alone; together they lock shut.
5. **Valid false hypothesis:** Offer a clean, emotionally satisfying wrong explanation right after the clue appears so the reader files the detail under "already explained."

**Never cheat by:**
- Omitting a visible detail a competent POV character clearly observes and reacts to.
- Changing established physical layouts, timelines, or world rules retroactively without an explicit retcon.
- Introducing the true culprit, weapon, or critical institutional rule for the first time in the final ten percent (unless the work deliberately subverts fair-play detective conventions).

## The Rule of Three for deduction chains

Major deductions collapse when they depend on a single fragile clue. For every load-bearing pillar of the solution (motive, opportunity/alibi break, method/identity), aim for three complementary signals:

1. **The quiet plant:** A subtle early detail easy to miss on first reading (`reader_awareness: subliminal`).
2. **The friction point:** A mid-book anomaly, contradiction, or awkward denial that creates active unease (`reader_awareness: noticed_unresolved`).
3. **The lock-in piece:** A late confirming fact or failed cover-up move that snaps the prior two pieces into an inescapable pattern.

This lets perceptive readers experience the thrill of solving early, while readers surprised at the climax immediately recognize the earned trail on reflection.

## Designing honest red herrings

Every red herring needs an **internal truth** independent of misdirecting the reader. Build red herrings from four reliable sources:

- **The Secondary Secret:** Suspect B lies about their whereabouts at 11 p.m. not because they killed the victim, but because they were negotiating a humiliating buyout, visiting an estranged child, or covering an unrelated minor offense.
- **The Active Frame:** The true culprit intentionally plants false evidence pointing at Suspect B. Make sure the culprit had the physical access and timing to plant it (log the planting event on the Hidden Truth Timeline!).
- **The Premature Pattern:** Two genuine but unrelated events look connected because of confirmation bias. When the investigator tests the hypothesis, reality pushes back cleanly and narrows the field.
- **The Shared Motive:** Three people wanted the victim removed, creating genuine moral ambiguity even after the literal culprit is identified.

**Red-herring expiration rule:** Clear or meaningfully reframe red herrings before the climax—or fold their unresolved truth into the thematic aftermath—so the ending does not bog down in a twenty-minute courtroom checklist explaining five forgotten subplots.

## Suspect and faction incentive grids

Map every major suspect or political actor before drafting middle chapters:

| Actor (`char-*` / `org-*`) | Public Stance | True Private Goal | Real Secret (Non-Crime or Crime) | Vulnerable Leverage | What Triggers a Counter-Move |
|----------------------------|---------------|-------------------|----------------------------------|---------------------|------------------------------|
| `char-suspect-a` | Cooperating ally | Protect firm's audit | Backdated two contracts | Whistleblower clerk | Investigator pulls Q3 ledgers |
| `char-culprit` | Reluctant witness | Bury original fraud | Killed victim to stop disclosure | Travel-time gap | Anyone checks ferry logs |
| `org-ministry` | Neutral oversight | Prevent public scandal | Knew about fraud 6 months ago | Media leak | Arrest goes public before vote |

Notice how this grid turns a static Q&A investigation into live intrigue: pulling Q3 ledgers accidentally triggers Suspect A's panic, which looks like guilt, obscures the culprit's ferry-log exposure, and alarms the Ministry into pressuring the investigator.

## Suspense escalation engines

Choose and combine engines matched to the novel's genre and tone:

1. **The Visible Trap (Dramatic Irony):** Show the reader the compromised lock, the approaching rival, or the poisoned assumption while the POV walks toward it. Tension scales with how deeply the reader cares about the character's blind spot.
2. **The Closing Net:** Shrink physical, legal, social, or temporal room beat by beat—safe house compromised -> ally flips -> funds frozen -> exit watched.
3. **The Double-Bind Choice:** Force the protagonist to protect Goal A only by exposing Vulnerability B (e.g., saving an informant reveals the investigator's own complicity).
4. **The Eroding Clock:** Pair a hard deadline (vote, ship departure, execution, autopsy report) with an unpredictable variable that suddenly shortens the clock.
5. **The Unstable Alliance:** Force cooperation with a partner whose incentives align with the protagonist's *only until* the next threshold is crossed.

## Mystery continuity audit traps

Before locking a draft, inspect these high-frequency breakages against `indexes/timeline.json` and `indexes/knowledge.json`:

- **Alibi math drift:** Re-checking travel times after a late chapter edit breaks the culprit's window of opportunity.
- **Retroactive omniscience:** A suspect reacts to a clue the investigator only just discovered privately, without any channel for the suspect to have learned about it.
- **Forgotten forensic trails:** A violent crime leaves noise, blood, digital logs, financial traces, or neighborhood witnesses that never register in an era where they obviously would (cross-check `$narrative-events-consequences` and `$domain-research-protocol`).
- **Voice-flattening exposition dumps:** The climax reveal turns into an uncharacteristically tidy five-page villain lecture instead of dramatized pressure, confrontation, and discovery.
