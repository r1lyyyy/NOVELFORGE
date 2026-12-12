---
name: world-society-culture
description: >
  Develops fictional and subcultural languages, naming conventions, dialects, slang,
  religions, belief systems, rituals, customs, etiquette, social classes, family
  structures, education, food, fashion, art, music, and leisure in world/culture/.
  Use when designing how a society lives day to day, differentiating classes or
  communities, building believable lived religions, or grounding naming and social
  taboos. Not for line-level spoken dialect in dialogue (use dialect-multilingual-speech),
  individual character psychology (use character-psychology), state laws and economies
  (use world-politics-economy), or real-world cultural research (use domain-research-protocol).
---

# World Society & Culture

Builds textured, internally varied societies — daily customs, belief systems as actually lived, class codes, family structures, food, clothing, art, and language registers — stored cleanly in `world/culture/`. Prevents flat "planet of hats" monocultures by grounding cultural habits in material reality, history, and internal disagreement.

## When to use

- Designing a fictional society, subculture, diaspora, religious tradition, class hierarchy, or neighborhood community (`creation`).
- Grounding everyday material life: meals, garments, greetings, courtship, funerals, schooling, slang, music, or hospitality rules (`development`).
- Differentiating social strata, urban vs rural habits, generational divides, or competing religious sects within the same setting (`development`).
- Auditing a setting for monocultural flatness, hollow naming conventions, or disembodied lore (`analysis` / `audit`).

**When not to use:** Hand off line-by-line dialect cadence and code-switching in scenes to `$dialect-multilingual-speech`, individual belief internalization to `$character-psychology`, formal governments, courts, and markets to `$world-politics-economy`, and real-world cultural or religious verification to `$domain-research-protocol`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CANON.md`, `STYLE-GUIDE.md`, `STORY-BIBLE.md`, `indexes/locations.json`, and existing records in `world/geography/`, `world/history/`, `world/politics/`, and `world/culture/`. Inspect `indexes/characters.json` so naming patterns and social backgrounds stay consistent across the cast.
- **Write / update (only during execution, creation, or modification — never during pure analysis):**
  - Create or update structured records in `world/culture/` (e.g., `world/culture/culture-<slug>.md`, `world/culture/religions-and-rituals.md`, `world/culture/languages-and-naming.md`, `world/culture/daily-life-and-class.md`) with explicit `canon_status`.
  - Sync brief cultural hooks into affected `world/geography/loc-*.md` (`Local customs, dialect cues, and etiquette`) and `STORY-BIBLE.md`.
  - Append a record to `revisions/change-log.md` if altering established cultural canon (plus `revisions/chg-NNN.md` for retcons).

## Workflow

1. **Anchor culture in geography, history, and economy.** Read `world/geography/`, `world/history/`, and `world/politics/` first. Derive staples, textiles, housing, and anxieties from climate, trade access, scarcity, and past trauma.
2. **Select the active cultural axes.** Focus depth on the domains that will actually surface in scenes rather than filling empty encyclopedia templates:
   - Food, drink, and table hierarchy
   - Clothing, grooming, modesty, and visible status markers
   - Kinship, marriage, inheritance, and child-rearing
   - Religion as practiced vs preached (daily charms, oaths, taboos, funerary fear, clergy funding)
   - Class codes, etiquette, deference, and social-climbing shibboleths
   - Education, literacy, and apprenticeship pathways
   - Language registers, naming structures, idioms, and profanity
   - Art, music, storytelling, sport, and gossip channels
3. **Build internal fault lines.** For every norm you create, define at least two ways people inside that same society bend, resent, commercialize, or argue over it (old vs young, wealthy vs precarious, orthodox vs folk, capital vs provinces).
4. **Establish language flavor without unreadable clutter.** Define naming syntax (given name, patronymic, house/clan, honorifics, diminutives), high vs low speech registers, and domain-rooted metaphors (maritime, agricultural, clerical, industrial) without drowning prose in invented jargon.
5. **Persist and cross-check.** Write `world/culture/*.md`, check cast names in `indexes/characters.json` for coherence, sync local notes in `world/geography/loc-*.md`, and flag unapproved choices `tentative_canon` or `proposed`.

## Craft principles and decision rules

- **Anti-Monoculture Principle:** No real community shares one uniform personality ("the stoic northerners", "the treacherous merchants"). Define shared *pressures and reference points* — what everyone knows they are judged against — rather than assigning every member the same temperament.
- **Material roots before aesthetic vibes:** Before picking costumes or banquets, ask what grows locally, what must be imported at steep cost, what fuel heats the stove, and whose labor cleans the garment. Silk in a humid port means trade wealth; scorched barley flatbread means timber scarcity.
- **Lived religion beats pantheon spreadsheets:** Readers feel belief systems through *practice*, not deity catalogs:

| Weak generic worldbuilding | High-craft lived culture |
|----------------------------|--------------------------|
| "They worship seven gods of fire, sea, and justice." | "Dockworkers spit on iron bolts before untying a hawser; priests sell stamped lead seals that widows sew into coat linings; reformist magistrates fine both." |
| "Honor is very important to them." | "Refusing a second cup of tea ends a negotiation cleanly; accepting it and later breaking terms gets your workshop boycotted by the street guild." |
| "The upper class hates the lower class." | "Old money wears unpolished brass to look effortlessly austere; newly rich factors over-dye their cuffs and still mispronounce three court vowels." |

- **Etiquette is weaponized intimacy:** Polite rules exist to create friction — how you signal contempt while staying technically courteous, who pours first, whose name you may shorten, and what favors create unpayable social debt.
- **Respect real-world inspiration without caricature:** When drawing on real historical or contemporary cultures, pair with `$domain-research-protocol` and avoid flattening living traditions into exoticized stereotypes or composite mashups stripped of internal context.

## Gotchas

- **Planet-of-hats societies** -> assigning one trait ("warlike", "scholarly", "peaceful") to an entire ethnic group or city -> define internal class, generational, and regional tensions inside the culture before introducing characters from it.
- **Apostrophe-soup naming and fake archaic diction** -> naming every institution with random punctuation (`K'thara'vel`) or making everyone talk like a Renaissance Faire -> establish a simple, consistent phonological palette and clear register rules aligned with `STYLE-GUIDE.md`.
- **Deity catalogs with zero social footprint** -> writing 400 words of creation myth while characters act like secular 21st-century moderns -> tie belief to daily swearing, oaths, calendar rhythms, charity, guilt, and funerals.
- **Modern universalist etiquette hiding in costume** -> fictional aristocrats or frontier villagers defaulting to contemporary HR-style politeness and egalitarian assumptions -> specify concrete deference gestures, taboos, and blind spots specific to the society.
- **Ignoring women, children, elders, and domestic labor** -> building only warriors, kings, and taverns -> account for how households eat, care for dependents, inherit property, and pass down craft knowledge.

## Verification

- **Automated (when Python is available):**
  - `python3 scripts/validate-project.py <novel-dir> --strict` — verify project records remain valid after updates.
  - `python3 scripts/reference-check.py <novel-dir>` — verify `loc-*`, `org-*`, and `char-*` cross-references in `world/culture/` resolve.
- **Manual fallback checklist:**
  - Every designed society shows internal variation (at least class, regional, or generational tension) rather than a single monolithic stereotype.
  - Food, dress, housing, and rituals fit the climate and economy established in `world/geography/` and `world/politics/`.
  - Naming patterns and honorifics align with existing cast names in `indexes/characters.json` and tone boundaries in `STYLE-GUIDE.md`.
  - Any speculative belief claims align with (or deliberately contrast against) `indexes/world-rules.json`.

## Related skills

- `$world-geography-places`: supplies the climate, terrain, and resources that shape material culture.
- `$world-history-lore`: provides the founding myths, migrations, and shared wounds that animate traditions.
- `$world-politics-economy`: connects class norms and religious institutions to formal power, law, and wealth distribution.
- `$world-consistency-integration`: embeds customs and idioms into scenes through habit and friction instead of exposition.
- `$dialect-multilingual-speech`: executes spoken regional cadence, slang, and code-switching cleanly in dialogue.
- `$character-voice-mannerisms`: translates cultural etiquette and register into individual character speech and posture.
- `$domain-research-protocol`: verifies real-world cultural, religious, culinary, and linguistic details.
