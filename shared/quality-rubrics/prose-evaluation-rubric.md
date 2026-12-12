# Prose Evaluation Rubric (Human & Editorial Review)

Automated audits (`scripts/prose-audit.py`) detect mechanical surface patterns only. Genuine literary evaluation requires human-centered editorial judgment across these 10 axes. Never claim a numeric LLM score proves literary excellence.

| Axis | Weak (needs revision) | Strong (publication-ready) |
|------|-----------------------|----------------------------|
| **1. Voice fidelity** | Drifts into generic polished narrator; ignores `STYLE-GUIDE.md` | Distinct cadence, diction, and psychic distance faithful to the project's voice |
| **2. Sentence variety** | Uniform lengths, repetitive clause openings, mechanical triads | Natural rhythmic variation responsive to mood and pace |
| **3. Specificity** | Stock imagery, abstract emotional nouns, interchangeable locations | Concrete details chosen by what this specific POV character notices |
| **4. Dialogue differentiation** | Characters share vocabulary, cadence, and articulate polish | Speakers remain identifiable without tags; friction and subtext carry turns |
| **5. Repetition control** | Unintentional word/gesture/beat echoes across paragraphs | Repetition used only intentionally for motif, cadence, or character habit |
| **6. Emotional authenticity** | Cliché body tells (racing heart, lump in throat) or explained feelings | Grounded, contradictory, restrained human responses consistent with character psychology |
| **7. Exposition control** | Infodumps or "As you know" dialogue pausing scene motion | Context woven seamlessly into action, conflict, and character perception |
| **8. Continuity alignment** | Knowledge leaks, forgotten injuries, wrong setting details | Strict alignment with `indexes/knowledge.json`, `timeline.json`, and `characters.json` |
| **9. Genre calibration** | Ignores or mechanically copies genre tropes without intention | Honors or deliberately subverts the project's genre promise |
| **10. User instruction adherence** | Adds unrequested twists, softens dark beats, or forces formulas | Executes user's creative intent cleanly while surfacing genuine craft tradeoffs |
