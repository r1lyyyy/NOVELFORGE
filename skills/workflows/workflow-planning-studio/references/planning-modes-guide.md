# Planning Modes & Non-Destructive Sandbox Guide

## 1. Non-Destructive Sandbox Convention

Store exploratory branches under `outlines/sandbox/<slug>.md` with frontmatter:

```yaml
---
doc_type: "planning_branch"
canon_status: "proposed"
branch_id: "ending-option-b"
---
```

Never copy sandbox data into `indexes/*.json` until the branch is selected and logged in `decisions/dec-NNN.md`.

## 2. Mode Templates

- **Plot Simulator:** For a proposed decision X, trace: (1) Immediate physical/legal fallout, (2) Who learns of X and who stays ignorant, (3) Which relationship breaks or shifts, (4) What new constraint X imposes 5 chapters later.
- **Ending Laboratory:** Compare 3 candidate endings across: *Central promise fulfilled?*, *Character arc paid honestly?*, *Thematic question deepened rather than preached?*, *Emotional aftertaste?*
- **Story Stress Tester:** Test the outline against 5 failure modes: *Passive protagonist*, *Coincidence rescue*, *Midpoint sag*, *Telegraphed twist*, *Unpaid setup*.

## 3. `outlines/chapters.json` Schema (for `scripts/outline-sync.py`)

```json
{
  "schema": 1,
  "chapters": [
    {
      "id": "ch-01",
      "file": "ch-01.md",
      "title": "The Salt Ledger",
      "pov_character": "char-mira",
      "target_words": 3000,
      "purpose": "Establish harbor archive and discover the brother's signature."
    }
  ]
}
```
