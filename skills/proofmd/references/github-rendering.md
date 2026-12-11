# What GitHub renders

Load this before choosing a design direction, and again before writing any README or SVG. A design that looks right in a local preview can break once it's pushed, because GitHub strips a lot. A direction that needs something on the Broken list, or depends on something Unverified, is not viable.

This file is also ProofMD's record of what GitHub really does. When a test settles a technique, update its row with the result, the test ID and the date.

## Status labels

- **Works:** tested on github.com. The test ID points to the record in section 8.
- **Documented:** GitHub's docs say it works, but we haven't tested it ourselves. Use it.
- **Unverified:** not tested. Don't make a direction depend on it. If one would, tell the owner and plan a fallback.
- **Broken:** stripped, blocked or never runs. Never use.

Unless a row says otherwise, "Works" means desktop Chrome or Edge on github.com. Safari, Firefox, phone browsers and the GitHub mobile app are still untested.

## 1. How GitHub processes a README

1. Markdown becomes HTML (GitHub Flavored Markdown, a superset of CommonMark).
2. The HTML is **sanitised**: scripts, inline styles, `class` and many tags are removed. GitHub doesn't publish its exact allowlist. The open-source html-pipeline list is the closest public match, but production differs (T10).
3. Remote images are rewritten to go through **Camo**, GitHub's image proxy, which caches them.

Consequence: **all visual design beyond plain Markdown lives inside images.** The README's HTML only arranges images and text. Colour, type, texture and layout are SVG work.

## 2. The profile README

| Fact | Status |
| --- | --- |
| Shows on the profile only from a **public** repo named exactly like the username (`<username>/<username>`), with `README.md` at its root | Documented |
| Relative image paths (`assets/hero-light.svg`) load files from the same repo | Documented, Works |
| Committed images avoid Camo's caching and other people's servers going down | Works |
| Remote images are cached by Camo, so changes can take a while to show, and images behind a login can't load | Documented |
| A single newline doesn't break a line in `.md` files. Use `<br>`, a trailing `\` or a blank line | Documented |

## 3. Markdown and HTML

| Technique | Status | Notes |
| --- | --- | --- |
| Headings, lists, links, bold, italic, strikethrough, code, blockquotes | Documented | |
| `<sub>`, `<sup>`, `<ins>`, `<kbd>`, emoji shortcodes | Works (T12) | |
| Footnotes | Works (T12) | |
| Alerts: `> [!NOTE]`, `TIP`, `IMPORTANT`, `WARNING`, `CAUTION` | Works (T12) | Colours are fixed by GitHub. Can't be nested inside other elements. |
| `<details>` / `<summary>`, with `open` | Works (T12) | Good for long lists, older work and extra links. |
| Tables (pipe or HTML) | Works (T10) | GitHub always draws borders: `border="0"` is stripped. Tables can't be an invisible layout grid. |
| `<picture>` with `<source media="(prefers-color-scheme: dark)">` | Works (T1), Documented | The way to switch images with the theme. Use it for every SVG. |
| `align` on `<p>`, `<div>`, `<h1>`–`<h6>` | Works (T8) | `center` and `right`. |
| `<img align="right" width="...">` with text wrapping beside it | Works (T8d) | End the wrap with `<br clear="right">`. |
| `<img width="50%">` (percentage widths) | Works (T8e) | |
| Images side by side in one `<p>` | Works (T9) | Phone widths untested: they may wrap onto separate lines. |
| `<img align="top">` to stack images with no gap between them | Unverified | GitHub's Markdown API keeps the attribute (2026-12-04, practice previews), but gap-free stacking hasn't been seen on github.com. Design so a small gap looks deliberate. |
| `hspace` on images | Unverified | |
| Whole image wrapped in a link: `<a href><img></a>` or `[![alt](src)](href)` | Documented | One link per image. There's no way to make parts of an image clickable. |
| `id` / `name` on elements | Works (T11) | Kept, but prefixed with `user-content-`. Only matters for in-page links. |
| HTML comments | Works (T15) | Hidden. Useful for markers such as `<!-- proofmd:generated -->`. |
| Mermaid diagrams | Works (T13) | Version 12.3.0 on 2026-12-02. GitHub controls the styling, so use it only for real diagrams, never decoration. |
| Math (`$...$`, ` ```math `) | Documented | |
| Colour swatches (`` `#0969DA` ``) | Broken | Only work in issues, pull requests and discussions. |
| `#gh-dark-mode-only` / `#gh-light-mode-only` image fragments | Unverified | Older method. Use `<picture>` instead. |
| `style`, `class`, `bgcolor`, `<font>`, `color` | Broken (T7) | Stripped. Text colour, fonts and backgrounds can't be set in the README. |
| `<script>`, `<style>`, `<iframe>`, `<form>`, `<input>`, `<object>`, `<embed>`, `<link>`, `<meta>` | Broken | Removed by the sanitiser. |
| Raw `<video>` and `<audio>` | Broken | Not on the allowlist. |
| Inline `<svg>` in the Markdown | Broken (T14) | SVGs must be separate files shown through `<img>`. |
| Event handlers (`onclick`, ...) | Broken | Removed. |

## 4. SVG shown as an image

A README SVG is shown through `<img>`, and browsers treat an SVG loaded that way as a closed, static document: scripts don't run and nothing outside the file loads.

| Technique | Status | Notes |
| --- | --- | --- |
| Shapes, paths, gradients, patterns, masks, clip paths, `<use>` | Works | The core of every ProofMD asset. |
| Presentation attributes (`fill`, `stroke`, `font-size`) | Works | |
| `<style>` block inside the SVG | Works (T2, T16) | Fine for `@font-face`, `@keyframes` and class rules inside the file. |
| CSS `@keyframes` animation | Works (T2) | |
| SMIL `<animate>` | Works (T3) | |
| `@media (prefers-reduced-motion)` inside the SVG | Unverified | Use it anyway. It costs nothing if it's ignored. |
| Font embedded as base64 `@font-face` | Works (T16) | Use the bundled fonts via `scripts/fonts.py` (already cut to Latin). Credit them in a comment. Firefox and Safari untested. |
| Text converted to paths | Works (T17) | Needs no font support at all. Best for names and headings: `Font.path()` in `scripts/fonts.py`. Can't be edited by simple text replacement. |
| System fonts (`font-family="Georgia, serif"`) | Works (T4) | Look different on each device. Fine for small text and live numbers. |
| Fonts loaded by `@import` or URL (such as Google Fonts) | Broken (T4) | A fallback font shows silently. |
| Images or files referenced from outside the SVG | Broken | Embed them as `data:` URIs or draw them. |
| `<foreignObject>` (HTML and CSS inside SVG) | Works (T5), but avoid | Renders in Chrome on github.com, but Safari has reported bugs with it. Native SVG can do gradients, rounded corners and shadows. |
| `prefers-color-scheme` inside one SVG | Unverified (T6) | It switches, but it may follow the device's setting rather than GitHub's theme. Use a `<picture>` pair instead. |
| `<script>`, event handlers, API calls | Broken (T18) | Never run. Live data must be written into the file beforehand (section 7). |
| `<a href>` links inside the SVG | Broken | Not clickable in an image. Link the whole image instead. |

GitHub serves committed SVGs with `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; sandbox`. Embedded fonts still worked under that header in Chrome and Edge.

There's no documented size limit for SVGs. Each embedded bundled font adds about 20–45 KB; headings drawn as outlines add only a few KB.

## 5. Light and dark

- GitHub has light, dark and dimmed themes. The README background is about `#ffffff` in light and `#0d1117` in dark.
- Every SVG ships as a light and dark pair inside `<picture>`:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="What the image shows or says" src="assets/hero-light.svg" width="100%">
</picture>
```

- The `<img>` is the light version and the fallback. It needs alt text.
- Anything that doesn't switch with the theme must read on both backgrounds: shields.io badges, PNGs and GIFs.

## 6. Width and phones

- Give every SVG a `viewBox`, and set its display size on the `<img>` (`width="100%"`), so it scales with the column.
- The README column on desktop is roughly 830–850 px wide (not yet measured exactly). On a phone it's about 350–380 px.
- **Text in an SVG shrinks with the image.** A 960-wide SVG shown on a 375 px phone is drawn at about 0.39 scale. To stay at least 12 px tall on a phone, text in a 960-wide viewBox needs to be about **30 units or more**. Scale that to other widths: minimum size ≈ 12 × viewBox width ÷ 375.
- Anything people need to read or copy (name, role, project names, links) also goes in real Markdown. Screen readers only get the image's alt text.
- Tables always show borders and squeeze badly on phones. For columns, use side-by-side images or draw the columns inside one SVG.

## 7. Hosted images and live data

ProofMD designs and commits its own visuals, but hosted services are allowed for what it can't reasonably make itself.

- **shields.io badges** are the default for the contact and socials row (see `design-flow.md` section 6). Wrap every badge in a link: the shields `link` parameter does nothing in a README.
- **Hosted widgets the owner confirms**, such as live stats or a recent-activity feed. `design-flow.md` step 3 always offers the activity charts (contribution snake first); add only the ones the owner says yes to.

How hosted images behave:

- They load through Camo, so changes can take a while to appear.
- They don't switch with the theme unless the service makes separate light and dark URLs. If it does, put them in a `<picture>` pair. If not, check the image reads on both backgrounds.
- They break when their server does. The public github-readme-stats server returned HTTP 503 `DEPLOYMENT_PAUSED` on 2026-12-02, and its repo says it's no longer maintained. Its successor is github-stats-extended, and capsule-render calls itself "best-effort". Prefer maintained services, or a version the owner hosts themselves.
- Give each one alt text that still makes sense if the image fails, and tell the owner which images depend on someone else's server.
### Widget hosts

Use these instead of researching hosts on each run. Checked 2026-12-11; `collect.py` and `check.py` flag the dead ones.

| Widget | Host and URL | Colour params | Status |
| --- | --- | --- | --- |
| Stats card | `https://github-stats-extended.vercel.app/api?username=<user>&show_icons=true` | `bg_color`, `title_color`, `text_color`, `icon_color`, `border_color` (hex, no `#`), `hide_border=true` | Maintained successor of github-readme-stats; returns an image with these params (check.py --online, 2026-12-11) |
| Top languages | `https://github-stats-extended.vercel.app/api/top-langs/?username=<user>&layout=compact` | same as above | as above |
| Streak | `https://streak-stats.demolab.com/?user=<user>` | `background`, `border`, `stroke`, `ring`, `fire`, `currStreakNum`, `sideNums`, `currStreakLabel`, `sideLabels`, `dates`, `hide_border=true` | Maintained (DenverCoder1); returns an image with these params (2026-12-11) |
| Profile views | `https://komarev.com/ghpvc/?username=<user>&label=Profile%20views&color=<hex>&style=flat-square` | `color`, `style` | Works |
| Contribution snake | The owner's own `output` branch, made by the workflow below | in the workflow | Works once the workflow has run |
| ~~github-readme-stats.vercel.app~~ | | | **Dead:** paused, HTTP 503 |
| ~~github-readme-streak-stats.herokuapp.com~~ | | | **Dead:** Heroku free apps are gone |

Give each a light and dark URL in a `<picture>` pair, with the palette's colours.

**The snake** draws the owner's contribution graph. It must come from *their* repo. A README that loads `raw.githubusercontent.com/<someone-else>/...snake.svg` shows someone else's graph. Commit this as `.github/workflows/snake.yml` in the `<user>/<user>` repo:

```yaml
name: snake
on:
  schedule: [{cron: "0 0 * * *"}]
  workflow_dispatch:
  push: {branches: [main]}
permissions:
  contents: write          # needed to push the output branch
jobs:
  generate:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: Platane/snk@v3
        with:
          github_user_name: ${{ github.repository_owner }}   # never ${{ username }}: that's an invalid expression and the workflow never starts
          outputs: |
            dist/github-snake.svg?color_snake=<ink>&color_dots=<empty>,<l1>,<l2>,<l3>,<l4>
            dist/github-snake-dark.svg?palette=github-dark&color_snake=<ink-dark>&color_dots=<empty-dark>,<d1>,<d2>,<d3>,<d4>
      - uses: crazy-max/ghaction-github-pages@v4
        with: {target_branch: output, build_dir: dist}
        env: {GITHUB_TOKEN: "${{ secrets.GITHUB_TOKEN }}"}
```

Then show `https://raw.githubusercontent.com/<user>/<user>/output/github-snake.svg` (and `-dark`) in a `<picture>` pair. `color_dots` takes five colours, from empty to busiest. The image is broken until the workflow has run once: tell the owner to push to the default branch, then check the Actions tab (or run it by hand with *Run workflow*). If the owner's repo already has a snake workflow, replace it: `collect.py` reports whether its recent runs failed and why.

**Camo caches the broken image.** If anyone views the README (a branch preview, the profile) before the workflow has made the files, GitHub's image proxy can keep serving the failure after the files exist. Avoid it: tell the owner to merge first and look after the workflow run is green. Fix it: add or bump a query string on both snake URLs (`github-snake.svg?v=2`), which makes GitHub fetch them again. Check the real files first with `https://raw.githubusercontent.com/<user>/<user>/output/github-snake.svg`: if that loads, the problem is the cache.

- **Live numbers** need a scheduled GitHub Action in the owner's repo that rewrites values in the committed SVGs. Give every live value a stable `id` (`<text id="stat-public-repos">`), use a system font for it, and leave room for the number to grow. Schedules run at most every 5 minutes, can be delayed, and stop after 60 days without repo activity in public repos.

## 8. Test record

Every **Works** and **Broken** status above comes from a test the ProofMD maintainers ran on github.com. This table is the record. If you need a technique this file doesn't list, treat it as **Unverified**: build a fallback, and tell the owner. A quick check of what the sanitiser keeps: `shoot.py --page README.md`, which renders through GitHub's Markdown API.

### Results so far

| Test | Technique | Result |
| --- | --- | --- |
| T1 | `<picture>` light and dark | Works, 2026-12-02 |
| T2, T3 | CSS and SMIL animation in SVG | Works, 2026-12-02 |
| T4 | Linked web font / system font | Linked font broken, system font works, 2026-12-02 |
| T5 | `foreignObject` | Works in Chrome, 2026-12-02. Safari bugs reported |
| T6 | `prefers-color-scheme` inside SVG | Switches, but which setting it follows wasn't tested |
| T7 | `style`, `class`, `bgcolor`, `<font>` | Stripped, 2026-12-02 |
| T8 | `align`, float, percentage width | Works, 2026-12-02 |
| T9 | Side-by-side images | Works on desktop, 2026-12-02 |
| T10 | Table `border="0"` | Borders stay, 2026-12-02 |
| T11 | Anchor ids | Prefixed with `user-content-`, 2026-12-02 |
| T12 | Alerts, `<details>`, footnotes, `<kbd>`, sub and sup, emoji | Works, 2026-12-02 |
| T13 | Mermaid | Works, version 12.3.0, 2026-12-02 |
| T14 | Inline `<svg>` | Stripped, 2026-12-02 |
| T15 | HTML comment | Hidden, 2026-12-02 |
| T16 | Font embedded in SVG | Works, 2026-12-02 |
| T17 | Text converted to paths | Works, 2026-12-02 |
| T18 | Script and API call in SVG | Never runs, 2026-12-02 |
