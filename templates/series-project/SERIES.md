---
series_id: "{{SERIES_SLUG}}"
title: "{{SERIES_TITLE}}"
primary_genre: "{{PRIMARY_GENRE}}"
planned_books: {{PLANNED_BOOKS}}
status: "planning"
canon_authority: "user"
---

# {{SERIES_TITLE}}

**Genre:** {{PRIMARY_GENRE}}  
**Planned volumes:** {{PLANNED_BOOKS}}

## Series Premise

{{CONCEPT}}

## Volume Registry

Registered volumes live under `books/` and are indexed in `indexes/series-manifest.json`.
Run `python3 scripts/series-audit.py .` after any cross-book update or volume handoff.
