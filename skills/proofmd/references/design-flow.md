# Design flow: start here

Load this before any design work on a profile README. Evidence comes first: by the time you are here, `.proofmd/evidence.json` exists and the user has approved the claims. The ledger includes owner-stated claims taken from the current README (work experience, education, links, private work), so a claim missing from GitHub is not a reason to drop it. Design never adds a claim the ledger does not hold, and never removes an owner-stated claim without the owner's yes.

The surface is one GitHub profile README: the `README.md` in the repo named after the user, plus the images it embeds. Everything visual beyond plain Markdown lives in SVG files committed to that repo, shipped as light/dark pairs through `<picture>`. Read `references/github-rendering.md` before choosing any technique; a direction that needs something GitHub strips is not viable.

The visitor is whoever lands on the profile: a recruiter, a maintainer reviewing a PR, a peer developer, a client. Design for the visitor, not for the owner's taste alone.

## 1. Decide what is already true

Read the current `README.md`, every image it embeds (and where each is hosted), and `.proofmd/design.md` if it exists. Then name which case this is:

- **Empty or default:** no README, or GitHub's generated template. Create a new world: go to `design-new-world.md`.
- **Unstyled:** text, a few badges, maybe a banner from a hosted service (capsule-render, github-readme-stats, a typing SVG). This is the common case. Its look is not a design system, so it carries no visual authority. Its content is a different matter: every fact, link and line of the owner's wording carries into the new README, whether or not GitHub shows evidence for it. Then create a new world: go to `design-new-world.md`.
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
- what would make a polished result feel wrong to them;
- **which activity charts to add** (see below).

### Activity charts: always suggest, never add unasked

Almost every ProofMD README should show the owner's GitHub activity. Always offer it, in this step, as one multi-select question with the contribution snake first and recommended:

- **Contribution snake (Recommended):** their own contribution graph, eaten by a snake in the direction's colours. Made by a workflow in their repo (`github-rendering.md` section 7).
- **Stats card:** stars, commits, PRs, issues.
- **Top languages:** a compact language bar.
- **Streak:** current and longest contribution streak.

Show what each one is in a few words, and mention that the cards load from someone else's server while the snake is built in their own repo. Add only what they tick. If they tick nothing, add nothing and don't ask again. If the owner's current README already has a snake (even a broken or borrowed one), say so and offer to fix it.

Record the answer with `ledger.py decide "activity: snake, top languages"`. In the build, charts form one **Activity** module (`skeletons.md` M19) after the work: projects and experience come first. Colour every chart from the direction's palette, in a light/dark `<picture>` pair, so it belongs to the world rather than sitting on top of it.

Ask product questions only. Never ask for colours, fonts or "which style do you like: minimal, retro, neon?", and never describe a look in a question. A look you name in a question is the look the answer confirms, and it will be your default, not theirs.

The "remember" answer usually ends up on the page as the thesis line. Record it right away (`ledger.py add thesis "<their words>" --source interview:remember`) so it's an approved claim, not something the critique has to question. Record kept widgets the same way (`ledger.py decide "keep stats + streak cards, view counter at the top"`).

To save a round, the visitor question (step 2) can go in the same structured question as the ledger approval, and step 3's questions in the next one.

## 4. The rut

These are what profile READMEs default to. Never offer them as candidates unless the owner asks for them in words:

- "Hi there 👋, I'm …" opening, a typing-text SVG, a wave or gradient banner from a hosted service.
- A wall of technology badges with no evidence behind them.
- Stat cards, streak counters, trophies, visitor counters, stacked one under another in default colours. (The contribution snake and the activity charts are offered in step 3; once the owner says yes, they're part of the brief, built in the world's colours.)
- "Currently learning / ask me about / fun fact" bullet lists, a closing quote.

Its predictable opposite is also the rut:

- The dark terminal / hacker / ASCII look, or the "just one line, very minimal" look adopted only because the default feels cluttered.

If the owner asks for something on this list, they get it, built well: the brief wins. The rut binds your defaults, never their stated choices.

## 5. Shared rules for every direction

- **Truth binds claims and demonstrations alike.** Unlike a product page, a profile describes a real person. Never invent a number, project, employer, skill level or testimonial. Where a direction needs material that does not exist yet (a project screenshot, a short description), leave a clearly marked placeholder and list what the owner must supply.
- **The first viewport is a thesis.** What shows before the visitor scrolls (usually the header image and the first lines) must say something specific. Test: what would a visitor describe an hour later? If the answer is "a nice gradient", nothing was decided.
- **Every image ships in light and dark.** A palette that only works on one GitHub theme is not done.
- **Contact and social links are shields.io badges.** See section 6.
- **Loaded symbols stay out of the decoration.** No flags, insignia or emblems tied to militarism, supremacy or hate movements as motifs, whatever theme the owner picks.

## 6. Contact and social badges

Every README gets a row of [shields.io](https://shields.io/badges/static-badge) badges linking to the owner's socials and contact: LinkedIn, X, Instagram, email, personal site, blog, and whatever else they use. Text links alone are easy to miss; a badge row is where visitors look for them.

**Which links.** Only links from the evidence ledger: the current README, the GitHub profile fields (`blog`, `twitter_username`, public `email`), or the owner's answers. Never guess a handle from their username. If the ledger has no social links, ask once which to include.

**Badge format.** `https://img.shields.io/badge/<label>-<message>-<color>?style=<style>&logo=<slug>&logoColor=<color>&labelColor=<color>`. For a badge with no label, use `<message>-<color>`.
- Escape content: `_` or `%20` for a space, `--` for a literal dash, `__` for a literal underscore.
- `logo` takes a Simple Icons slug (`instagram`, `x`, `gmail`). If a slug renders without its logo, drop the `logo` parameter rather than substituting another brand's icon.
- Every badge is wrapped in a link: `[![LinkedIn](badge-url)](https://linkedin.com/in/handle)`. The shields `link` parameter does nothing in a README.
- Email links use `mailto:`.
- Alt text names the platform, so the row still works if shields.io is down.

**Styled to the direction.** Badges belong to the design, not on top of it:
- Pick one `style` for the whole row (`flat`, `flat-square`, `plastic`, `for-the-badge`, `social`) to match the world's type voice.
- Take `color`, `labelColor` and `logoColor` from the direction's palette, not each brand's own colour, unless the direction calls for brand colours.
- Badges don't switch with GitHub's theme, so choose colours that read on both the light and dark backgrounds. Check both.

**Placement.** Decided by the direction contract: usually under the header or at the close. One row, no more than about six badges. More than that becomes the badge wall from the rut.

**Not the tech-badge wall.** These badges are for contact and socials. A wall of technology badges is still rut (step 4): the stack is shown through evidence, not logos. Add technology badges only if the owner asks for them.