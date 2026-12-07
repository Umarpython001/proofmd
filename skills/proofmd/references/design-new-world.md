# Create or replace the visual world

Use this when `design-flow.md` step 1 found an empty, unstyled or to-be-replaced README. Load `design-flow.md` first and finish its steps 1 to 3 before starting here. The "world" is the whole visual identity of this profile: palette, type, image style, layout grammar, and the one signature element a visitor remembers.

## 1. Name what this profile must do

Write, in your working notes:

- the owner's mechanism in one sentence: what they actually build or do that someone else could not truthfully claim, taken from the evidence ledger;
- the visitor's real scene: who lands here, from where (a job application, a PR, a tweet), and how long they stay;
- the owner's cultural home: where they live and study, their communities, what they read and use daily;
- what the first viewport must prove.

Then write the rut for this profile: the README this owner's category would normally get (see `design-flow.md` step 4), and its predictable opposite. Both are banned from the candidate list.

If the owner's answers or name paint their own picture (a username like "pixelwizard", a stated metaphor, a project name), the literal reading of it joins the rut. Spend at most one candidate on it.

## 2. List seven candidate worlds

From the owner's and visitor's cultural world, list seven concrete visual systems, artifacts, places or rituals they know by heart, but have never seen applied to a GitHub profile. Familiar world, unexpected application: a world nobody recognises carries no meaning, and a world everyone has already seen on GitHub is the rut.

For each, write two lines:

- why it resonates and can carry the owner's mechanism;
- how it looks: background and main colours, type voice, and the one signature that makes it recognisable.

Order them by resonance, strongest first.

Where to look: physical artifacts (tickets, packaging, signage, records), places, rituals, and also graphic and screen traditions: notation systems, publications, transit maps, identity programmes, data graphics, interfaces people read daily. A nameable system (a poster school, a documentation standard) counts as a concrete candidate. Also ask: what would this profile look like as a physical object? What did this kind of thing look like before the web?

Guards:

- On a Persuade or Experience profile, the tools developers use (terminals, IDEs, code editors, commit graphs) count toward the rut: at most one candidate.
- On a Read profile, never use those tools as the world at all: a terminal on a profile comes back as a costume.
- Near-duplicates count once.
- If more than three of the seven come from the same kind of material (all print, all signage, all screens), you stopped at the obvious. Dig until the list covers at least three kinds.
- Every candidate must survive GitHub: buildable as static SVG plus Markdown, readable in both themes. Replace any that is not before the roll, never after.

## 3. Turn candidates into directions

For each of the seven, write a complete direction: the world (palette, type, image style) joined to a concrete first viewport (exactly what the header shows, what text sits under it, what the visitor reads first). A world with no first viewport is a mood, not a direction.

## 4. Roll

Run `python <skill folder>/scripts/roll.py --scope direction --count 7`. It prints one assigned index. Build that direction; do not substitute your favourite. Your top-ranked direction is the one every run converges on, which is why the dice choose.

If `references/worlds.md` exists, the script also deals two challenger worlds from it. For each challenger:

1. **Fuse it.** Rewrite it as a direction for this owner: the challenger supplies the look and its rules, the evidence supplies every fact.
2. **Judge it** against the assigned direction on exactly two questions: would this visitor recognise and respond to it, and does it make the owner's work clearer?
3. **Give a verdict:** *wins* (better on both: it becomes the lead), *competitive* (better on one: it stays as a full alternate), or *declined* (worse on both).
4. **Take one discipline from each declined challenger.** Name the one rule of its system the assigned direction lacks (committing to one colour across the whole header, using real density, a strict grid) and add it to the assigned direction as a named line: "From <challenger>: <rule>". Take the discipline, never the clothes: a specific shape, motif, font or border style is clothes.

Skip the roll only when the owner has already described the whole direction in words you can quote: both the world and what the header shows. Record their words in the contract. Anything less (a colour, a vibe, a reference README) rolls.

A README the owner points to as inspiration sets the quality bar, not the world. Match its level of finish and commitment; never its layout, shapes or motifs.

## 5. Present

Show the choice in one structured question:

- **The assigned direction** first, fully committed, with any discipline taken from declined challengers as named lines.
- **Winning or competitive challengers** as full alternates.
- **ProofMD's pick:** your own top-ranked direction, if the roll did not land on it, with an honest risk line naming how familiar it is. One pick, never a ranked list.
- **The standard option:** a clean, conventional profile README done well. Always present, never recommended.

Each option has the same anatomy:

- world (palette, type, signature);
- first viewport;
- visitor path: section order and where the visitor goes next;
- honest risk.

For each full option, write a first-viewport preview to `.proofmd/previews/direction-<n>.svg` (light version is enough) and give the paths, so the owner judges pictures, not adjectives.

Offer re-roll with an optional one-line steer: *plain* (a fresh hand), *safer* (more conventional candidates plus the standard option), *bolder* (only unexpected worlds). Re-rolling eliminates every direction already shown. After two re-rolls in a row, ask what is missing instead of rolling again.

If the owner picks the standard option, build it at full quality with no smuggled quirks.

## 6. Write the direction contract

Before any SVG or Markdown, write this to `.proofmd/design.md` under `## Direction contract`, about 150 words:

- **THESIS:** the one idea this profile owns, and the default arrangement it refuses.
- **OWN-WORLD:** palette (light and dark), type voice, image style, signature element. Specific enough to recognise with all the text removed.
- **STORY:** what the visitor understands, believes, and does next.
- **FIRST VIEWPORT:** exactly what shows before scrolling, and at what size.
- **SECTIONS:** order and the job of each.
- **GITHUB:** the techniques used, each confirmed in `github-rendering.md`.

If any line reads like a mood ("clean and modern", "playful energy"), the direction is not decided. Go back.