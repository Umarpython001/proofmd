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
- Every SVG has a light and a dark version, shown with `<picture>`. SVGs contain no scripts, no links, and nothing loaded from the internet.
- Important text also appears as real Markdown, not only inside images.
- Never overwrite an existing README without the owner's approval.

## Running the scripts

`scripts/` is the folder next to this file. Run each script from the owner's working folder (their local clone of `<username>/<username>`, or an empty folder if there isn't one yet), using the script's full path, so `.proofmd/` and `README.md` land there and not inside the skill. The scripts need Python 3.9 or later and nothing else. If Python is missing, tell the owner and skip the step: collect by reading their profile page and repos instead, and check the README against `references/github-rendering.md` by hand.

## Workflow

### 1. Start

Ask for the GitHub username. No login, token or GitHub CLI is needed. If a `GITHUB_TOKEN` environment variable exists, the scripts use it; never ask the owner to create one.

Check that a public repo named `<username>/<username>` exists. If it doesn't, tell the owner the README will only show on their profile once they create it, then continue.

### 2. Collect

Load `references/what-counts-as-evidence.md`.

Read the current profile README and profile fields first. Then run:

```
python <skill folder>/scripts/collect.py <username>
```

It writes the raw data to `.proofmd/raw/` in the current folder within the unauthenticated rate limit and prints how many requests it used. Don't call the GitHub API by hand on top of it.

### 3. Interview

Following `what-counts-as-evidence.md` section 4, turn your inferences into one round of up to four specific questions that the owner can mostly answer by picking an option. Always leave room for a typed answer.

### 4. Confirm

Write `.proofmd/evidence.json`. Show the owner the ledger summary: what you will say, what they confirmed, what you are leaving out. They approve or correct it. Nothing after this step may add a claim the approved ledger doesn't hold.

### 5. Direction

Load `references/design-flow.md` and follow it. It decides whether this is a new look or an upgrade of an existing one, asks the design questions, and routes to:

- `references/design-new-world.md` for a new or replacement look;
- `references/design-update.md` to keep an established look and change the structure.

A new look is chosen from seven combos, each pairing a visual direction with a README skeleton (`references/skeletons.md`). An upgrade keeps the look and rolls only the structure. Both end with the owner's pick and a direction contract written to `.proofmd/design.md`.

### 6. Build

Load `references/github-rendering.md` and `references/craft-floor.md`. Build the README and its SVGs from the direction contract. Use only techniques that `github-rendering.md` marks as working.

### 7. Check and critique

Run:

```
python <skill folder>/scripts/lint.py README.md
```

It catches stripped HTML, missing alt text, missing dark variants and broken relative paths. Fix everything it reports.

Then load `references/critique.md` and judge the result against the direction contract and the approved ledger. If you can start a subagent, give the critique to a fresh one with only the README, the assets, the contract and the ledger: a reviewer that didn't build it judges it better. Fix what it finds, once.

### 8. Deliver

Write `README.md` and `assets/` into the owner's local clone of `<username>/<username>`, on a new branch if it's a git repo. Keep `.proofmd/` so later runs stay consistent.

Tell the owner how to preview it (push the branch and open it on GitHub) and how to publish (merge into the default branch). Point out any placeholders they still need to fill.