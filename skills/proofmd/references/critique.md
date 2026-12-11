# Critique

Load this after the build passes `lint.py`. A reviewer looks at the finished README, scores it in eight areas, and decides whether it ships, needs fixes or needs rebuilding.

## 1. Who reviews

If you can start a subagent, hand the critique to a fresh one. The agent that built the README sees what it meant to do, not what's on the page. Give the reviewer only:

- `README.md` and `assets/`;
- `.proofmd/design.md` (the direction contract);
- `.proofmd/evidence.json` (the approved ledger);
- the current README as it was before this run, if there was one (`.proofmd/raw/profile_readme.md`);
- the output of `check.py` and the PNG paths from `shoot.py` (below);
- this file and `craft-floor.md` (and `github-rendering.md` only if a technique is in doubt).

Don't pass the build conversation. A reviewer who watched the build inherits its excuses.

`check.py` has already done the mechanical part: lint, names and numbers missing from the ledger, small SVG text, unused fonts, mismatched pairs, mixed badges, repeated lines, borrowed or dead widgets, and the snake workflow. The reviewer doesn't redo those. It judges what a script can't: does each sentence say what its ledger entry says (not just use the same words), does the first viewport land, is it distinctive, does the world hold.

Without subagents, review it yourself. First reread the contract and the ledger as if you'd never seen the README, then judge only what's on the page.

## 2. How to look

Look at pictures, not just the source. Before the review, run:

```
python <skill folder>/scripts/shoot.py assets/            # every SVG on its theme's background
python <skill folder>/scripts/shoot.py --page README.md   # the page: light and dark, desktop and phone
```

They write PNGs to `.proofmd/shots/` (headless Edge, Chrome or Chromium; works offline for the SVGs). `--page` uses GitHub's Markdown API when online, so stripped HTML disappears as it would on GitHub. Check four views: light and dark, at desktop (about 850 px) and phone (about 375 px) width.

For each animated image, the screenshot is the first frame: it must already be a complete picture.

If no browser is available, open each SVG on white and on `#0d1117` by hand, and say in the critique that the full README wasn't rendered.

## 3. Score

Score each area from 0 to 4:

- **0:** broken
- **1:** weak
- **2:** acceptable
- **3:** good
- **4:** excellent

Give one line of evidence for each score: what on the page earned it.

| Area | What to check |
| --- | --- |
| **Truth** | Every claim is in the ledger, worded as approved. Every owner-stated claim and link from the old README is still there. No invented detail, inflated adjective or missing credit for team work. Nothing the owner removed has come back. |
| **First viewport** | Matches the contract's FIRST VIEWPORT. After one screen, a visitor knows who this is and something specific about them. What would they describe an hour later? |
| **Distinctiveness** | Belongs to this person. Passes the name-swap test. Not the rut (`craft-floor.md` section 2), not its predictable opposite, not a recolour of a reference README. |
| **Fidelity to the direction** | The chosen world holds throughout: palette, type voice, image style, signature element. No section slips back to generic. Light and dark are the same scene. |
| **Hierarchy and flow** | The most important work is easiest to find. Sections follow the contract's SECTIONS, and each does its job. The visitor knows where to go next. |
| **GitHub correctness** | lint reports 0 errors. Light and dark pairs switch. Nothing depends on an Unverified technique. Text in images is readable at phone width. Animations start and end on a complete frame. |
| **Copy** | The owner's voice, specific, short. No filler, no marketing tone. |
| **Badges** | Contact and socials row present if the ledger has links and the owner didn't say no. One style, colours from the palette, readable in both themes, each badge links to the right place. If there are deliberately no badges, score from the contract and say why. |

**Truth below 4 is a blocker.** Fix it before anything else.

## 4. Verdict

End with one word:

- **ship:** Truth is 4, every other area is 3 or above, and lint reports 0 errors.
- **fix:** some areas are 2 or below, and one batch of changes can fix them.
- **rebuild:** the direction didn't land: Distinctiveness or Fidelity is 0 or 1. Patching won't save it.

Then list the fixes, most important first, eight at most. Each fix names:

- the file;
- what's wrong, as seen on the page (with which view: light or dark, desktop or phone);
- the change.

## 5. Report format

```
Rendered: yes | no (which views)

Truth            4  every claim matches the ledger; old links all present
First viewport   3  ...
Distinctiveness  3  ...
Fidelity         3  ...
Hierarchy        3  ...
GitHub           2  project text is 22 units in a 960 viewBox, about 9 px on a phone
Copy             3  ...
Badges           3  ...

Verdict: fix

1. assets/project-luma-light.svg and -dark.svg: description text too small on phone. Raise to 30 units.
2. ...
```

## 6. After the verdict

- **fix:** apply every fix in one batch, run `lint.py` again, and look at the four views once more. Don't run a second full critique unless the owner asks.
- **rebuild:** tell the owner what failed and why, then go back to `design-flow.md` with the same approved ledger.
- **ship:** tell the owner the verdict and scores, any placeholders left to fill, and any technique the README uses that's only Documented, so they can check it after pushing.

Report the verdict honestly. Never call a README finished while Truth is below 4 or lint reports errors.
