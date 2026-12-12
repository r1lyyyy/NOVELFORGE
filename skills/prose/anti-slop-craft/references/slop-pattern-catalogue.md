# Slop Pattern Catalogue

## Contents

- How to use this catalogue
- Abstraction family
- Inflation family
- Profundity family
- Filtered perception family
- Symmetry and rhythm family
- Scene-mechanics family
- Register calibration (sparse vs lush styles)
- Chapter-level slop pass procedure

## How to use this catalogue

Each pattern lists: signature (how to recognise it), why it reads as generated, and the replacement discipline with a before/after example. Examples are illustrations, not replacement text — every fix must be re-derived from the actual story's particulars. The catalogue governs detection; the parent SKILL.md governs judgment.

## Abstraction family

**1. Placeholder nouns** — beauty, darkness, silence, memories, "a feeling", "something".
*Why it fails:* the reader receives a label instead of a perception; generated prose reaches for the category because it has no world to point at.
*Fix:* name the actual thing the scene owns. Before: "The silence between them had grown heavy." After: "Neither of them mentioned the cheque. The fridge cycled on, and she studied the oven dial."

**2. Unspecific emotion declarations** — "a wave of anxiety", "a surge of something like hope".
*Fix:* render the emotion's behaviour and thought-shape. Before: "Relief washed over him." After: "He laughed, one syllable, and had to put his hand on the counter."

**3. Placeless imagery** — moonlight on water, dust motes in light shafts, breath visible in cold.
*Why it fails:* stock imagery signals no specific setting; these images belong to everywhere, therefore nowhere.
*Fix:* if atmosphere is needed, generate the image from this place's actual inventory (the harbour's diesel sheen, the motel sign's dying neon letter).

**4. Universal claims** — "grief does strange things", "some people are just built that way".
*Fix:* cut, or convert to the character's specific observation. Universals are narrator-editorial; almost never earn their space.

## Inflation family

**5. Intensifier scaffolding** — very, suddenly, completely, deeply, truly, incredibly.
*Fix:* delete; replace propped words with precise ones. "Suddenly, the door slammed" — doors that slam are already sudden. "Very angry" → the character does what anger does here (folds a dish towel with excessive attention).

**6. Adjective stacking** — 2+ adjectives per noun as default ("the cold, gray, unrelenting sky").
*Fix:* one adjective maximum unless each earns its place by discriminating (not "old, weathered, gray barn" — one detail the POV would actually register).

**7. Adverb-propped weak verbs** — walked quickly, said quietly, looked carefully.
*Fix:* one precise verb or one concrete behaviour. "said quietly" → "said, under the television's noise".

**8. Elaborate synonym substitution** — ordinary things renamed for texture (orbs for eyes, "the golden orb descended").
*Why it fails:* lexical decoration signals performance, not perception; it is slop wearing formal dress.
*Fix:* the plain word, or a fresh specific image actually available to this perceiver.

## Profundity family

**9. Scene-ending thematic summary** — "Nothing would ever be the same", "It was the last time any of them spoke of it".
*Why it fails:* pre-digests meaning; states the significance the scene should have produced.
*Fix:* end on concrete action, image, or unsettled dialogue. The reader's inference is the effect.

**10. Moral explanation** — lines that tell the reader what to conclude about what just happened.
*Fix:* cut; if the scene cannot produce the conclusion, the scene needs work, not the explanation.

**11. Symmetric aphorism** — balanced philosophical one-liners ("You can't outrun the past; you can only learn to carry it").
*Fix:* in narration, cut. In dialogue, only if this specific character would talk in maxims — and then let other characters fail to be profound.

**12. Rhetorical question stacking** — narratorial questions doing emotional work ("How do you say goodbye to a city?").
*Fix:* convert to statement or image; one rhetorical question per several chapters is a ceiling.

## Filtered perception family

**13. Camera-crew filters** — she saw/heard/felt/noticed/watched/realized + image.
*Why it fails:* inserts a narrator between reader and world; doubles distance.
*Fix:* render the perception directly. Before: "She noticed that the window was open." After: "The window stood open; the curtain moved." Keep the filter only when perceiving is the event ("He watched her for a long time before he answered" — the watching is the action).

**14. Realisation verbs as plot devices** — "suddenly she realized that...".
*Fix:* dramatise the realisation's content arriving (the detail that prompts it, then the shift) rather than announcing it.

## Symmetry and rhythm family

**15. Triadic constructions as default** — "the fear, the anger, and the shame of it".
*Why it fails:* the balanced three-part list is a strong generated-prose signature; humans reach for it too, but rarely every page.
*Fix:* one specific, or an asymmetric pair; if a genuine triple exists in the story, use it once and let it count.

**16. Antithesis tic** — "not X, but Y" / "it wasn't X; it was Y" as a recurring move.
*Fix:* state the thing directly; reserve negation-frames for rare, earned corrections.

**17. Rule-of-two balanced clauses** — every sentence two evenly weighted halves ("The house was empty and the garden was wild").
*Fix:* vary weight and length; let some sentences lean, some lurch, some stop short.

**18. Participial opener chains** — "Standing at the window, she... / Watching the street, he... / Turning away, they...".
*Fix:* vary entries; participial chains also breed dangling modifiers.

## Scene-mechanics family

**19. Generic transitions** — "Later that day", "As the sun set", "Time passed" doing no work.
*Fix:* transition through content: the next scene's first line carries its own anchor (place, hour, body position).

**20. Unmotivated metaphor density** — figurative language arriving every paragraph regardless of register or perceiver.
*Fix:* metaphor is a perception by a particular mind; ration it by who is seeing, and let literal description carry what metaphor merely decorates.

**21. Repeated emotional beats** — the same reaction staged for the same stimulus (crying at every mention of the loss).
*Fix:* emotions evolve: numbness → irritation → displacement → grief at an unexpected trigger. Track the trajectory across chapters.

**22. Formulaic dialogue mechanics** — every exchange lands a comeback; every conversation closes its loops; "As you know" exposition.
*Fix:* belongs to `$natural-dialogue-craft` — route there.

## Register calibration

Slop is register-relative. Judge against `STYLE-GUIDE.md`:

- **Sparse/minimalist register:** flags 5, 6, 20 are near-absolute; 1–4 fatal; one image per page is lavish. Hemingway-mode: the iceberg does the work.
- **Middle commercial register:** the catalogue applies as written; most AI-flagged manuscripts live here.
- **Lush/literary register:** imagery density is licensed, but every image must be *earned* — particular to perceiver and moment, not inventory stock. Purple slop ("the ruby orb of dusk bled into the amethyst velveteen of night") fails not because it is lush but because it is generic lush. Lush prose still obeys: no placeholders, no intensity inflation, no stated profundity.

## Chapter-level slop pass procedure

1. Read for meaning; write a one-line statement of what each scene accomplishes.
2. Run `scripts/prose-audit.py <chapter>`; list flags as leads.
3. Sweep in this order: (a) scene endings — cut summaries/morals; (b) filters — un-camera the perception; (c) intensity — strip intensifiers, fix propped verbs; (d) abstractions — re-ground or cut; (e) imagery — verify each image is owned by this place/person; (f) sentence entries and shapes — vary.
4. Reread the chapter for the ear; mark any surviving hum.
5. Confirm no meaning drift: re-check the one-line scene statements against the revised text.
6. Log the pass in `revisions/notes-*.md` (patterns found, deliberate exceptions kept and why).
