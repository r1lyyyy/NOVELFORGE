# NOVELFORGE Routing Rules

## Contents

- [Project state detection](#project-state-detection)
- [Operation type classification](#operation-type-classification)
- [Creative authority mode detection](#creative-authority-mode-detection)
- [Brainstorming vs prose execution](#brainstorming-vs-prose-execution)
- [Research activation rules](#research-activation-rules)
- [Continuity impact gate](#continuity-impact-gate)
- [Ambiguity and clarification rules](#ambiguity-and-clarification-rules)

## Project state detection

Inspect the current workspace (and any user-provided path) before selecting skills:

| Workspace signal | Detected state | Immediate action |
|------------------|----------------|------------------|
| `PROJECT.md` + `indexes/` exist | `existing_novelforge_project` | Read `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`; read only relevant `indexes/*.json` entries |
| `.md`/`.txt`/`.docx` chapters or story notes exist without `PROJECT.md` | `unindexed_manuscript` | For whole-novel audits or ongoing work, load `workflow-import-manuscript`; for a single-chapter rewrite/critique, operate directly on the provided chapter without forcing scaffolding |
| Empty workspace or user says "new novel / help me write a story" | `greenfield` | Start with `workflow-start-novel` or `novel-concept-premise` + `creative-brief-intake`; accept partial concepts gracefully |
| User asks a pure craft/concept question ("how do I handle unreliable narration?") | `standalone_craft` | Load only the matching specialist skill(s); do not create project files |

## Operation type classification

Classify every request into one primary operation type (and optional secondary operation types for compound requests):

| Operation | User intent signals | Canon safety rule |
|-----------|---------------------|-------------------|
| `creation` | "create", "invent", "come up with", "design a new...", "start a novel" | Check `indexes/` for duplicates; assign new stable ID; default `canon` if user directed or `proposed` if brainstorming |
| `introduction` | "introduce in chapter 4", "bring in", "have X enter the story", "first appearance" | Check character exists (`planned`/`unintroduced`) or create first; track first mention vs entrance, info revealed/withheld |
| `development` | "flesh out", "deepen", "develop", "expand", "build history/arc/backstory for" | Read existing record first; extend without contradicting established traits |
| `modification` | "make X older", "change the city's economy", "shift their motivation", "rewrite this scene to..." | Run `change-impact-analysis` on affected dependencies before mutating records |
| `removal` | "remove", "write out", "have X disappear", "retire", "kill off", "cut this subplot" | **Disambiguate first:** scene exit != absence != disappearance != departure != retirement != death. Never delete historical records |
| `resolution` | "wrap up", "resolve this subplot", "end the rivalry", "write the climax/ending" | Preserve full historical trail; verify promised setups/payoffs; update status to `resolved` |
| `retcon` | "actually, make them siblings all along", "undo chapter 6's betrayal", "change established canon" | Requires explicit user authorization; log `decisions/dec-NNN.md`, archive superseded drafts, trace full dependency graph |
| `analysis` | "what do you think?", "brainstorm", "diagnose", "why isn't this working?", "evaluate" | **Read-only** on manuscript & `CANON.md`; label any new ideas `proposed` |
| `execution` | "write chapter 5", "draft the argument", "rewrite this passage", "continue from where we left off" | Produce actual publication-grade prose, run anti-slop & continuity checks, update project memory |
| `audit` | "find inconsistencies", "check my timeline", "spot AI-sounding prose", "check who knows what" | **Read-only** verification; produce evidence-backed issue list (file, chapter, contradiction) without silently altering canon |

## Creative authority mode detection

Default mode comes from `PROJECT.md` (`creative_modes`), overridden by user phrasing in the current turn. Multiple modes can be active simultaneously:

- **`collaborative`:** "let's brainstorm", "what are some options", "help me figure out" -> propose 2–4 distinct creative directions with tradeoffs; keep records `proposed` until chosen.
- **`autonomous`:** "surprise me", "you decide", "just write it", "fill in the gaps" -> make grounded, canon-respecting creative decisions, mark provisional choices `[ASSUMPTION]`, never make unauthorized irreversible kills/retcons of established leads.
- **`director`:** Detailed beat sheet, exact character specs, strict constraints -> follow specifications closely; flag only genuine continuity breaks or craft hazards.
- **`editor`:** "edit", "critique", "tighten", "fix pacing", "restructure" -> preserve author voice; separate objective errors, craft weaknesses, and subjective preferences.
- **`researcher`:** "research", "how did X actually work", "is this historically accurate" -> verify facts, assign 5-tier epistemic ratings, store in `research/`.
- **`continuity_supervisor`:** "check continuity", "does this break anything", "who knows about..." -> prioritize canon hierarchy, knowledge state, timeline, and dependency checks.
- **`ghostwriter`:** "write the chapter", "draft this scene", "continue the novel" -> output clean manuscript prose matching `STYLE-GUIDE.md`, paired with `anti-slop-craft`.

## Brainstorming vs prose execution

- **Never answer a prose-execution request with an outline** unless a blocking contradiction or missing critical decision makes drafting impossible (in which case ask one focused question or state the contradiction first).
- **Never overwrite manuscript chapters during a brainstorming/analysis request.** If proposing sample lines during brainstorming, present them inline as `proposed` examples rather than writing them into `manuscript/chapters/`.

## Research activation rules

Load `domain-research-protocol` (plus `historical-period-accuracy` for period settings) automatically when:

- The user explicitly requests factual, historical, legal, medical, scientific, geographic, military, or procedural research.
- Drafting a scene relies on real-world period/domain specifics where getting a detail wrong breaks reader trust (e.g., 1990s Chicago policing, courtroom motions, wound treatment, maritime navigation).
- Publishing advice touches current industry submission norms or platform specs (`publishing-paths-strategy`).

When web search is unavailable, degrade gracefully: mark unverified claims `uncertain` (`[VERIFY]`) instead of inventing false precision.

## Continuity impact gate

Automatically pull in `continuity-auditing` and/or `change-impact-analysis` whenever a request:

1. Alters a character's age, biography, physical appearance, injury state, location, or lifecycle status.
2. Changes when a secret is revealed or who witnessed an event.
3. Restructures chapter order, act structure, or timeline dates.
4. Introduces a death, disappearance, resurrection, or betrayal.
5. Modifies a world rule (magic cost, technology limit, political/legal structure).

## Ambiguity and clarification rules

- Ask clarification **only** when an ambiguity materially changes the outcome (for example, "remove Marcus from the story" could mean he leaves town, disappears mysteriously, or dies).
- Never ask for details already present in `CREATIVE-BRIEF.md`, `CANON.md`, `indexes/`, or earlier messages.
- When missing minor details do not block execution (e.g., weather, minor shopkeeper name, secondary beat), proceed with reasonable provisional choices tagged `[ASSUMPTION]` and surface them cleanly in the handoff.
