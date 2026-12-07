# Upgrade within an established look

Use this when `design-flow.md` step 1 found an established look the owner keeps. Load `design-flow.md` first.

The look stays fixed: palette, type, image style and signature elements carry over. What changes is structure: what leads, what order sections come in, how projects and evidence are grouped, what the visitor reads first and where they go next.

## 1. Derive structures

From the content (the evidence ledger, the owner's answers) and the visitor's behaviour, derive five to seven structures that are materially different from each other, ordered by how well they serve the visitor. Materially different means a different first viewport or a different reading path, not the same sections reordered by one place.

Examples of real differences:

- Projects lead, with the bio folded into one line under the header.
- One flagship project gets the first viewport; everything else is a compact index below.
- Contributions to other people's repos lead, for a maintainer audience.
- A timeline of what the owner built, newest first.

The current README's own structure counts as one of the five to seven, never more than one.

## 2. Roll

Run `python <skill folder>/scripts/roll.py --scope structure --count <n>` where `n` is how many structures you listed. It prints three indices: show those three structures, in that order, with the first as the lead. Do not swap in your favourite. The roll is there because your top-ranked structure is the one every run would produce.

Skip the roll for a local addition or a precise request ("move projects above the bio"); just do it.

## 3. Present

Show the three as options of equal weight in one structured question. For each:

- a name and one line on what the visitor sees first;
- the section order;
- a preview: write a rough SVG of the first viewport to `.proofmd/previews/structure-<n>.svg` in the established look, and give the path so the owner can open it;
- an honest risk line (what this structure gives up).

Offer re-roll with an optional one-line steer. The owner locks one. Their pick is the composition the build must match.

## 4. Continue

Write the direction contract (see `design-new-world.md` step 6, with OWN-WORLD copied from `.proofmd/design.md`), then build.