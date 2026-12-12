# Character Death & Consequential Retcon Rubric

## Character death evaluation criteria

Before drafting or approving a character's death, assess all 10 criteria (and confirm explicit user authorization for any established character):

1. **Authorization:** Explicitly requested or approved by the user? (If not, mark strictly `proposed`.)
2. **Classification clarity:** Planned vs unplanned? Confirmed vs presumed vs ambiguous vs fake? Witnessed vs off-page? Permanent vs reversible under world rules?
3. **Narrative justification:** Does the death transform the story's trajectory, theme, or surviving characters rather than acting as cheap shock or convenient cast cleanup?
4. **Preparation & foreshadowing:** Was the vulnerability, threat, or fatal flaw seeded fairly (or is sudden senselessness an explicit thematic choice)?
5. **Emotional weight:** Has the reader formed concrete investment in this character or in what they mean to survivors?
6. **Survival ripples:** How does grief, guilt, relief, or rage reshape each surviving relationship (`relationships/`)?
7. **Investigative / practical fallout:** Body, witnesses, legal/institutional response, inheritance, unfulfilled obligations, estate/possessions?
8. **Knowledge delay:** Who learns of the death, when, and through what channel? (Prevent instant telepathic grief!)
9. **Historical preservation:** Record moved to `characters/deceased/` (never deleted); `indexes/characters.json` updated with `status: confirmed_dead`, `death_chapter`, `death_order`, `death_type`.
10. **Posthumous legacy:** How do memories, letters, recordings, reputations, or unresolved debts keep resonating later?

## Consequential retcon checklist

1. Record authorization in `decisions/dec-NNN.md`.
2. Archive superseded chapter drafts in `manuscript/archived/`.
3. Trace full Canon Dependency Graph (`shared/continuity-schema/dependency-graph.md`).
4. Write `revisions/chg-NNN.md` listing every affected file, chapter, timeline slot, and future setup.
5. Update `indexes/*.json` and run `scripts/continuity-audit.py` + `scripts/timeline-check.py`.
