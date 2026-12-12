---
name: irony-ambiguity-restraint
description: >
  Crafts dramatic, situational, and verbal irony; deliberate ambiguity with two
  supported readings; and emotional restraint — understatement, negative space, and
  the withheld reaction that lands harder than the stated one. Use when a user asks
  for irony, wants an ambiguous or open ending, or when emotion on the page reads
  as announced, sentimental, or overplayed. Distinguishes designed ambiguity from
  mere unresolved confusion. Not for knowledge-ledger mechanics of dramatic irony
  (use knowledge-state-tracking), ending architecture (use climaxes-and-resolutions),
  or reader-comprehension diagnostics (use reader-experience-diagnostics).
---

# Irony, Ambiguity & Restraint

Owns the art of meaning more by saying less: irony (the gap between what is known and what is said, between what is expected and what occurs), engineered ambiguity (two readings the text genuinely supports), and restraint (the controlled refusal to perform emotion). These are the techniques that trust the reader — and each has a failure mode: irony that leaks, ambiguity that is actually vagueness, and restraint that reads as indifference because the ground was never laid.

## When to use

- When designing dramatic irony (reader knows, character doesn't), situational irony, or a character's verbal irony and sarcasm (`creation`, `development`, `execution`).
- When a user asks for an ambiguous, open, or "unsettling but satisfying" ending or scene meaning (`creation`, `modification`).
- When emotional beats read as overplayed, sentimental, announced — or when a big moment needs underplaying (`execution`, `modification`, `audit`).

**When not to use:** Hand off who-knows-what tracking that powers dramatic irony to `$knowledge-state-tracking`, ending construction and promise-ledger mechanics to `$climaxes-and-resolutions`, and diagnosing whether readers actually comprehend the intended ambiguity to `$reader-experience-diagnostics`.

## Inputs and project memory

- **Read first (when a project exists):** `indexes/knowledge.json` (the irony substrate: who knows what, when), `indexes/setups.json` (planted ambiguity markers), `STYLE-GUIDE.md` (restraint register), surrounding chapters (irony must rhyme with established material), `CANON.md` (deliberately_ambiguous anchors).
- **Write / update:** ambiguity anchors in `CANON.md` (`canon_status: "deliberately_ambiguous"` with the two supported readings documented); irony/ambiguity setups in `indexes/setups.json`; prose under approved `execution`/`modification`.
- **Never:** leave an ambiguity undocumented in canon — every deliberate ambiguity must record both readings so future audits do not "fix" it or accidentally resolve it.

## Workflow

1. **Build irony on the knowledge ledger.** Dramatic irony requires an engineered gap: the reader knows X, the character does not, and every scene the character plays under false knowledge becomes charged. Check `indexes/knowledge.json` for the transfer that creates the gap; if the reader's knowledge was incidental rather than planted, the irony is unearned — plant it (a scene, an overheard line, a document) and log the setup.
2. **Time the irony's harvest.** The gap pays off when the character acts on false knowledge at cost — a confession to the wrong person, a trust misplaced, a farewell that means nothing to its speaker and everything to the reader. Schedule the harvest; irony held forever withers into authorial smugness, and irony harvested instantly never compounds.
3. **Distinguish the three ironies and their registers.** Dramatic (reader-character knowledge gap; long-fuse, structural), situational (outcome inverts expectation the story itself built; needs the expectation visibly established), and verbal (a speaker means other than they say; belongs to a specific voice's wit — `$voice-differentiation` owns the mouth). Choose per beat; stacked irony flattens all three.
4. **Engineer ambiguity with two funded readings.** For any deliberately ambiguous element — an ending, a gesture, a motive — write down both readings and verify the text supports each with concrete evidence (an event, a line, an image) traceable by an attentive reader. Document both in `CANON.md` as deliberately_ambiguous. One reading funded is vagueness; two funded is design.
5. **Apply restraint at the peaks.** At maximum emotional pressure, underplay: render the reaction in behaviour, displacement, or numb procedure rather than declared feeling; let the surrounding ordinary world continue indifferent. Restraint reads as devastating only when the attachment was built — verify the units of care exist before withholding the reaction (`$human-emotional-realism` grounds the psychology).
6. **Use negative space deliberately.** What the text refuses to show (the death itself, the letter's contents, the moment of decision) must be a choice with a function — the reader's imagination performs it better than prose could. Mark each negative-space decision; negative space used by accident is just omission.
7. **Audit for leak and overplay.** Reread the target: does any narration explain the irony ("she didn't know it was the last time")? Does any line resolve an ambiguity that was meant to stand? Does restraint tip into murk (the reader cannot tell anything was felt)? Fix toward the design: irony unexplained, ambiguity preserved, restraint anchored by one grounding detail.

## Craft principles and decision rules

- **Irony is a contract with rereading.** The reader who knows must be able to reread earlier scenes and find them changed. If the knowledge gap doesn't retroactively alter anything, it was a plot fact, not irony.
- **Understatement outperforms announcement at the peaks.** "She wrote the date on the form and went home" after a devastation outperforms any flood of feeling — provided the story has already invested in what the date means. Restraint is a loan against prior attachment; it cannot fund itself.
- **Ambiguity is discipline, not evasion.** Both readings need evidence and neither may be authorially adjudicated. If the user wants *unresolved* (no reading funded), that is a different choice — record it as such, and do not call it ambiguity.
- **Situational irony must be fair.** The inverted outcome must arise from established material (the lifeguard who drowns in his own pool drain, not from coincidence). Retro-fitting an expectation the story never built is a twist, and a cheap one (`$twists-reversals-reveals` owns twist fairness).
- **Verbal irony is a voice fact.** Sarcasm belongs to speakers whose biography produces it; deploying it as a generic intelligence signal flattens the cast. Let irony be unevenly distributed — most characters mean what they say, badly.
- **Restraint has a floor.** Below a threshold of rendered response, the reader loses the signal entirely (sociopath-flat). The floor is usually one physical detail, one misdirected action, or one piece of ordinary business done with excessive care.
- **The withheld word is louder than the said one.** When a character approaches the crucial sentence and turns aside — to the window, to the dishes — the turn itself carries the weight. Stage the approach; the refusal performs the meaning.

## Gotchas

- **Announced irony** -> narration underlining the gap ("Little did she know...") or characters delivering portentous lines -> cut all signage; irony's engine is the reader's knowledge, which needs no narration.
- **Accidental ambiguity** -> unclear writing mistaken for deliberate ambiguity -> test: does the text fund two *specific* readings? If readers merely can't tell what happened, it is murk; clarify or formally adopt and document the ambiguity in `CANON.md`.
- **Ambiguity creep** -> an ambiguous anchor quietly resolved by a later scene written without checking canon -> audit any new scene against `CANON.md` deliberately_ambiguous entries; mark violations and repair via `$change-impact-analysis`.
- **Restraint without investment** -> underplaying a death the reader was given no reason to feel -> verify attachment units exist upstream; if absent, build them before (or instead of) the restrained beat — restraint amplifies feeling, it does not create it.
- **Irony without harvest** -> the knowledge gap never costs the character anything -> schedule a consequence scene; unharvested irony reads as a dropped thread in `indexes/setups.json`.
- **Sarcasm monoculture** -> every character deployed for ironic quips -> redistribute: irony is a voice trait, unevenly owned; most speakers should be sincere.

## Verification

- **Automated (when Python and a project exist):**
  ```bash
  python3 scripts/continuity-audit.py <project-dir>
  python3 scripts/reference-check.py <project-dir>
  ```
  Deliberate-ambiguity anchors intact (no accidental resolutions); knowledge-ledger gaps powering irony are logged and consistent.
- **Manual fallback checklist:**
  - Every dramatic-irony gap traces to a planted transfer in the knowledge ledger, with a scheduled harvest.
  - Every deliberate ambiguity has both readings documented in `CANON.md`, each funded by textual evidence.
  - No narration announces or explains irony; no line adjudicates an intended ambiguity.
  - Restrained beats have upstream attachment units and a grounding detail above the flatness floor.
  - Negative-space omissions are chosen, logged, and functional.
  - Verbal irony distributed per voice biography, not universally.

## Resources

- Read [references/irony-and-restraint-toolkit.md](references/irony-and-restraint-toolkit.md) when constructing a specific irony beat, engineering an ambiguous ending, or calibrating understatement for a major emotional scene.

## Related skills

- `$knowledge-state-tracking`: Owns the character-knowledge ledger that dramatic irony is built on.
- `$climaxes-and-resolutions`: Owns ending architecture that ambiguity and irony serve.
- `$reader-experience-diagnostics`: Owns verifying that intended ambiguity and irony land as designed.
- `$human-emotional-realism`: Owns the psychology beneath restrained emotional rendering.
- `$twists-reversals-reveals`: Owns twist fairness when situational irony intersects reversal.
- `$voice-differentiation`: Owns the per-character wit that verbal irony must belong to.
