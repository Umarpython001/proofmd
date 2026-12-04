# Design flow: start here

Load this before any design work on a profile README. Evidence comes first: by the time you are here, `.proofmd/evidence.json` exists and the user has approved the claims. Design never adds a claim the ledger does not hold.

The surface is one GitHub profile README: the `README.md` in the repo named after the user, plus the images it embeds. Everything visual beyond plain Markdown lives in SVG files committed to that repo, shipped as light/dark pairs through `<picture>`. Read `references/github-rendering.md` before choosing any technique; a direction that needs something GitHub strips is not viable.

The visitor is whoever lands on the profile: a recruiter, a maintainer reviewing a PR, a peer developer, a client. Design for the visitor, not for the owner's taste alone.

## 1. Decide what is already true

Read the current `README.md`, every image it embeds (and where each is hosted), and `.proofmd/design.md` if it exists. Then name which case this is:

- **Empty or default:** no README, or GitHub's generated template. Create a new world: go to `design-new-world.md`.
- **Unstyled:** text, a few badges, maybe a banner from a hosted service (capsule-render, github-readme-stats, a typing SVG). This is the common case. Its look is not a design system, so it carries no visual authority. Keep its facts, links and the owner's own wording, then create a new world: go to `design-new-world.md`.
- **Established:** a coherent look the owner made on purpose (consistent palette, custom images, a clear layout), with or without `.proofmd/design.md`. A missing design file does not erase a look that already exists. Inherit it: go to `design-update.md`, and record the look in `.proofmd/design.md` if it was never written down.
- **Redesign requested:** the owner explicitly asks for a new look. Keep every fact, link, project and the owner's wording; treat the old look as evidence of what to move away from, never as something to polish. Go to `design-new-world.md`.
- **Local addition:** a new section, a new project card, an updated stat. It inherits the existing look. Never turn a small addition into a new-identity exercise; build it directly.

When it is unclear whether the owner wants an upgrade or a new look, ask. Never split the difference by polishing a look you were asked to replace.

## 2. Ask who visits, then pick the mode

Ask the owner first, in one structured question: who do they most want visiting this profile, and what should that person do after? (A recruiter who contacts them, a maintainer who trusts their PRs, a peer who stars a project, a client who gets in touch.)

Their answer sets the mode, which names what success looks like for the visitor:

- **Persuade:** the visitor should decide to act (hire, contact, try a project). Recruiter- and client-facing profiles. Full ambition.
- **Read:** the visitor should understand what this person works on. Open-source maintainers and peers. Ambition shows as clarity and restraint.
- **Experience:** the profile is itself the work (designers, creative coders). The visual world can lead.

Choose from the answer, never from the owner's stack.

## 3. Ask what will change the work

Then ask two or three follow-up questions in one structured question, adapted to the mode:

- **Persuade:** what the visitor should believe about the owner, and which projects or contributions in the evidence ledger prove it.
- **Read:** what a visiting developer should understand in ten seconds, which work matters most, where they should go next.
- **Experience:** what should lead, and what the visitor should feel or explore.

In every mode, also ask:

- the one thing a visitor should remember an hour after leaving (this becomes the THESIS and the first viewport);
- what must stay untouched (a bio line they wrote, a link, a banner they love);
- what would make a polished result feel wrong to them.

Ask product questions only. Never ask for colours, fonts or "which style do you like: minimal, retro, neon?", and never describe a look in a question. A look you name in a question is the look the answer confirms, and it will be your default, not theirs.

## 4. The rut

These are what profile READMEs default to. Never offer them as candidates unless the owner asks for them in words:

- "Hi there 👋, I'm …" opening, a typing-text SVG, a wave or gradient banner from a hosted service.
- A wall of technology badges with no evidence behind them.
- Stat cards, streak counters, trophies, the contribution snake, visitor counters, stacked one under another.
- "Currently learning / ask me about / fun fact" bullet lists, a closing quote.

Its predictable opposite is also the rut:

- The dark terminal / hacker / ASCII look, or the "just one line, very minimal" look adopted only because the default feels cluttered.

If the owner asks for something on this list, they get it, built well: the brief wins. The rut binds your defaults, never their stated choices.

## 5. Shared rules for every direction

- **Truth binds claims and demonstrations alike.** Unlike a product page, a profile describes a real person. Never invent a number, project, employer, skill level or testimonial. Where a direction needs material that does not exist yet (a project screenshot, a short description), leave a clearly marked placeholder and list what the owner must supply.
- **The first viewport is a thesis.** What shows before the visitor scrolls (usually the header image and the first lines) must say something specific. Test: what would a visitor describe an hour later? If the answer is "a nice gradient", nothing was decided.
- **Every image ships in light and dark.** A palette that only works on one GitHub theme is not done.
- **Loaded symbols stay out of the decoration.** No flags, insignia or emblems tied to militarism, supremacy or hate movements as motifs, whatever theme the owner picks.