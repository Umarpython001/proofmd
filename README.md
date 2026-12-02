# ProofMD

**Beautiful GitHub READMEs. Backed by proof.**

ProofMD is an open-source skill for AI coding agents. Give it a GitHub username, and it helps you create a profile README that looks designed for you and only says things you can back up.

> [!NOTE]
> **ProofMD is in early development and isn't ready to use yet.** This page describes what v0.1.0 is being built to do. The first release is planned for around January 1, 2027.

## Why

Many profile READMEs look alike: a wall of badges, a stats card, a waving banner and "Hi there 👋". They list tools without showing what the person has built with them.

Many of those visuals also come from someone else's server, so when it goes down, your profile breaks.

ProofMD takes a different approach:

- **Proof before claims.** Every claim comes from your public GitHub activity or from you. It doesn't invent achievements or rate your skills.
- **A design that's yours.** The look comes from what you build, not from a template.
- **Visuals you own.** Graphics are SVG files saved in your own profile repo, each with a light and a dark version.
- **You have the final say.** You check the claims, choose the design, and approve any change to an existing README.

For example, instead of a "Python: 90%" bar, your README might say "Built a task queue in Python, with tests and CI" and link to the repo.

## How it will work

1. **Start:** you give it your GitHub username. No login or token needed.
2. **Collect:** it reads your public profile and repositories.
3. **Interview:** it asks about what GitHub can't show, such as which projects you're proudest of and what you did in them.
4. **Confirm:** it shows you each claim and where it came from, and you correct anything that's wrong.
5. **Direction:** it suggests a few different visual directions based on your work, and you pick one.
6. **Build:** it writes the README and its SVGs.
7. **Critique:** it checks the result in light and dark mode and fixes what's weak.
8. **Deliver:** you get a `README.md` and an `assets/` folder to publish in your profile repo.

## Status

- [x] Test what GitHub allows in a README
- [x] Research SVGs, skill formats and public GitHub data
- [x] Outline the skill's rules and workflow
- [ ] Design a real profile by hand and learn from it
- [ ] Turn those lessons into the skill's design instructions
- [ ] Collect evidence from a GitHub username
- [ ] Test in Claude Code, then OpenCode
- [ ] Release v0.1.0

Installation instructions will be added once they've been tested.

## What's in this repo

| Path | What it is |
|---|---|
| [`skills/proofmd/`](skills/proofmd/) | The skill itself |
| [`docs/research/`](docs/research/) | Research on GitHub rendering, SVGs, skill formats and GitHub data |
| [`docs/project-log.md`](docs/project-log.md) | Decisions and findings, newest first |
| [`tests/rendering-lab/`](tests/rendering-lab/will-it-render.md) | A live page showing what GitHub does and doesn't render |

## Feedback

Ideas are welcome, especially examples of profile READMEs you love or can't stand. [Open an issue](https://github.com/Umarpython001/proofmd/issues).

## Inspiration

ProofMD is inspired by GitSkins, and by [Impeccable](https://github.com/pbakaus/impeccable)'s approach to teaching design to AI agents.
