---
name: genre-crime-noir
description: >
  Directs crime fiction, hardboiled, neo-noir, heist, and underworld storytelling
  centered on moral compromise, institutional corruption, criminal logistics, fatalistic
  momentum, and taut unsentimental atmosphere. Use when plotting or drafting stories
  about criminals, compromised investigators, grifts, syndicates, cover-ups, or ordinary
  people sliding past the point of no return. Not for fair-play puzzle whodunits or
  deductive detective methodology (use genre-mystery-detective), interior gaslighting
  thrillers (use genre-psychological-thriller), general clue-ledger mechanics (use
  mystery-suspense-intrigue), or generic event-fallout tracking (use narrative-events-consequences).
---

# Crime Fiction & Noir

Owns the craft of crime fiction and noir—stories driven by transgression, complicity, economic desperation, institutional rot, and the unforgiving arithmetic of criminal choices, where solving or pulling off the job never restores clean moral order.

## When to use

- Designing noir, neo-noir, hardboiled, caper/heist, cartel/syndicate, or small-town rural-noir novels (`creation`, `development`).
- Engineering criminal logistics (fencing, laundering, alibis, informants, disposal, turf friction, police pressure) so illegal operations feel genuinely workable and genuinely fragile (`development`, `drafting`).
- Calibrating noir moral gravity—temptation, sunk-cost escalation, compromised loyalties, and bleak or iron-edged atmosphere—without collapsing into parody (`drafting`, `modification`).
- Auditing a crime novel whose underworld feels cinematic-but-fake, whose crimes carry zero practical consequences, or whose voice slips into stale 1940s pastiche (`analysis`, `audit`).

**When not to use:** Hand off solvable clue puzzles, amateur sleuths, cozies, and fair-play reveals to `$genre-mystery-detective`, claustrophobic mental-unraveling suspense to `$genre-psychological-thriller`, courtroom or clinical procedure to `$genre-legal-medical-thriller`, and clue/secret ledger mechanics to `$mystery-suspense-intrigue`.

## Inputs and project memory

- **Read first (when a project exists):** `PROJECT.md`, `CREATIVE-BRIEF.md`, `STYLE-GUIDE.md`, `CANON.md`, `indexes/characters.json`, `indexes/events.json`, `indexes/knowledge.json`, `indexes/relationships.json`, `world/politics/`, `world/organisations/`, and `research/`.
- **Write / update (only during `creation` / approved `development` / `modification`, never during read-only `analysis`):**
  - `world/organisations/*.md` & `world/politics/*.md` — document syndicate hierarchies, dirty institutions, cash flows, territorial borders, and informal street rules.
  - `events/*.md` & `indexes/events.json` — log crimes, cover-ups, witnesses, physical traces, and retaliatory ripples.
  - `indexes/knowledge.json` — track who holds leverage, kompromat, alibi testimony, or knowledge of a betrayal.
  - `revisions/change-log.md` — log changes to criminal plans, bodies, or institutional cover-ups.

## Workflow

1. **Establish the crime sub-contract.** Confirm in `CREATIVE-BRIEF.md` which crime engine leads: **classic/neo-noir** (protagonist trapped by their own greed, obsession, or fatal flaw), **hardboiled** (flawed investigator navigating systemic corruption), **heist/caper** (competence porn under escalating friction), or **underworld/criminal protagonist** (power, paranoia, and survival inside an illicit economy).
2. **Build the criminal economy before the plot.** Follow the money and leverage. Who owns the ports, unions, bail bonds, crooked lawyers, local council, or corner distribution? Every crime disturbs someone else's revenue stream or political shield.
3. **Design criminal logistics with real failure points.** Map how the job, murder, grift, or cover-up actually executes: tools, cash conversion, digital/CCTV/forensic trails, unreliable accomplices, and timing gaps. Never let a heist succeed through hand-waved genius or fail solely through sudden stupidity.
4. **Trap the protagonist in sunk-cost complicity.** In noir, the first bad choice looks survivable; each effort to conceal or fix it requires a worse compromise. Ensure the protagonist's *own* desires—not just bad luck—tighten the noose.
5. **Embed institutional rot as an active environment.** Police, prosecutors, city hall, banks, or corporate boards should have bureaucratic self-interest, turf wars, and selective blindness—making "just go to the cops" credibly futile or lethal.
6. **Tune voice and atmosphere to concrete materiality.** Ground noir tone in physical texture—grease, fluorescence, damp wool, cheap motels, sun-bleached strip malls, ledger ink, bruising—avoiding melodramatic brooding or cartoon fedora clichés.
7. **Sync project memory.** Log all criminal acts, witnesses, physical evidence, financial debts, and broken loyalties in `indexes/events.json`, `indexes/knowledge.json`, and `relationships/`.

## Craft principles and decision rules

### Crime subgenre levers — pick the right engine

| Subgenre | Protagonist posture | Core tension | Typical ending gravity |
|----------|---------------------|--------------|------------------------|
| **Noir / Neo-noir** | Compromised insider, desperate schemer, or self-deceiving ordinary person | Can they escape the trap they helped build? | Ironic ruin, hollow survival, or Pyrrhic escape |
| **Hardboiled** | Cynical yet quietly principled outsider (PI, journalist, disgraced cop) | Can truth be forced out without being bought or broken? | Case exposed, system mostly intact, personal cost paid |
| **Heist / Caper** | Specialist crew executing a high-friction plan | When the plan fractures, can improvisation outrun greed and betrayal? | Clean score, double-cross reversal, or bittersweet getaway |
| **Underworld saga** | Operator rising or clinging to power inside an illicit hierarchy | How long before ambition, informants, or succession devour them? | Isolation at the top, violent deposition, or grim continuity |

### Craft rules that defeat crime-fiction clichés

- **Crime is logistics plus human weakness:** Great crime fiction treats burglary, smuggling, blackmail, and disposal as dirty labor performed by stressed, imperfect people—never effortless movie choreography.
- **No cartoon mob bosses or effortless femme fatales:** Every conspirator has bills, fears, vanity, family ties, or exit fantasies. If a character seduces or manipulates the protagonist, give her (or him) an active independent goal, concrete constraints, and plausible leverage—never mere vampish mystique.
- **Violence is brief, ugly, and consequential:** Show the physical aftermath—swollen knuckles, ringing ears, shock, cleanup, missing tools, unexpected witnesses—so violence raises stakes instead of numbing the reader.
- **Sunlit noir works as well as rain-slicked alleys:** Strip-mall Florida, desert border towns, suburban HOA fraud, and gleaming corporate towers carry full noir menace when moral rot contrasts with bright ordinary surfaces.

### Honoring intentional user subversion

- **Never mandate a tragic or nihilistic ending.** If `CREATIVE-BRIEF.md` wants a buoyant caper where the crew walks away rich, a redemptive exit from crime, or genuine institutional justice won at high cost, build the logistics to make that win *earned*, not forced back into fatalism.
- **Never force hardboiled voice onto literary or comic crime.** Elmore Leonard-style dry deadpan, spare minimalist prose, or lush character-driven crime are equally valid; match `STYLE-GUIDE.md`.
- **Honor non-cynical detectives or warm community crime.** If the author deliberately subverts noir bleakness with unexpected solidarity or mercy, keep the world's dangers real so the mercy hits harder.

## Gotchas

- **Fedora pastiche and simile overload** -> Every paragraph drips with forced 1940s slang ("she walked in like a loaded revolver") in a modern setting -> Strip out parody wisecracks; earn noir edge through sharp observation, short declarative weight, and unsentimental phrasing.
- **Magic criminal competence / magic criminal idiocy** -> Characters execute an airtight heist with zero hiccups, then suddenly leave their fingerprints or confess in public so the plot can turn -> Plant specific logistical compromises, greed, impatience, or external friction *before* the plan breaks.
- **Consequence-free bodies and gunshots** -> Shootouts in residential neighborhoods draw no patrol cars, CCTV, ballistic trails, or missing-person inquiries -> Route every violent or public crime through `$narrative-events-consequences` and log witnesses/traces in `indexes/events.json`.
- **One-dimensional femme fatale or brute enforcer** -> Supporting criminals exist only to betray on cue or absorb punches -> Give every underworld figure an independent exit strategy, vulnerability, and private code.
- **Confusing crime-noir with a fair-play whodunit** -> Withholding the protagonist's own scheme unfairly or pivoting mid-book into a neat parlor deduction -> Check `CREATIVE-BRIEF.md`; in noir, tension lives in *complicity and exposure*, not puzzle parlor games.

## Verification

- **Automated (when Python and project directory are available):**
  - `python3 scripts/continuity-audit.py <project-dir>` — checks witness knowledge, missing physical traces, and character whereabouts.
  - `python3 scripts/timeline-check.py <project-dir>` — verifies heist timing, alibi windows, and travel feasibility.
- **Manual fallback checklist:**
  1. Criminal methods (money movement, entry, disposal, leverage) withstand basic real-world scrutiny without magic shortcuts.
  2. Every crime generates downstream logistical, legal, financial, or retaliatory consequences.
  3. The protagonist's trouble stems partly from their own choices or blind spots, not pure external misfortune.
  4. Institutions (police, courts, employers, syndicates) act from self-interest and bureaucratic inertia rather than omni-competence or cartoon evil.
  5. Voice and ending honor `STYLE-GUIDE.md` and any intentional subversion of noir fatalism in `CREATIVE-BRIEF.md`.

## Related skills

- `$genre-mystery-detective`: Fair-play puzzles, sleuth methods, and cozy/procedural conventions.
- `$mystery-suspense-intrigue`: Structuring double-crosses, hidden crime timelines, and faction incentives.
- `$narrative-events-consequences`: Tracking realistic forensic, legal, witness, and reputational fallout of crime.
- `$betrayal-and-loyalty`: Engineering double-crosses, informants, and fractured criminal alliances.
- `$world-politics-economy`: Building believable criminal markets, corrupt institutions, and illicit economies.
- `$domain-research-protocol`: Verifying real-world forensics, policing, money laundering, or heist mechanics.
- `$genre-tragedy`: When fatal flaw and inescapable downfall form the primary emotional engine.
