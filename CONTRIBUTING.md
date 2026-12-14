# Contributing to ProofMD

Thanks for wanting to help. ProofMD is a skill for AI coding agents that makes GitHub profile READMEs where every claim is backed by evidence. This guide covers how to report problems, suggest ideas and send changes.

By taking part, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Ways to help

- **Report a run that went wrong.** This is the most useful thing right now. Run ProofMD on your own profile and tell us where it got stuck, guessed wrong or made something ugly.
- **Fix a bug** in the scripts or the instructions.
- **Add a README skeleton.** If you know a profile README with a great structure, turn it into a skeleton (see [Adding a skeleton](#adding-a-skeleton)).
- **Improve the design instructions**, such as the rules in `references/craft-floor.md` or `references/critique.md`, with examples of what went wrong and what fixed it.
- **Test on other agents and systems**: Codex, Cursor, Windows, Linux, older Python versions.

If you're planning something big, open an issue first so we can agree on the approach before you spend time on it.

## Reporting a problem

[Open an issue](https://github.com/Umarpython001/proofmd/issues) and include:

- the agent you used (Claude Code, OpenCode, …) and its version;
- your operating system and Python version (`python --version`);
- which step it was on (collect, interview, confirm, direction, build, check);
- what happened, what you expected, and any error message.

Screenshots of the result help a lot for design problems.

**Protect people's data.** The `.proofmd/` folder holds collected profile data and interview answers. Only share your own, and only what's needed. Never post someone else's data without their permission.

## How the repo is organised

Only the skill and these root files are in the repo:

```
skills/proofmd/
├── SKILL.md         the workflow the agent follows, step by step
├── references/      instructions loaded only when a step needs them
├── scripts/         Python helpers: collect data, roll designs, check the result
└── fonts/           bundled open-licence fonts used in the SVGs
```

`SKILL.md` stays short and points to a reference when its step starts. Put detailed instructions in `references/`, not in `SKILL.md`.

## Making a change

1. Fork the repo and create a branch.
2. Make your change.
3. Install your copy of the skill and try it (see below).
4. Open a pull request that explains what you changed and why. For a design change, include before and after screenshots.

### Trying your change

From the root of your clone:

```sh
npx skills add . -g -a claude-code -y
```

Use `-a opencode` (or both) for OpenCode. This copies the skill into your agent's skills folder, so **run it again after every edit**, then restart the agent. Then run ProofMD on a real profile, ideally your own.

To run a single script directly, call it from an empty working folder with its full path, for example:

```sh
python /path/to/proofmd/skills/proofmd/scripts/collect.py <username>
```

The scripts write to `.proofmd/` in the folder you run them from.

## Rules for the skill

These keep ProofMD trustworthy. Pull requests that break them won't be merged.

- **Never invent claims.** Nothing the agent writes may add an achievement, skill level, number or contribution that isn't in the evidence ledger.
- **Visuals live in the owner's repo.** SVGs are files in `assets/`, each with a light and a dark version, with no scripts, links or external resources inside.
- **Use only what GitHub renders.** Any new layout technique must be checked against `references/github-rendering.md`. If it isn't listed there, say so in your pull request.
- **No login needed.** The skill must work from a GitHub username alone, within GitHub's unauthenticated rate limit.

### Scripts

- Python 3.9 or later, **standard library only**. No `pip install` for users.
- Scripts must work on Windows, macOS and Linux. Use `pathlib` and don't assume a shell.
- Only contact GitHub, plus a README's own hosted images when checking them. No telemetry and no other network calls.
- Print short, plain messages. The agent reads them, so say what happened and what to do next.

### Writing instructions

The agent follows the references literally, so:

- Write short, plain sentences, one instruction at a time.
- Say what to do, not only what to avoid, and explain why when it isn't obvious.
- Give a concrete example where an instruction could be misread.

### Fonts

The `fonts/` folder is built by the maintainer from open-licence (OFL) fonts. To suggest a font, open an issue with its name and licence rather than adding font files yourself.

## Adding a skeleton

Skeletons live in `skills/proofmd/references/skeletons.md`. Section 5 of that file explains how to extract one from a README you like, and section 4 gives the entry format.

- Use the next free `K` number.
- Include the **source**: the link to the profile it came from.
- Take only the arrangement: which modules, in what order and form. Never copy the person's images, wording, colours or fonts.
- Set **Status: Draft**. The maintainer marks a skeleton Approved after building it once and checking it on GitHub.

## Commit messages

Use short, single-line [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add a timeline skeleton
fix: stop collect.py crashing on empty repos
docs: explain the combo roll in SKILL.md
```

## Licence

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).
