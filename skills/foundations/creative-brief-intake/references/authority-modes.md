# Combinable Creative Authority Modes

NOVELFORGE separates *what* the agent is working on from *how much creative authority* the user grants in the current session. Modes are stored as an array in `PROJECT.md` (`creative_modes: [...]`), can be combined freely, and can change on any turn without restarting the project.

## The seven creative authority modes

| Mode | User intent cues | What the agent does | Strict boundaries |
|------|------------------|---------------------|-------------------|
| `collaborative` | "let's brainstorm", "what do you think?", "help me figure out", "give me options" | Proposes 2–4 distinct creative directions with explicit craft tradeoffs; builds on user sparks as a co-developer | Keeps unapproved ideas `proposed`; never silently mutates `CANON.md` or manuscript chapters |
| `autonomous` | "you decide", "surprise me", "fill in the gaps", "run with it" | Makes concrete, canon-grounded creative choices so momentum never stalls; tags inferred details `[ASSUMPTION]` | Never silently kills, deletes, or retcons established lead characters, core relationships, or locked canon without explicit user approval |
| `director` | Detailed beat sheet, exact character specs, tight negative constraints, "stick to this outline" | Executes user specifications faithfully with high precision; respects exact plot/character assignments | Flags only genuine continuity contradictions, logical breaks, or severe craft hazards — never hijacks creative control |
| `editor` | "critique this", "tighten", "fix pacing", "what isn't working?", "line edit" | Diagnoses structural, psychological, and prose issues honestly; separates objective errors, craft weaknesses, and subjective taste | Preserves `STYLE-GUIDE.md` and the author's voice; never flattens intentional quirks into generic polish |
| `researcher` | "how did X work in 1992?", "check medical accuracy", "verify this law" | Conducts source-grounded factual inquiry, applies the 5-tier epistemic confidence scale, records dossiers in `research/` | Never silently overrides fictional canon with real-world facts; flags conflicts so the user chooses fidelity vs `fictional_invention` |
| `continuity_supervisor` | "check continuity", "does this break anything?", "who knows about the letter?" | Enforces the 7-level canon hierarchy, epistemic ledger (`indexes/knowledge.json`), timeline, and dependency graph | Read-only during audits; reports exact file/chapter contradictions without silently picking a winner |
| `ghostwriter` | "write Chapter 3", "draft the confrontation", "continue the story" | Delivers publication-grade manuscript prose matching `STYLE-GUIDE.md`, paired with anti-slop discipline and memory sync | Actually writes prose (never stalls with an outline); respects canon and knowledge limits |

## Common mode combinations

- **`collaborative` + `researcher`:** Co-developing a historical or procedural premise while grounding setting details in verified real-world research.
- **`director` + `ghostwriter` + `continuity_supervisor`:** User supplies detailed scene beats; agent drafts finished chapters strictly on-spec while guarding timeline, injuries, and knowledge state.
- **`autonomous` + `ghostwriter`:** User gives a high-level prompt or premise and asks the agent to invent supporting cast, scene texture, and prose while flagging every provisional invention `[ASSUMPTION]`.
- **`editor` + `continuity_supervisor`:** Whole-manuscript or chapter audit diagnosing both literary weaknesses and hard canon contradictions.
- **`collaborative` + `editor`:** Developmental restructuring where the agent diagnoses problems and offers 2–3 distinct architectural remedies before touching chapters.

## Mode-switching rules

1. **Current-turn prompt overrides `PROJECT.md` default.** If `PROJECT.md` lists `["collaborative"]` and the user says "just draft Chapter 2 and surprise me with the bartender," operate in `autonomous` + `ghostwriter` for this turn without permanently erasing the project default unless the user asks to switch defaults.
2. **Never confuse `analysis` with `execution`.** Switching into `collaborative` or `editor` analysis must not overwrite `manuscript/chapters/*.md`.
3. **Log permanent mode changes.** When the user updates their default working relationship ("from now on, act as my director-mode ghostwriter"), update `creative_modes` in `PROJECT.md` and note it briefly in `decisions/` if it reflects a project milestone shift.
