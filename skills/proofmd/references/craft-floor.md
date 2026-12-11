# Craft floor

Load this while building the README and its SVGs. It sets the minimum every ProofMD README meets, whatever the direction, and lists the defaults ProofMD refuses.

The floor (section 1) is not negotiable. The refuse list (section 2) gives way to the owner: if they ask for something on it, build it well.

## 1. The floor

Check every item before running `lint.py` and before the critique.

### Truth

- Every factual sentence traces to an approved entry in `.proofmd/evidence.json`, worded as approved.
- Every owner-stated claim from the current README carries over: work, education, projects, achievements, links. Nothing is dropped because GitHub can't show it, and nothing is removed without the owner's yes.
- No skill levels, no invented numbers or dates, no adjectives the evidence doesn't support ("passionate", "expert", "10x").
- Team projects and projects built on someone else's code say so, and credit them by name if the repo or licence does.
- Nothing the owner has removed comes back. Old commits can still show a name, age, school or location they deleted. Don't use them.
- Placeholders are obvious (`[TODO: project screenshot]`) and listed for the owner.

### Works on GitHub

- Uses only techniques `github-rendering.md` marks Works or Documented.
- `python scripts/check.py README.md` reports 0 errors, and every warning has been fixed or has a reason.
- Every SVG:
  - comes as a light and dark pair inside `<picture>`, with the light file as the `<img>` fallback, and the pair's text is identical;
  - has a `viewBox`, and is sized on the `<img>` (usually `width="100%"`);
  - contains no scripts, links, event handlers, `@import` or files from outside it;
  - uses the skill's bundled fonts through `scripts/fonts.py` (see its header): names and big headings as outlines with `Font.path()`, which needs no font embedded; smaller lines as `<text>` with the font embedded by `style_block()`. Never a linked font. Embed only the fonts that file uses as `<text>`: a divider with no text needs none. Check unusual names first with `fonts.py check <id> "<name>"`;
  - gets `alt` text even when decorative (`alt="Section divider"`): the lint treats an empty alt as missing;
  - credits each font and its licence in a comment, and uses only openly licensed fonts (such as SIL Open Font License).
- Files are named `assets/<name>-light.svg` and `assets/<name>-dark.svg`.
- Hosted images come only from services `github-rendering.md` section 7 allows, each with alt text, and the owner knows which ones depend on someone else's server.
- Each SVG stays small. There's no documented limit, so aim for under 100 KB: each embedded bundled font adds about 20–45 KB, so use outlines for headings and embed one or two fonts at most.

### Readable

- The owner's name, what they do, project names and links exist as real Markdown, not only inside images.
- Every image has alt text that says what it shows or says. A linked image's alt text says where it goes.
- Text inside SVGs is legible at phone width: in a 960-wide viewBox, about 30 units or more (see `github-rendering.md` section 6).
- Text and important shapes have strong contrast in both themes: aim for 4.5:1 for text against what's directly behind it. Light grey on white and dark grey on black both fail.
- Text sits on a calm area. If the background behind a line changes (cracks, patterns, photos), every part of it must still meet the contrast above.

### Light and dark

- Light and dark are the same scene in two lights, not inverted colours: day and night, a lit room and a dark one.
- Check each pair on `#ffffff` and on `#0d1117`. An image edge that disappears into one background needs a fill or a border.
- Things that don't switch with the theme (shields.io badges, PNGs) use colours that read on both.

### Motion

- At most one purposeful animation per image, and it explains the idea (paper printing, pieces joining). Nothing loops forever.
- The first frame is a complete picture. Someone who sees it before the animation runs, or in a screenshot, must still see the name and the point.
- It ends and holds on the finished frame. Look at both the first and the last frame.
- Wrap it in `@media (prefers-reduced-motion: no-preference)`.

### Coherent

- One world across the whole README: one palette, one type voice, one image style, one signature element. Every asset looks like it belongs.
- One rhythm: full-width images share a width, and gaps between sections are consistent.
- Colour is committed. Decide how much colour the world uses and use it throughout. Small accents on a safe neutral background look generic.
- The direction contract's FIRST VIEWPORT is what actually shows before scrolling, at the size the contract says.

### Focused

- The first viewport says something specific about this person in a few seconds.
- Each section has one job, named in the contract's SECTIONS. A section without a job is cut.
- Nothing is there because READMEs usually have it.
- Contact and socials are one shields.io row, built as `design-flow.md` section 6 says, unless the owner said no to badges.

## 2. Refuse

These are what generated READMEs default to. Don't use them unless the owner asks in words:

- "Hi there 👋, I'm …" openings, waving hands, typing-text SVGs.
- Hosted banners and widgets used as decoration: capsule-render waves, trophies, visitor counters, and stats or streak cards in their default colours. If the owner asks for one, use it (see `github-rendering.md` section 7) and style it to the world where the service allows. The activity charts (contribution snake first) are not decoration: `design-flow.md` step 3 always offers them, and the ones the owner confirms go in one Activity module after the work.
- Technology logo walls: rows of language and framework badges. Show the stack through projects, what was built with what. The contact and socials row is not a logo wall.
- "Currently learning / ask me about / fun fact" bullet lists, and closing quotes.
- An emoji on every heading.
- Generic tech decoration: terminal windows, code-editor frames, ASCII art, circuit boards, binary rain, glowing grids.
- AI-default palettes: cream or beige backgrounds with warm accents, neon on near-black, purple-to-blue gradients, glassmorphism.
- Text centred line after line through the whole README. Centre the header if the direction wants it; keep the body left-aligned.
- Filler copy: "I love building things", "always learning", "turning ideas into reality", "passionate developer".

Two final tests:

- **Name swap:** if the README could belong to another developer with only the name changed, it has failed, even if it avoids everything above.
- **Reference check:** a username, profile picture, bio or odd line can be a reference (a show, a game, a joke). Find out what it means before designing around it, and ask the owner if unsure. Reading it literally can make the whole design wrong.

## 3. Copy

- Write in the owner's voice, from their README and answers. Keep their phrases, and keep the meaning of lines they chose, including references.
- Short, specific sentences. Name the project, what it does for someone, and what it was built with.
- No marketing tone, superlatives, or exclamation marks the owner didn't use.
- Keep text short where the owner wants it short. A README with three good lines and strong images is finished.
