# Character Death Classification, Fallout & Legacy Matrix

## Contents

- [Death taxonomy and record rules](#death-taxonomy-and-record-rules)
- [Earned versus cheap shock versus deliberate senselessness](#earned-versus-cheap-shock-versus-deliberate-senselessness)
- [Multi-layer consequence matrix](#multi-layer-consequence-matrix)
- [Survivor grief differentiation](#survivor-grief-differentiation)
- [Fake deaths and presumed deaths fair-play protocol](#fake-deaths-and-presumed-deaths-fair-play-protocol)
- [Resurrection governance under world rules](#resurrection-governance-under-world-rules)
- [Posthumous legacy channels](#posthumous-legacy-channels)

## Death taxonomy and record rules

Classify every death event unambiguously before drafting or editing project memory:

| `death_type` | Core dramatic pressure | Typical witnessing mode | Key craft pitfall |
|--------------|------------------------|-------------------------|-------------------|
| `sacrificial` | Character chooses another's survival or truth over own life | Reader- or character-witnessed | Cheap martyrdom that bypasses hard living consequences |
| `murder` | Deliberate lethal agency by another actor | Witnessed, partial, or off-page forensic discovery | Ignoring witnesses, physical evidence, and legal/social ripples |
| `accidental` | Ordinary hazard, miscalculation, or cascading error | Witnessed or delayed confirmation | Feeling arbitrary unless character weight and aftermath are deep |
| `combat` | Lethal escalation under violent threat | Witnessed or chaotic partial view | Clean heroic speeches while fatally wounded |
| `natural` / `illness` | Biological decline, chronic progression, or sudden medical failure | Bedside, off-page call, or delayed letter | Treating prolonged illness as invisible until one convenient chapter |
| `delayed_confirmation` | Character disappears or is gravely harmed; death verified chapters later | Off-page -> physical proof / testimony | Leaving reader confused about whether status is `presumed_dead` or `confirmed_dead` |
| `fake_death` | Staged or misinterpreted death; character survives (`status: presumed_dead`) | Misleading evidence (never narrator lie!) | Cheating direct reader observation or hiding impossible escape mechanics |

### Directory and status mapping rule
- **Canonically dead (`confirmed_dead`):** Archive file to `characters/deceased/char-<slug>.md`. Never delete. Set `death_chapter`, `death_order`, `death_type`.
- **Believed dead, unconfirmed or alive (`presumed_dead`):** Move file to `characters/absent/char-<slug>.md`. Leave `death_chapter: null`. Track who believes them dead (`mistaken`) vs who knows survival (`knows`/`concealing`) in `indexes/knowledge.json`.
- **Deliberately unresolved (`unknown` + `canon_status: deliberately_ambiguous`):** Move file to `characters/absent/char-<slug>.md`. Never resolve silently in later chapters.

## Earned versus cheap shock versus deliberate senselessness

Use this three-way distinction during `analysis` so you neither tolerate hollow shock deaths nor wrongly reject legitimate bleak realism:

| Dimension | Earned dramatic death | Cheap shock / disposable death | Deliberately senseless death (war/noir/realism) |
|-----------|-----------------------|--------------------------------|-------------------------------------------------|
| **Prior character autonomy** | Had independent wants, habits, and unfinished ties | Existed mainly to inspire another character's rage ("fridging") | Vividly alive with mundane plans cut short mid-sentence |
| **Foreshadowing / causation** | Vulnerability, threat, or fatal choice clearly seeded | Out-of-nowhere villain/hazard solely for chapter-end gasp | Environment's hazard is real and established; timing itself is brutal |
| **Aftermath duration** | Reshapes relationships, plot, and worldview for the rest of the novel | Forgotten two chapters later once shock fades | Leaves an unhealed practical and emotional crater that refuses neat meaning |
| **Thematic integrity** | Deepens the story's core question | Substitutes noise for tension or cleans up cast bloat | Directly embodies fragility, randomness, or institutional indifference |

## Multi-layer consequence matrix

Every `confirmed_dead` event creates ripples across five separate layers. Audit all five before drafting the chapters following a death:

| Layer | Concrete questions to answer | Project files affected |
|-------|------------------------------|------------------------|
| **1. Epistemic discovery chain** | Who witnesses the death immediately? Who hears via phone, police knock, letter, rumor, or delayed silence? Who learns last? | `indexes/knowledge.json`, `indexes/timeline.json` |
| **2. Physical & forensic reality** | Where is the body? Who identifies it? What physical evidence, cause-of-death indicators, or missing items exist? | `events/evt-*.md`, `world/geography/`, `characters/` |
| **3. Institutional & practical fallout** | Coroner, police, hospital, employer, landlord, funeral, will, debts, dependents, keys, passwords, unfinished contracts? | `events/evt-*.md`, `plotlines/`, `world/politics/` |
| **4. Relational & emotional fracture** | How does shared grief unite or split surviving characters? Who blames whom? Which unspoken apology can never happen now? | `relationships/rel-*.md`, `indexes/relationships.json` |
| **5. Unfulfilled plot obligations** | Which secrets died with them? Which promises or alliances now collapse or transfer to someone unprepared? | `indexes/plotlines.json`, `indexes/setups.json` |

## Survivor grief differentiation

Never have every surviving character perform the same sorrow. Assign distinct, psychologically true responses anchored to each survivor's `char-*.md` defenses:

- **The logistical shield:** Throws themselves into funeral seating, paperwork, and cleaning out closets so they do not have to sit still with the silence.
- **The unresolved guilt carrier:** Fixates obsessively on their last petty argument or the unanswered voicemail from two days earlier.
- **The angry blamer:** Needs a human villain (a doctor, an ally, even the deceased) because randomness feels unbearable.
- **The privately relieved (and ashamed):** Loved or endured a difficult, draining, or abusive person and feels sick over a quiet flash of relief.
- **The delayed collapse:** Appears eerily composed during the funeral and breaks down three weeks later over an ordinary grocery item or stray jacket.
- **The practical opportunist / unaffected bystander:** Reminds the reader that outside the grief circle, institutions and rivals keep moving coldly forward.

## Fake deaths and presumed deaths fair-play protocol

Readers forgive—and relish—a survival reveal when the narrative played fair and resent it bitterly when the prose cheated.

1. **Never contradict direct sensory evidence shown as truth.** If an objective narrator confirmed a pulse check and open casket, reversing it breaks trust unless world rules explicitly allow biological mimicry or body doubles seeded beforehand.
2. **Anchor the illusion in concrete ambiguity.** Use smoke, river current, misidentified belongings, burned records, third-party reports, or an unreliable witness so the *belief* of death is completely logical without lying to the reader.
3. **Seed at least two subtle anomalies (`indexes/setups.json`).** A missing personal item, an odd hesitation by a coroner or accomplice, a timeline discrepancy of twenty minutes—small enough to pass unnoticed on first read, undeniable in hindsight.
4. **Make the survival costly.** Returning from `presumed_dead` damages trust with everyone who mourned them. Survivors do not simply cheer; they feel furious, hollowed out, or betrayed over the grief they lived through.

## Resurrection governance under world rules

Resurrection destroys narrative stakes if treated as a reset button. Authorize `status: "resurrected"` ONLY when all five gates pass:

1. **Explicit user approval:** Recorded in user instruction or `decisions/dec-NNN.md`.
2. **World-rule compliance:** `indexes/world-rules.json` explicitly establishes a plausible mechanism (necromancy, sci-fi neural backup, divine bargain, medical resuscitation within realistic window). Never invent a last-minute magic exception to undo a fatal mistake.
3. **Irreversible cost:** Something permanent changes—memory fragmentation, physical toll, moral debt, shortened span, broken identity, or a price paid by the resurrector.
4. **Historical retention:** Move file from `characters/deceased/` to `characters/active/`, set `status: "resurrected"`, populate `resurrection_chapter` and `resurrection_order`, and keep `death_chapter`, `death_order`, `death_type`, and `death_history` intact forever.
5. **Social and psychological shock:** Living characters struggle to relate to someone they already buried; legal, spiritual, or relational boundaries do not reset cleanly.

## Posthumous legacy channels

Dead characters remain powerful structural forces without breaking continuity. Track active legacy channels in `characters/deceased/char-*.md`:

- **Material artifacts:** Journals, unsent drafts, margin notes in books, voicemails, recorded tapes, heirlooms, keys, hidden bank statements, half-repaired objects.
- **Reputation & mythologizing:** Survivors quietly sanitize or demonize the dead; later revelations about who the deceased *really* was collide painfully with the saintly/villainous statue the living built.
- **Inherited habits & speech:** A survivor unconsciously adopts a dead mentor's phrasing, gesture, or caution—or angrily rejects everything that reminds them of the deceased.
- **Unpaid debts & promises:** Obligations left behind continue steering plotlines (`plotlines/`) chapters after the character's `death_order`.
- **Supernatural / speculative echoes (rule-gated only):** Ghosts, recordings-as-AI, or visions may appear *only* when consistent with `indexes/world-rules.json` and clearly distinguished from live biological presence.
