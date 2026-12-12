# Controlled Lifecycle States

## Character lifecycle states

Every character in `indexes/characters.json` must hold exactly one of these 14 states. Never conflate absence, disappearance, presumed death, and confirmed death.

| State | Directory | Meaning | Allowed on-page appearances |
|-------|-----------|---------|-----------------------------|
| `planned` | `characters/active/` | Concept exists; not yet placed in draft | None (planning only) |
| `unintroduced` | `characters/active/` | Exists in world/outline; not yet entered story | May be mentioned only if `first_mention_chapter` recorded |
| `introduced` | `characters/active/` | First on-page entrance completed | Normal appearances |
| `active` | `characters/active/` | Currently participating in the narrative | Normal appearances |
| `injured` | `characters/active/` | Active with unresolved injury (`active_injuries` non-empty) | Normal appearances; injuries must affect physical action |
| `missing` | `characters/absent/` | Whereabouts unknown to other characters (and optionally reader) | Flashbacks, off-page POV if intentional, or return chapter |
| `absent` | `characters/absent/` | Temporarily off-page for known reasons (travel, distance, time skip) | Off-page references, letters, or return chapter |
| `captured` | `characters/absent/` | Detained/imprisoned; agency constrained | Only in captivity scenes or rescue/escape scenes |
| `presumed_dead` | `characters/absent/` | Characters/reader believe them dead; death NOT confirmed | Hidden survival scenes, flashbacks, or return reveal |
| `confirmed_dead` | `characters/deceased/` | Canonically dead; historical file preserved forever | Flashbacks, memories, recordings, letters, corpses, ghosts (if world rules allow) |
| `resurrected` | `characters/active/` | Previously `confirmed_dead`, returned under explicit world rules | Normal appearances after `resurrection_order`; `death_history` retained |
| `retired` | `characters/absent/` | Narrative role concluded peacefully; remains alive in world | Optional cameos or mentions |
| `departed` | `characters/absent/` | Left the setting/story deliberately; may return | Letters, reports, or deliberate return |
| `unknown` | `characters/absent/` | Deliberately ambiguous status (`canon_status: deliberately_ambiguous`) | Per user intent |

## Plotline lifecycle states

| State | Meaning | Audit rule |
|-------|---------|------------|
| `proposed` | Idea only, not yet canon | Ignored as unmet obligation |
| `planned` | Approved for future introduction | Tracked in roadmap |
| `introduced` | Hook planted on page | Expect active escalation |
| `active` | Currently advancing | Normal tracking |
| `developing` | Mid-arc escalation | Normal tracking |
| `intersecting` | Actively colliding with another plotline | Verify shared event/character links |
| `complicated` | New obstacle or reversal added | Verify dependency updates |
| `suspended` | Deliberately paused with explicit reason | Exempt from short-term dormancy warning |
| `dormant` | Untouched across multiple chapters | Flagged if untouched past `dormant_threshold_chapters` |
| `resolved` | Concluded; historical record preserved | Must have `resolved_chapter` |
| `abandoned` | Deliberately dropped by user decision | Must link a `decisions/dec-*` record; distinct from forgotten |
| `reopened` | Previously resolved/dormant, now active again | Retain prior resolution note in history |
