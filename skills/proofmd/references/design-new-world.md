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

## 4. Pick the skeletons that fit

The roll filters by mode for you. You only judge evidence volume: which skeletons need more than the ledger holds (read each one's **Fits** line in `references/skeletons.md` section 7; you don't need the rest of that file yet). Judge fit by the ledger only, not by which of your seven directions you like: a skeleton is dropped because the ledger can't fill it, never because it clashes with one direction.

As a guide: K3 needs 12+ projects; K2 needs rich history; K4 and K5 need real outcomes or numbers; K11 suits only owners with a known body of work.

If fewer than three fit, roll directions alone: `python <skill folder>/scripts/roll.py --scope direction --count 7`. It prints one assigned index, and you derive the arrangement from that direction as before.

## 5. Roll combos

Run:

```
python <skill folder>/scripts/roll.py --scope combo --directions 7 --mode <persuade|read|experience> --drop <IDs the ledger can't fill>
```

It prints the skeletons left after filtering, then the combos. (`--skeletons K1,K8,...` names the list yourself instead.)

It deals seven combos: each of your seven directions once, in random order, each paired with a skeleton. Skeletons are each used once before any repeats, and a spare is dealt when one is left over. Build all seven as dealt; do not substitute your favourite direction or skeleton. Your top-ranked pairing is the one every run converges on, which is why the dice choose.

For each combo, paint the skeleton with the direction: the direction sets the palette, type, image style and signature; the skeleton sets which modules appear, in what order and in what form. Where they pull apart, the direction adapts the module's form (a card row becomes a strip of tickets, a table becomes a ledger page); the order of modules stays.

Use the spare skeleton only when a pair truly can't be built on GitHub (for example a text-only skeleton under a direction whose whole idea is one large picture). Say in one line why, then swap that combo's skeleton for the spare. If there is no spare, swap skeletons between two combos so both can be built. Never swap because another pairing looks better.

Draft skeletons are marked `[Draft]` in the output. Tell the owner they haven't been built and checked on GitHub yet.

If `references/worlds.md` exists, the script also deals two challenger worlds from it. Judge each against combo 1's direction, on combo 1's skeleton:

1. **Fuse it.** Rewrite it as a direction for this owner: the challenger supplies the look and its rules, the evidence supplies every fact.
2. **Judge it** against combo 1's direction on exactly two questions: would this visitor recognise and respond to it, and does it make the owner's work clearer?
3. **Give a verdict:** *wins* or *competitive* (better on both, or on one: it becomes an extra combo, 8 or 9, on combo 1's skeleton), or *declined* (worse on both).
4. **Take one discipline from each declined challenger.** Name the one rule of its system combo 1's direction lacks (committing to one colour across the whole header, using real density, a strict grid) and add it as a named line: "From <challenger>: <rule>". Take the discipline, never the clothes: a specific shape, motif, font or border style is clothes.

Skip the roll only when the owner has already described the whole direction in words you can quote: both the world and what the header shows. Record their words in the contract. Anything less (a colour, a vibe, a reference README) rolls. If they named a skeleton too, use it; otherwise roll combos with their direction fixed as every combo's direction.

A README the owner points to as inspiration sets the quality bar, not the world. Match its level of finish and commitment; never its layout, shapes or motifs. If they like its structure, extract its skeleton (`skeletons.md` section 5) and add it to the roll's skeleton list.

## 6. Present

Show the options in a numbered table in your message, then ask the owner to reply with a number. The structured question tool holds only four options, so don't squeeze seven into it. The options:

- **The seven dealt combos**, in dealt order, each fully committed, with any discipline taken from declined challengers as named lines.
- **Winning or competitive challengers**, as extra combos.
- **ProofMD's pick:** your own top-ranked direction with the skeleton you think suits it best, if the roll did not deal that pairing, with an honest risk line naming how familiar it is. One pick, never a ranked list.
- **The standard option:** a clean, conventional profile README done well. Always present, never recommended.

Each option has the same anatomy:

- world (palette, type, signature);
- skeleton: its name, its source profile, and its modules in order, *with this owner's real content named* ("Featured projects: Sovra, StakeSync, BlockRouter");
- first viewport;
- honest risk, for the direction and for the skeleton.

For each full option, make a preview so the owner judges pictures, not adjectives. Write `.proofmd/previews/spec.json` (format in the header of `scripts/previews.py`): per combo, its palette, a rough SVG sketch of its first viewport (a few shapes and the real name and tagline, drawn in a 960-wide box; light version only), and its modules as `[label with the owner's real content, height, columns]`. Then run:

```
python <skill folder>/scripts/previews.py .proofmd/previews/spec.json
```

It draws each combo as `combo-<n>.svg` (the first viewport at full size, then the rest as labelled blocks at their real relative heights) plus `index.html` showing them side by side. Give the owner the `index.html` path. Owners often pick straight from that page, so make every sketch honest about what the real header will show.

Let the owner mix: the direction of one combo with the skeleton of another is a valid pick. Then ask whether to drop, add or swap any module (`skeletons.md` section 1, step 5).

Offer re-roll with an optional one-line steer: *plain* (a fresh hand), *safer* (more conventional candidates plus the standard option), *bolder* (only unexpected worlds), *keep the looks* (same directions, new skeletons) or *keep the layouts* (same skeletons, new directions). Re-rolling eliminates every direction and skeleton already shown, except the half the owner asked to keep. After two re-rolls in a row, ask what is missing instead of rolling again.

If the owner picks the standard option, build it at full quality with no smuggled quirks.

## 7. Write the direction contract

Before any SVG or Markdown, write this to `.proofmd/design.md` under `## Direction contract`, about 150 words:

- **THESIS:** the one idea this profile owns, and the default arrangement it refuses.
- **OWN-WORLD:** palette (light and dark), type voice, image style, signature element. Specific enough to recognise with all the text removed.
- **STORY:** what the visitor understands, believes, and does next.
- **FIRST VIEWPORT:** exactly what shows before scrolling, and at what size.
- **SKELETON:** its ID and name, or "derived" if no skeleton was rolled.
- **SECTIONS:** each module in order, with its form, its job and its source in the ledger.
- **GITHUB:** the techniques used, each confirmed in `github-rendering.md`.

If any line reads like a mood ("clean and modern", "playful energy"), the direction is not decided. Go back.