# Conflict Adjudication Matrix & Decision Protocol

## Contents

- [Cross-level precedence matrix](#cross-level-precedence-matrix)
- [Same-level conflict escalation format](#same-level-conflict-escalation-format)
- [Assumption promotion and retirement protocol](#assumption-promotion-and-retirement-protocol)
- [Research-versus-canon arbitration](#research-versus-canon-arbitration)
- [Deliberate ambiguity protection rules](#deliberate-ambiguity-protection-rules)
- [Decision record drafting standards](#decision-record-drafting-standards)

## Cross-level precedence matrix

Use this table whenever two project sources disagree on a fact, date, trait, status, or rule:

| Conflict pair | Authority levels | Default action | Required log |
|---------------|------------------|----------------|--------------|
| Current user prompt vs `CANON.md` | Level 1 vs Level 3 | User prompt governs; trace ripples before editing | `decisions/dec-NNN.md` + `revisions/chg-NNN.md` |
| Approved `decisions/dec-NNN.md` vs older chapter | Level 2 vs Level 4 | Decision governs; flag chapter as needing revision | Link `dec-NNN` in `revisions/chg-NNN.md` |
| `CANON.md` / entity file vs `outlines/` | Level 3 vs Level 5 | Canon governs; update stale outline and mark old version `superseded` | Note in `revisions/change-log.md` if consequential |
| Written chapter (`ch-NNN.md`) vs `outlines/` | Level 4 vs Level 5 | Written chapter governs unless user explicitly chooses the outline | Update outline to match draft or escalate if major divergence |
| `CANON.md` / entity file (`canon`) vs written chapter (`ch-NNN.md`) | Level 3 vs Level 4 | Level 3 canon governs by default, **except** verify whether the chapter reflects an intentional drafting discovery; flag before editing prose | Ask user if prose change is substantial; log `dec-NNN.md` if prose wins |
| `canon` record vs `tentative_canon` / `proposed` | Level 3 vs Level 6 | `canon` governs unconditionally; mark conflicting proposal `superseded` or revise proposal | None unless proposal had an active plan |
| Two entity files or `CANON.md` vs `indexes/*.json` | Level 3 vs Level 3 | **HALT.** Same-level contradiction — never pick silently | Present both sources; log ruling in `decisions/dec-NNN.md` |
| Two written chapters (`ch-002.md` vs `ch-007.md`) | Level 4 vs Level 4 | **HALT.** Same-level contradiction — never silently rewrite either chapter | Present both excerpts + downstream impact; log ruling in `decisions/dec-NNN.md` |
| Two `decisions/dec-*.md` records | Level 2 vs Level 2 | Newer explicit ruling supersedes older **only** if it references the prior decision; otherwise **HALT** and confirm | Update older decision's `status: superseded` with pointer |

## Same-level conflict escalation format

Whenever a same-level conflict halts execution, present a compact, decision-ready brief to the user instead of a vague warning:

1. **Conflicting fact:** One sentence naming the entity ID and field (e.g., `char-elena` eye color, `evt-harbor-fire` year).
2. **Source A:** Exact relative path, line/field, and verbatim excerpt.
3. **Source B:** Exact relative path, line/field, and verbatim excerpt.
4. **Downstream weight:** How many chapters, relationships, or setups rely on Source A versus Source B.
5. **Clear options:**
   - Option A (keep Source A, update/revise Source B).
   - Option B (keep Source B, update/revise Source A).
   - Option C (make the contradiction diegetic — e.g., unreliable narrator or character misremembering — and mark the epistemic gap in `indexes/knowledge.json`).

## Assumption promotion and retirement protocol

Autonomous and collaborative drafting often introduces minor working choices (`tentative_canon` / `[ASSUMPTION]`) such as a street name, a secondary character's occupation, or weather on Day 3.

- **When creating an assumption:**
  - Tag the entity or field `canon_status: tentative_canon`.
  - Append a one-line bullet to `PROJECT.md` under `## Open provisional assumptions`.
  - Never build an irreversible plot twist solely on an unconfirmed assumption without flagging the dependency.
- **When the user confirms (explicitly or by approving drafted prose that relies on it):**
  - Change `canon_status` from `tentative_canon` to `canon`.
  - Remove the bullet from `PROJECT.md` open assumptions.
  - Only create a `decisions/dec-NNN.md` if the choice carries project-wide architectural weight.
- **When the user rejects or replaces an assumption:**
  - Mark the replaced record `superseded` (or update the field directly if never referenced in drafted prose).
  - Remove it from `PROJECT.md` open assumptions and log the new choice as `canon`.

## Research-versus-canon arbitration

Real-world facts have epistemic confidence, not automatic narrative authority over fiction. When `research/res-*.md` contradicts Level 3–4 canon:

1. Never silently edit `CANON.md` or `manuscript/chapters/` to "correct" the story.
2. Quote the researched fact (with its epistemic tier and source) beside the established story detail.
3. Ask the user to select:
   - **Historical / technical fidelity:** Log `decisions/dec-NNN.md`, run change-impact tracing, and update the affected canon and chapters.
   - **Deliberate artistic license:** Keep canon untouched, record the departure in `research/res-*.md` tagged `fictional_invention`, and add a short note in `CANON.md` so future audits do not re-flag the divergence.

## Deliberate ambiguity protection rules

Authors routinely withhold definitive answers for literary effect: an unverified paternity, an unspecified historical year, an off-page death with no recovered body, or an unreliable narrator's contradictory memory.

- Record every intentional ambiguity in `CANON.md` under `## Deliberate ambiguities (\`deliberately_ambiguous\`)` with:
  - Target entity or fact ID (`char-*`, `evt-*`, `sec-*`).
  - Exact boundary of what is known versus intentionally left open.
  - Whether characters inside the story also lack certainty (sync to `indexes/knowledge.json`).
- Treat `deliberately_ambiguous` as a hard stop against helpful "completion": never fill `date: null` with a concrete year or switch `status: unknown` to `confirmed_dead` unless the user explicitly revokes the ambiguity via Level 1–2 authority.

## Decision record drafting standards

Create `decisions/dec-NNN.md` (zero-padded sequential integer: `dec-001.md`, `dec-002.md`) whenever a user ruling:
- Resolves a same-level canon contradiction.
- Authorizes a retcon, character death, resurrection, or plotline abandonment.
- Locks an irreversible architectural constraint (POV switch, chronology mode change, major genre contract subversion).
- Chooses between historical research accuracy and deliberate fictional departure.

Every decision file must include:
- YAML frontmatter (`id`, `date`, `authority_level: 2`, `status: approved`).
- Exact question or conflict decided.
- Verbatim or tightly faithful summary of the user's ruling.
- Exact list of records updated, proposals superseded, and deliberate ambiguities preserved.
