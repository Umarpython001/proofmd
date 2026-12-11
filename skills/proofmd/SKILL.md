---
name: proofmd
description: "Generate a GitHub profile README where every claim is backed by evidence (the user's public GitHub activity, their current README, and their own answers) with a distinctive, deliberate visual design instead of badge walls and stat-card templates. Use when the user asks to create, redesign, revamp or improve their GitHub profile README."
metadata:
  version: "0.1.0"
---

# ProofMD

Create a GitHub profile README that looks designed for one specific developer and only says things that can be backed up.

Work in order. Evidence comes before design, because the design is built around what is true about this person. Load each reference when its step starts, not before.

## Rules that always apply

- Never invent achievements, skill levels, numbers or contributions. Every claim in the README traces to an entry in `.proofmd/evidence.json`.
- Evidence is GitHub data, the owner's current README and profile fields, and the owner's answers. Everything factual in the current README is taken as true and kept unless the owner says to remove it.
- An inference ("mostly Python", "leans toward ML") reaches the README only after the owner confirms it.
- The owner's stated preferences beat your defaults. A README they point to as inspiration sets the quality bar, never the layout.
- Visuals you design (headers, cards, dividers, project images) are files in `assets/` inside the owner's `<username>/<username>` repo, linked with a relative path.
- Hosted services are allowed for what ProofMD can't reasonably make itself: shields.io badges for contact and socials, and widgets the owner asks for, such as live stats. Prefer maintained services, give every hosted image alt text, and tell the owner it depends on someone else's server. See `references/github-rendering.md` section 7.
- Almost every README should show the owner's GitHub activity. Always **suggest** a contribution graph (the contribution snake first, plus stats, top-languages and streak cards) and **add only what the owner confirms** (`references/design-flow.md` step 3). Never add a chart unasked, and never skip the suggestion.
- Every SVG has a light and a dark version, shown with `<picture>`. SVGs contain no scripts, no links, and nothing loaded from the internet.
- Important text also appears as real Markdown, not only inside images.
- Never overwrite an existing README without the owner's approval.

## Running the scripts

`scripts/` is the folder next to this file. Run each script from the owner's working folder (their local clone of `<username>/<username>`, or an empty folder if there isn't one yet), using the script's full path, so `.proofmd/` and `README.md` land there and not inside the skill. The scripts need Python 3.9 or later and nothing else. `shoot.py` also uses Edge, Chrome or Chromium if one is installed.

| Script | Step | What it does |
| --- | --- | --- |
| `collect.py <user>` | 2 | GitHub data → `.proofmd/raw/`, plus `raw/digest.md`, one page to read instead of the JSON |
| `ledger.py draft / summary / keep / drop / add / approve` | 2–4 | Drafts `evidence.json` with full detail; applies answers without hand-editing JSON |
| `roll.py --scope combo --mode … --drop …` | 5 | Filters skeletons by mode and deals the combos |
| `previews.py spec.json` | 5 | Draws the combo previews and `index.html` from a small spec |
| `check.py README.md` | 7 | Lint, plus truth, SVG, badge, widget and workflow checks |
| `fonts.py list` · `from fonts import Font` | 6 | The bundled fonts (`fonts/`, 14 OFL families): measure text, draw names as outlines, embed fonts in SVGs. No extra installs |
| `shoot.py assets/` · `shoot.py --page README.md` | 6–7 | PNG screenshots in both themes, to look at what you built. Without a browser it writes a gallery page to open instead |

If Python isn't installed but Docker is, run the scripts in a container (`docker run -i --rm -v "<folder>:/work" -w /work python:3.13-slim python …`; `-i` is needed to pipe a script in). If neither is available, tell the owner and do the step by hand: read the profile page and repos, and check the README against `references/github-rendering.md`.

Keep token use low: read script output and `digest.md`, not raw JSON; write SVG builders as files you can re-run rather than one-off patches; and look at PNGs from `shoot.py` rather than reasoning about SVG source.

## Workflow

### 1. Start

Ask for the GitHub username. No login, token or GitHub CLI is needed. If a `GITHUB_TOKEN` environment variable exists, the scripts use it; never ask the owner to create one.

### 2. Collect

Load `references/what-counts-as-evidence.md`. Then run:

```
python <skill folder>/scripts/collect.py <username>
python <skill folder>/scripts/ledger.py draft
```

`collect.py` reads the current profile README first (free, even when the API limit has run out), then the profile, repos, merged PRs and the top repos in depth, within the unauthenticated rate limit. Network errors are retried; if it stops early, run it again: finished calls are cached. If it says the limit is spent, it prints when it resets: start the interview from `raw/profile_readme.md` meanwhile. Don't call the GitHub API by hand on top of it.

Read `.proofmd/raw/digest.md`. It ends with problems in the current README (widgets showing another user's data, dead hosts, doubled links) and failing workflows in the profile repo; fix those in the build. If the digest says the profile repo doesn't exist, tell the owner the README only shows on their profile once they create a public `<username>/<username>` repo.

`ledger.py draft` writes `.proofmd/evidence.json` with every candidate fact and its full detail.

### 3. Interview

Following `what-counts-as-evidence.md` section 4, turn your inferences into one round of up to four specific questions that the owner can mostly answer by picking an option. Always leave room for a typed answer. Apply the answers with `ledger.py keep / drop / confirm / add`.

### 4. Confirm

Show the owner `ledger.py summary`: what you will say (with each kept project's details), what they confirmed, what you are leaving out. Ask for approval in the same structured question as `design-flow.md`'s visitor question. They approve or correct it; then run `ledger.py approve`. Nothing after this step may add a claim the approved ledger doesn't hold, except owner answers recorded at once with `ledger.py add`.

### 5. Direction

Load `references/design-flow.md` and follow it. It decides whether this is a new look or an upgrade of an existing one, asks the design questions, and routes to:

- `references/design-new-world.md` for a new or replacement look;
- `references/design-update.md` to keep an established look and change the structure.

A new look is chosen from seven combos, each pairing a visual direction with a README skeleton (`references/skeletons.md`). An upgrade keeps the look and rolls only the structure. Both end with the owner's pick and a direction contract written to `.proofmd/design.md`.

### 6. Build

Load `references/github-rendering.md` and `references/craft-floor.md`. Build the README and its SVGs from the direction contract. Use only techniques that `github-rendering.md` marks as working. Hosted widgets (stats, streak, view counter, snake) come from its section 7 table; a snake needs the workflow file given there, committed next to the README.

Write the SVGs with one builder script in `.proofmd/` (light and dark from one palette), so fixes are an edit and a re-run. Get type from `scripts/fonts.py` (run `fonts.py list` to pick by voice): names and headings as outlines, smaller lines as embedded `<text>`. Run `shoot.py assets/` and look at every PNG before moving on.

### 7. Check and critique

Run:

```
python <skill folder>/scripts/check.py README.md --online
```

It runs the lint (stripped HTML, alt text, dark variants, paths), then checks that every name and number in the README, alt text and SVG text appears in a kept ledger entry, that SVG text is big enough for a phone, that fonts are used, pairs match, badges are consistent, no line repeats, no widget shows someone else's data or comes from a dead host, and that any snake workflow is valid. Fix every error; fix each warning or have a reason. Most critique findings should die here.

Then run `shoot.py --page README.md`, load `references/critique.md` and judge the result against the direction contract and the approved ledger. If you can start a subagent, give the critique to a fresh one with only what `critique.md` section 1 lists: a reviewer that didn't build it judges it better. Fix what it finds, once, then re-run `check.py`.

### 8. Deliver

Write `README.md`, `assets/` and any `.github/workflows/` file into the owner's local clone of `<username>/<username>`, on a new branch if it's a git repo. Keep `.proofmd/` so later runs stay consistent.

Tell the owner how to preview it (push the branch and open it on GitHub) and how to publish (merge into the default branch). Point out any placeholders they still need to fill, which images depend on someone else's server, and that a snake only appears after its workflow has run once on the default branch (Actions tab → the workflow → Run workflow). If the snake still doesn't show once the run is green, GitHub's image cache is holding an earlier failure: bump `?v=` on its URLs (`github-rendering.md` section 7).