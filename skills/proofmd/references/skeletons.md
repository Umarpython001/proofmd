# Skeletons

Load this before the combo roll (`design-new-world.md` step 4), or when deriving structures for an upgrade (`design-update.md` step 1).

A skeleton is the arrangement of a README: which parts exist, in what order, how they sit on the page, and the rhythm between them. It is not a look. The direction (the world) paints the skeleton; the evidence fills it. Two READMEs on the same skeleton should share nothing but their arrangement: different words, different assets, different palette and type.

That separation is why a skeleton library doesn't bring back the fill-in-the-blanks README. The generic README failed because its content and look were generic, not because it had a structure. Every good README has a structure; this file makes the choice of structure deliberate.

This file has two layers:

- **Modules** (section 6): the parts a README is built from, such as featured projects, experience or contact. Each module has one job, needs certain evidence, and can be built in a few forms.
- **Skeletons** (section 7): tested orders of modules, each taken from a real profile. A skeleton says which modules, in which order, in which form.

The owner can swap, drop or add modules inside a chosen skeleton. That is what makes a long README modular rather than a fixed template.

## 1. Choosing a skeleton

Skeletons are rolled together with directions: `design-new-world.md` steps 4 to 6 deal seven combos of a direction and a skeleton, and the owner picks one. This section covers the skeleton side.

1. **Filter.** List the IDs that fit:
   - the mode (each entry says which);
   - the evidence volume: never list a skeleton that needs more material than the ledger holds (see section 3).

   Don't filter by direction. The roll pairs them, and the direction adapts each module's form to fit.
2. **Owner's reference first.** If the owner gave a README they like for its structure, extract its skeleton (section 5) and add it to the list, labelled as theirs.
3. **Roll** with `--scope combo` (see `design-new-world.md` step 5).
4. **Present** each skeleton with its name, its source profile, and the modules it would use *with this owner's actual content named* ("Featured projects: Sovra, StakeSync, BlockRouter"), plus an honest risk line.
5. **Adjust.** Once the owner picks, ask whether to drop, add or swap any module. Show the modules the ledger could fill that the skeleton doesn't use.
6. **Record** the choice in the direction contract's SKELETON and SECTIONS lines: each module in order, its form, its job and its source in the ledger.

For an upgrade (`design-update.md`), the look stays fixed and only structures are rolled, with `--scope structure`. Fitting skeletons from section 7 may be among the five to seven structures listed there.


## 2. What good profile READMEs do

From a study of 205 profile READMEs on 2026-12-11: three hand-picked strong profiles (ladicodes, Kingvic300, Koded0214h), well-known engineers, and every profile linked from the three largest "awesome profile README" lists.

- **Almost none show proof.** Only 6 of 205 sampled READMEs put a number (stars, users, downloads) next to a project. 66 use a hosted stats card and 44 a stack of logo badges. The gap ProofMD fills is real.
- **The strong ones are specific.** Every project line names what it does and one proof: "(387k+ stars)" (steipete), "5M+ devs" (ahmadawais), "1M+ monthly signals" (Koded0214h), "2nd of 200+ teams" (Koded0214h). Vague lines ("passionate about clean code") don't appear in any of them.
- **Each module repeats one unit.** A card row, a bolded name with one line and a link, or a table row. The unit stays the same within a module, and that consistency gives the page its rhythm, even at 1,500+ words.
- **Long stays scannable through grouping.** H2 for modules, H3 for groups inside a big module (steipete's 9 project groups, Koded's 4), one-line entries, and `<details>` for the long tail ("200+ more repos", "Pre-AI projects").
- **Work comes before tools.** In all three references and in every strong example, projects and experience come before the tech stack. Stats and stack sit near the end, if they appear at all.
- **They end with a specific invitation.** Not "feel free to reach out", but who should get in touch, about what, and how ("if you're building developer tools … my X DMs are open", Ladi).
- **Famous engineers often write very little** (jonhoo, fasterthanlime, jxnl: three short paragraphs). That works because their reputation is already known. An early-career owner needs the long, modular version.

## 3. Length and depth

Good profile READMEs are often long. Length is earned by substance, not by adding sections.

- **Every module has a job and evidence behind it.** A module whose content would be generic ("I love learning new things") is cut, however short the README becomes.
- **Featured projects get real write-ups.** For each one: what it does and for whom, why it was built, how it was built (stack, the hard part), and proof (repo link, demo link, numbers from the ledger). That is usually 60 to 150 words per project in a write-up, or one line in a catalog.
- **Scale to the ledger:**
  - thin evidence (1 to 3 real projects, little else): 4 to 5 modules, done well;
  - medium (4 to 8 projects, some owner-stated experience): 6 to 8 modules;
  - rich (many projects, experience, contributions, writing): 8 to 12 modules, using H3 groups and `<details>` to keep it scannable.
- **Long is not dense.** Name each module, keep paragraphs under four lines, and put secondary depth inside `<details>`.
- If the README feels short because the owner has more to say than GitHub shows, ask them during the evidence interview (see `what-counts-as-evidence.md`, question 7). Never fill the gap yourself.

## 4. Entry formats

**A module entry** has: its job; the evidence it needs; its forms (the ways it can be built) with their status in `github-rendering.md`; and the rule that keeps it honest.

**A skeleton entry** has:

- **Shape:** an ASCII sketch.
- **Modules:** in order, each with its form.
- **Fits:** modes, and the minimum evidence it needs.
- **Rhythm:** how image and text alternate, and how long each part runs.
- **Risk:** what it gives up.
- **Source:** the real profile(s) it was extracted from, or "owner idea".
- **Status:** Approved or Draft. Drafts can be dealt, marked [Draft]. The ProofMD maintainer approves a skeleton after building it once and checking it on GitHub; the agent never changes a status itself.

## 5. Extracting a skeleton from a reference README

When the owner points to a README they like, or when scouting profiles to grow this library:

1. Read the README source (`https://raw.githubusercontent.com/<user>/<user>/<branch>/README.md`; the filename may be `readme.md`), and look at the rendered page in both themes if you can.
2. List its parts in order. Map each to a module in section 6; if one doesn't fit, describe it as a new module.
3. For each part, note its form (card row, table, one-liners, prose, SVG), its unit, its length, and how image and text alternate.
4. Note how it achieves its layout on GitHub (side-by-side images, tables, `align`, `<details>`) and check each technique against `github-rendering.md`.
5. Write a skeleton entry in the format above, with the source URL.

Take only the arrangement and rhythm. Never take its images, its wording, its palette, its fonts or its signature motifs. Those are the other person's identity: copying them is what made an earlier ProofMD run produce a recoloured clone. If the owner explicitly asks for a closer copy of the reference's look, tell them it will read as that person's README, and build it only if they confirm.

## 6. Modules

Forms marked "SVG" are made by ProofMD as light and dark pairs in `assets/`. When text is inside an image, its `alt` carries the full text.

| ID | Module | Job | Evidence it needs | Forms |
|---|---|---|---|---|
| M1 | Hero | Say who this is, at a glance | Name, focus | full-width SVG banner · H1 + one line |
| M2 | Intro | Who, what now, what before, in 2 to 4 sentences | Owner-stated role, current work | paragraph · SVG intro panel with alt text · `whoami` code block |
| M3 | Links | Where else to find them | Owner's links | badge row (shields.io allowed) · plain `·` links · aligned code block |
| M4 | Proof strip | 2 to 4 numbers that matter, with labels | Observed numbers, dated | one-row table (borders show, T10) · SVG strip · one sentence of numbers (orhun) |
| M5 | Focus areas | What they work on, 2 to 4 areas, each tied to real work | Projects grouped by area | SVG card row, 2-up at `width="400"` · bolded one-liners |
| M6 | Featured projects | Their best 2 to 4 projects, fast | Projects with a demo or repo and one proof each | linked SVG cards, 3-up at `width="266"` or 2-up · table grid with icon, name, `<sub>` line (daniakash) |
| M7 | Project write-up | One project in depth: problem, what they built, the hard part, the result | A flagship with depth | H3 + paragraph + proof line · image beside text (`align`, T8d) |
| M8 | Catalog | Many projects, grouped | 8+ projects | H3 groups of "**Name**: one line → link" (steipete, Koded) |
| M9 | Org spotlight | A company or org they run or build for | Owner-stated role, org repos | banner + card row + smaller repo cards (Kingvic300) |
| M10 | Experience | Where they've worked and what they did there | Owner-stated roles; dates | entries with 2 to 3 result bullets (Koded) · two-column table (Ladi) · SVG timeline + logo row (Kingvic300) |
| M11 | Role and result | What they did on each project and what came of it | Role and outcome per project | table: Project · My role · Result (SuperSupeng) |
| M12 | Achievements | Wins, with placing and context | Owner-stated, with a link if possible | list: placing, event (size), project built · SVG cards |
| M13 | Teaching and community | Who they've taught or led | Owner-stated, with numbers if known | entries like M10 |
| M14 | Writing and talks | What they've published, newest first | Post or talk links with dates | dated list · table Date · Post (hamelsmu) · SVG article cards (Ladi) |
| M15 | Now board | What they're doing now, by activity | Current work | table: Maintaining · Building · Writing · Learning (orhun) |
| M16 | Path | Their career in one line | Owner-stated history | "A → B → C → now" line (SuperSupeng) · SVG path |
| M17 | How I work | Principles, each backed by a project | Owner-stated principles only | numbered list with links · short code block (Koded) |
| M18 | Stack | Tools, grouped by use | Languages and tools from the ledger | aligned code block (Koded) · table of grouped badges (Ladi) · SVG |
| M19 | Activity | A view of their GitHub record | The owner's yes to the activity-charts question (`design-flow.md` step 3) | contribution snake from their own repo (suggested first) · stats, top-languages and streak cards in the palette's colours · SVG made from the ledger with an "as of" date |
| M20 | Archive | Everything else, kept out of the way | Remaining projects or history | `<details>` with a count in the summary ("40 more projects") |
| M21 | Support | Sponsoring or tipping | Owner's sponsor links | one line + badge |
| M22 | Invitation | Who should reach out, about what, and how | Owner-stated | 1 to 2 sentences + link row |

Module rules:

- Never invent a number, placing, role or principle to fill a module. Drop the module instead.
- One form per module. Don't mix cards and one-liners inside one module.
- Stack (M18) and Activity (M19) never come before the owner's work (M5 to M11).
- Every skeleton can take an Activity module (M19) near its end, whether or not its sketch shows one. Add it when the owner said yes to any activity chart.

## 7. Skeletons

All start as **Draft**. The maintainer approves, edits, reorders or deletes them. The library grows by approval, not by count.

### K1. Card deck

```
[ banner ]
Hey, I'm … (centred intro + links)
## What I do        [card][card] / [card][card]
## Featured         [card][card][card]
## Open source      [card][card]  + sub caption
## Writing          [card][card] / [card][card]
## Experience       table
## Stack            grouped badges
## Let's build      invitation + links
```
- **Modules:** M1 SVG · M2 paragraph · M3 badges · M5 cards · M6 cards · M8 or a second M6 · M14 cards · M10 table · M18 table · M19 SVG (optional) · M22.
- **Fits:** Persuade, Experience. Medium to rich evidence, with live demos or articles worth a card.
- **Rhythm:** heading, one row of same-size cards, a `<sub>` caption. Repeat. Every module looks the same from a distance, and the cards carry the variety.
- **Risk:** many SVGs to make and keep up to date. On phones, card rows stack into a long column (T9 phone width Unverified).
- **Source:** [ladicodes](https://github.com/ladicodes), [Kingvic300](https://github.com/Kingvic300) (adds M9 and an SVG M10).
- **Status:** Draft

### K2. Terminal paths

```
[ name + typed or plain tagline ]
$ whoami > one line
## ~/about        story, 2–3 paragraphs, numbers in bold
## ~/experience   company · role · dates, 2–3 result bullets
## ~/projects     ### group → **Name**: one line → repo
                  ▸ 200+ more repos
## ~/achievements placing · event · project
## ~/stack        aligned code block
## ~/connect      aligned code block
```
- **Modules:** M1 text · M2 `whoami` · M2 story · M10 entries · M8 · M20 · M12 · M13 (optional) · M18 code block · M22 code block.
- **Fits:** Read, Persuade. Rich evidence, especially with experience the owner can state.
- **Rhythm:** text-led, `---` between modules. Long (1,500+ words) but every line is a fact.
- **Risk:** the terminal look is common on developer profiles. Use the `~/` headings and code blocks as structure, and let the direction set the look so it doesn't read as yet another dark terminal.
- **Source:** [Koded0214h](https://github.com/Koded0214h).
- **Status:** Draft

### K3. Start here, then the catalog

```
# name · place · role
one line: now at X, working on Y
## Start here     top 5–7, each with one proof number
## Projects       ### group  (×3–8)  one-liners
## Now            bullets
## Writing        dated list
## Connect · Recognition · Philosophy
```
- **Modules:** M1 text · M2 · M6 as one-liners with a proof each · M8 · M15 or bullets · M14 · M22 · M12 · M17.
- **Fits:** Read, Persuade. Prolific builders: 12+ projects, ideally some with users or stars.
- **Rhythm:** a short, strong top, then a long, even list. Readers stop after "Start here" and have still seen the best.
- **Risk:** for someone with few projects it becomes a thin list. Needs volume.
- **Source:** [steipete](https://github.com/steipete), [t3dotgg](https://github.com/t3dotgg), [ahmadawais](https://github.com/ahmadawais).
- **Status:** Draft

### K4. Role and result

```
# name
bold role line · links
## Selected work   | Project | My role | Result |
## Building        ### flagship: paragraph + tag line
                   other live products, one-liners
## Community       paragraph + list
## Path            A → B → C → now
## Writing
```
- **Modules:** M1 text · M2 · M3 · M11 · M7 · M8 (short) · M13 · M16 · M14 · M22.
- **Fits:** Persuade. Owners whose work is team, community or product work, where the role matters as much as the repo.
- **Rhythm:** one dense table first, then prose. Mostly text, one image at most.
- **Risk:** the "Result" column needs real outcomes. Without them the table shows what's missing.
- **Source:** [SuperSupeng](https://github.com/SuperSupeng). The closest match to ProofMD's own idea of proof.
- **Status:** Draft

### K5. Proof strip and app grid

```
# name
role · one line · links
| 24.6K+ | 29 | 10+ |   ← numbers
| stars  | talks | years |
## Apps        3×N grid: icon, name, one line
## Talks       dated list → all talks
## Writing     dated list → all posts
```
- **Modules:** M1 text · M2 · M3 · M4 table · M6 table grid · M8 one line ("Earlier work: …") · M14 · M14.
- **Fits:** Persuade, Read. Owners with shipped apps and numbers worth showing.
- **Rhythm:** numbers, then a grid you scan in seconds, then lists.
- **Risk:** GitHub draws table borders (T10), so the grid is visibly a table. The direction must accept that. Numbers must come from the ledger and be dated.
- **Source:** [DaniAkash](https://github.com/DaniAkash).
- **Status:** Draft

### K6. Now board

```
[ hero image ]
### Hey! three short lines
numbers as one sentence
▸ earlier projects (table)
### What am I working on?
| Maintaining | … |
| Building    | … |
| Writing     | … |
support · sponsors
```
- **Modules:** M1 SVG · M2 · M4 sentence · M20 · M15 · M21.
- **Fits:** Read, Experience. Owners with several ongoing activities, such as maintaining, building and writing.
- **Rhythm:** short, with most depth behind one `<details>`.
- **Risk:** short by design. Visitors don't open collapsed sections, so the board must carry the main message.
- **Source:** [orhun](https://github.com/orhun).
- **Status:** Draft

### K7. Live columns

```
one paragraph: working on X, Y; links
| Recent releases | On my blog | TIL |
| dated items     | dated items| …   |
how this updates
```
- **Modules:** M2 · M14 in three columns (a table with `valign="top"`).
- **Fits:** Read. Owners who release, write or post often.
- **Rhythm:** one table, three equal columns of dated links.
- **Risk:** stale lists look abandoned. The lists must be rebuilt on each ProofMD run, or by a GitHub Action in the owner's repo (see the open question in the project log). Columns squeeze on phones.
- **Source:** [simonw](https://github.com/simonw).
- **Status:** Draft

### K8. Four-panel grid

```
[ full-width header                     ]
[ hello panel     ][ signature visual   ]
[ what I do       ][ now / currently    ]
then: featured projects, invitation
```
- **Modules:** M1 · M2, M5 and M15 as SVG panels with the direction's signature visual · M6 · M22.
- **Fits:** Persuade, Experience. Medium evidence.
- **Rhythm:** a visual top, then text below.
- **Build:** each panel is an SVG pair, two per row in one `<p>` (Works on desktop, T9; phone width Unverified), or all four inside one SVG. Panel text also appears as Markdown below, because text in images can't be selected.
- **Risk:** on phones the grid collapses into a column of images, which must read in that order too.
- **Source:** owner idea.
- **Status:** Draft

### K9. Numbered parts

```
[ header ]
PART 01  who I am          M2 + M16
PART 02  what I build      M5
PART 03  proof             M7 ×2 + M6
PART 04  where I've been   M10 + M12
PART 05  get in touch      M22
```
- **Modules:** any 4 to 6, each introduced by a numbered divider (an SVG band or a Markdown heading like `## 01 · Proof`).
- **Fits:** all modes. Medium to rich evidence. Drop parts the ledger can't fill rather than renumbering empty ones.
- **Rhythm:** divider, then text, then an optional image. Like chapters.
- **Risk:** five thin parts look empty. Fewer, fuller parts are better.
- **Source:** owner idea.
- **Status:** Draft

### K10. Flagship case study

```
[ header ]
one flagship, full spread:
  problem → what I built → the hard part → result → image
## Also built   one-liners or a short table
## About · Invitation
```
- **Modules:** M1 · M7 (long, 200 to 400 words) · M8 or M11 · M2 · M22.
- **Fits:** Persuade. One strong project with real depth (a README, a demo or users, a hard technical part).
- **Rhythm:** one long story, then a fast list.
- **Risk:** puts everything on one project. Wrong if the owner's strength is range.
- **Source:** the "What I'm working on" section of [hamelsmu](https://github.com/hamelsmu), and the "Building Products" section of [SuperSupeng](https://github.com/SuperSupeng).
- **Status:** Draft

### K11. Letter

```
Hi, I'm X.
paragraph: what I do now, with links
paragraph: what I made before
paragraph: where to find me
```
- **Modules:** M2 as three paragraphs with links inline · M22.
- **Fits:** Read. Owners with a known body of work, or who ask for something minimal.
- **Rhythm:** prose only, no images.
- **Risk:** short. It only works when the links lead to impressive things. Usually wrong for early-career owners.
- **Source:** [jonhoo](https://github.com/jonhoo), [fasterthanlime](https://github.com/fasterthanlime), [jxnl](https://github.com/jxnl).
- **Status:** Draft

## 8. Retired from the first draft

S5 Changelog, S9 Proof dashboard, S10 Poster, S11 Principles and S12 Field notes are no longer whole skeletons. Their useful parts became modules: M4 (Proof strip), M1 (Hero as a poster), M17 (How I work) and M14 (Writing, dated). S6 Proof table became K4, S7 Side-by-side became a form of M7, and S8 Collapsible archive became M20.
