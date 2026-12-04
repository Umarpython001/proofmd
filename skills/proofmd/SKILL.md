---
name: proofmd
description: "Generate a GitHub profile README where every claim is backed by evidence from the user's real GitHub activity, with a distinctive, deliberate visual design instead of badge walls and stat-card templates. Use when the user asks to create, redesign, or improve their GitHub profile README."
metadata:
  version: "0.1.0"
---

# ProofMD

<!-- SKELETON. Steps only. Detailed guidance goes into references/ once we've
     made real designs by hand and know what the agent needs to be told. -->

Create a GitHub profile README that looks designed for one specific developer and only says things that can be backed up.

## Rules that always apply

- Never invent achievements, skill levels or contributions. Every claim comes from public evidence or from the user.
- The design comes from what this developer builds, not from a template.
- Every visual (headers, images, icons, cards) is a file in `assets/` inside the user's `<username>/<username>` repo, linked with a relative path. Never load one from a hosted service or another site.
- Every SVG has a light and a dark version, shown with `<picture>`.
- SVGs contain no scripts, no links and nothing loaded from the internet.
- Important text also appears as real Markdown, not only inside images.
- Never overwrite an existing README without the user's approval.

## Workflow

1. **Start:** ask for the GitHub username. No login or token is needed.
2. **Collect:** gather public evidence about the profile and repositories.
3. **Interview:** ask only what GitHub can't show, such as proudest projects and personal contribution.
4. **Confirm:** show the user the claims and where each came from. Let them correct any.
5. **Direction:** propose a few genuinely different visual directions based on their work. The user picks.
6. **Build:** write the README and its SVGs.
7. **Critique:** render the result in light and dark, look at it, and fix what's weak.
8. **Deliver:** save `README.md` and `assets/`, and explain how to publish them.
