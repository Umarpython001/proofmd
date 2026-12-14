# ProofMD

**Beautiful GitHub READMEs. Backed by proof.**

ProofMD is an open-source skill for AI coding agents. Give it a GitHub username, and it helps you create a profile README that looks designed for you and only says things you can back up.

> [!NOTE]
> **ProofMD is in early testing.** You can try it now by following [Install](#install), but expect rough edges. The first release is planned for around January 1, 2027.

## Why

Many profile READMEs look alike: a wall of badges, a stats card, a waving banner and "Hi there 👋". They list tools without showing what the person has built with them.

Many of those visuals also come from someone else's server, so when it goes down, your profile breaks.

ProofMD takes a different approach:

- **Proof before claims.** Every claim comes from your public GitHub activity or from you. It doesn't invent achievements or rate your skills.
- **A design that's yours.** The look comes from what you build, not from a template.
- **Visuals you own.** Graphics are SVG files saved in your own profile repo, each with a light and a dark version.
- **You have the final say.** You check the claims, choose the design, and approve any change to an existing README.

For example, instead of a "Python: 90%" bar, your README might say "Built a task queue in Python, with tests and CI" and link to the repo.

## How it works

1. **Start:** you give it your GitHub username. No login or token needed.
2. **Collect:** it reads your public profile and repositories.
3. **Interview:** it asks about what GitHub can't show, such as which projects you're proudest of and what you did in them.
4. **Confirm:** it shows you each claim and where it came from, and you correct anything that's wrong.
5. **Direction:** it shows you a numbered set of designs, each pairing a visual style with a README layout, and you pick one.
6. **Build:** it writes the README and its SVGs.
7. **Critique:** it checks the result in light and dark mode and fixes what's weak.
8. **Deliver:** you get a `README.md` and an `assets/` folder to publish in your profile repo.

## Install

```sh
npx skills add Umarpython001/proofmd -g
```

It asks which agents to install for. Pick yours, then **restart your agent** so it loads the skill.

To skip the questions, name the agents yourself:

```sh
npx skills add Umarpython001/proofmd -g -a claude-code -a opencode -y
```

This uses the [skills CLI](https://github.com/vercel-labs/skills), which works with Claude Code, OpenCode, Codex, Cursor and many other agents. `-g` installs ProofMD for all your projects. Leave it out to install it only in the folder you're in.

### What you need

- **Node.js 22.20 or later**, for the `npx` command. Only needed to install.
- **Python 3.9 or later**, for the skill's scripts. They use only the standard library, so there's nothing to `pip install`. If you don't have Python but have [Docker](https://www.docker.com/), tell the agent to run the scripts in Docker.
- **Optional:** Edge, Chrome or Chromium. The agent uses one to take screenshots of the design and check it. Without one, it makes a gallery page for you to open instead.

You don't need a GitHub login or token.

<details>
<summary><b>No Node.js? Ask your agent to install it</b></summary>

Paste this into Claude Code, OpenCode or another agent:

```text
Install the ProofMD agent skill from https://github.com/Umarpython001/proofmd.
Copy the whole skills/proofmd folder (SKILL.md, scripts/, references/ and fonts/)
into ~/.claude/skills/proofmd, replacing any older copy. Copy nothing else from the
repo. Then check that ~/.claude/skills/proofmd/SKILL.md exists and tell me to
restart the agent.
```

Claude Code and OpenCode both read skills from `~/.claude/skills/`.

</details>

## Use it

1. Make an empty folder, or open your local copy of your profile repo (the repo named `<username>/<username>`). ProofMD writes its files into the folder you start in.
2. Start your agent there and ask for it:
   - **Claude Code:** type `/proofmd`, or say *"Use the proofmd skill to make a profile README for `<username>`."*
   - **OpenCode:** say *"Use @proofmd to make a profile README for `<username>`."*
3. Answer its questions. It interviews you about your work, shows you each claim to confirm, then gives you a numbered set of designs and a preview page to compare them in your browser.

A full run takes a while, because it collects data, asks questions and checks its own designs. Stay nearby to answer.

When it's done, the folder holds:

- `README.md` and `assets/`: copy these into your `<username>/<username>` repo and push. GitHub shows that repo's README on your profile. If the repo doesn't exist yet, [create it](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme) first: a public repo named exactly like your username.
- `.proofmd/`: ProofMD's working files (collected data, your confirmed claims, previews). Don't publish it. Keep it if you want to update the README later.

## Update or remove

```sh
npx skills update proofmd -g
npx skills remove proofmd -g
```

## Troubleshooting

- **The agent doesn't know the skill.** Restart the agent: skills load when it starts. Then run `npx skills list -g` and check that `proofmd` is listed for your agent.
- **`python` isn't found.** Try `python3`. On Windows, install Python from [python.org](https://www.python.org/downloads/) and tick "Add python.exe to PATH". Or tell the agent to use Docker.
- **"Rate limit" from GitHub.** Without a login, GitHub allows 60 requests an hour, shared across your network. ProofMD saves what it already fetched, so wait for the reset time it prints and ask it to continue. If you already have a `GITHUB_TOKEN` environment variable, the scripts use it automatically.
- **Telemetry.** The skills CLI sends anonymous usage data. Set `DO_NOT_TRACK=1` to turn it off. ProofMD's own scripts only contact GitHub, plus any hosted images in your README (such as badges), which they load to check they work.

Something else went wrong? [Open an issue](https://github.com/Umarpython001/proofmd/issues). Say which agent and operating system you used, and paste the error.

## Status

- [x] Test what GitHub allows in a README
- [x] Research SVGs, skill formats and public GitHub data
- [x] Outline the skill's rules and workflow
- [ ] Design a real profile by hand and learn from it
- [ ] Turn those lessons into the skill's design instructions
- [ ] Collect evidence from a GitHub username
- [ ] Test in Claude Code, then OpenCode
- [ ] Release v0.1.0

## Contributing

ProofMD is open source, and contributions are welcome: bug reports from real runs, fixes to the scripts, new README skeletons scouted from great profiles, and better design instructions. Read [CONTRIBUTING.md](CONTRIBUTING.md) to get started.

Everyone taking part is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Inspiration

ProofMD is inspired by GitSkins, and by [Impeccable](https://github.com/pbakaus/impeccable)'s approach to teaching design to AI agents.

## License

[MIT](LICENSE)
