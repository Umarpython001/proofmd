# Research 01 — What GitHub Actually Renders in a README

**Date:** 2026-12-01
**Question:** Which visual tools are available to ProofMD inside a GitHub profile README, and which are not?
**Status:** Docs research done and tested on github.com (§8). Still open: phones, Safari, Firefox, the GitHub app.

Confidence labels:
- ✅ **Verified (docs)** — stated in an official GitHub source.
- 🟡 **Strong proxy** — stated in a related source (open-source pipeline, MDN), not GitHub.com production docs.
- ❓ **Unverified** — community knowledge / my expectation. Must be tested.

---

## 1. The rendering pipeline (why things get stripped)

GitHub turns Markdown into HTML in steps (source: [github/markup README](https://github.com/github/markup)):

1. A library converts the markup to HTML (for `.md`: GitHub Flavored Markdown).
2. **The HTML is sanitised**, "aggressively removing things that could harm you and your kin", meaning `script` tags, inline styles, and `class`/`id` attributes.
3. Extra filters add features: emoji, task lists, named anchors, etc.
4. The result is rendered on GitHub.com.

- ✅ GFM is a strict superset of CommonMark. It adds tables, task lists, strikethrough and extended autolinks ([GFM spec](https://github.github.com/gfm/)).
- ✅ The spec says "GitHub.com and GitHub Enterprise perform additional post-processing and sanitization after GFM is converted to HTML" (GFM spec §1.1). **The production allowlist is not published.**
- 🟡 GFM's "tagfilter" escapes these tags: `title, textarea, style, xmp, iframe, noembed, noframes, script, plaintext` (GFM spec §6.11).

**Consequence for ProofMD:** design rules have to come from what we *observe* on GitHub, not from what HTML can do in general. That's why the rendering lab in §7 exists.

## 2. The allowlist (best available proxy)

The open-source [html-pipeline sanitization filter](https://github.com/gjtorikian/html-pipeline/blob/main/lib/html_pipeline/sanitization_filter.rb) is the closest public match to production I found. No source confirms that production uses the same list. 🟡

**Allowed elements:**
`h1–h6, p, br, hr, div, span, b, i, strong, em, s, strike, del, ins, sup, sub, small, mark, a, img, picture, source, pre, code, tt, kbd, samp, var, q, blockquote, cite, abbr, dfn, time, bdo, ruby, rt, rp, wbr, ol, ul, li, dl, dt, dd, table, thead, tbody, tfoot, tr, td, th, caption, figure, figcaption, details, summary`

**Useful allowed attributes for design:**
- Global: `align`, `valign`, `width`, `height`, `border`, `colspan`, `rowspan`, `nowrap`, `title`, `alt`, `dir`, `open`, `media`, `hspace`, `name`, `id`*, `aria-*`. (Production differs: T10 showed `border` being stripped.)
- `a`: `href` · `img`: `src`, `alt`, `loading` · `source`: `srcset` (+ global `media`)
- `img src` protocols: `http`, `https`, relative paths.

**Not allowed:** `style`, `class`, `<style>`, `<script>`, `<iframe>`, `<form>`, `<input>`, `<video>`/`<audio>` as raw HTML, `<svg>` inline, `<font>`, `<center>`, `bgcolor`, `color`.

\* The `id` conflict: github/markup says `id` is removed, but html-pipeline allows it. ✅ Settled by T11: GitHub keeps `id` and `name` on links but prefixes them with `user-content-`.

### Your hypotheses, checked
| Your hypothesis | Verdict |
|---|---|
| "Can't add JavaScript" | ✅ Correct. `<script>` is removed, and JS is disabled inside SVG images too (MDN). |
| "Can't add CSS classes" | ✅ Correct. `class`, `style` and `<style>` are all stripped. |
| "Can't change fonts" | ✅ Correct for the README text itself (no `<font>`, no CSS). **But** fonts *can* be changed inside an SVG image if the font is embedded in the file (see §4). |
| "Can't add animation" | ⚠️ Partly. Nothing in the Markdown/HTML layer can animate. **SVG images can animate** (CSS `@keyframes` / SMIL inside the SVG) ✅ T2/T3, and animated GIF/WebP files play. |
| "Main animation source is SVGs as images" | ✅ Yes, that's the main route. GIFs are the other. |
| "Not sure about `<picture>`" | ✅ Supported and officially documented, including for light/dark themes. |

## 3. What's documented as working in `.md` files

| Feature | Status | Notes / design use | Source |
|---|---|---|---|
| Headings h1–h6, auto anchors | ✅ | Auto TOC in the file "Outline" menu (repo view only). | [basic syntax][basic] |
| Bold, italic, strikethrough, `<sub>`, `<sup>`, `<ins>` | ✅ | `<ins>` = underline. Small typographic accents. | [basic][basic] |
| Line breaks | ✅ | In `.md` files a single newline does **not** break the line. Use two trailing spaces, `\`, or `<br/>`. Easy for generated output to get wrong. | [basic][basic] |
| Images, relative paths | ✅ | `/assets/x.svg` resolves from the repo root. **Lets us commit SVGs into the profile repo** and avoid depending on external hosts. | [basic][basic] |
| `<picture>` + `prefers-color-scheme` | ✅ | Official light/dark image switching. Markup in §5. | [quickstart][qs], [changelog 2022](https://github.blog/changelog/2022-05-19-specify-theme-context-for-images-in-markdown-beta/) |
| Tables + column alignment | ✅ | Docs list comments/issues/PRs/wikis, but tables also render in files. ✅ T10: borders are GitHub's own styling and `border="0"` doesn't remove them, which limits "grid" layouts. | [tables][tables] |
| `<details>` / `<summary>` (+ `open`) | ✅ | Collapsible sections, good for "deep evidence" without cluttering the page. | [collapsed][collapsed] |
| Fenced code + syntax highlighting | ✅ | Languages via Linguist. Code blocks work as a "terminal" aesthetic. | [code blocks][code] |
| Mermaid diagrams | ✅ | "available in … Markdown files". Version was 12.3.0 on 2026-12-02, and third-party plugins may error. GitHub controls the styling, so the theme can't be customised much. | [diagrams][diagrams] |
| GeoJSON / TopoJSON / ASCII STL | ✅ | Interactive maps/3D. A novelty; probably not useful. | [diagrams][diagrams] |
| Math (MathJax) | ✅ | `$…$`, `$$…$$`, ` ```math `. A niche use. | [math][math] |
| Alerts `> [!NOTE]` | ✅ | 5 types: NOTE, TIP, IMPORTANT, WARNING, CAUTION. **Can't be nested** inside other elements. Colour is fixed by GitHub. | [basic][basic] |
| Footnotes | ✅ | Not supported in wikis, but fine in files. | [basic][basic] |
| Emoji `:shortcode:` | ✅ | | [basic][basic] |
| HTML comments | ✅ | Hidden in output. **Useful for ProofMD**: embed hidden evidence and provenance markers (e.g. `<!-- proofmd:source repo/x -->`). | [quickstart][qs] |
| Colour swatches (`` `#0969DA` ``) | ❌ in READMEs | "only supported in issues, pull requests, and discussions". | [basic][basic] |
| Task lists | ✅ | Checkboxes are read-only in files. | [GFM spec](https://github.github.com/gfm/) |

## 4. SVG images: the main visual tool

When an SVG is loaded as an image (`<img>` or `![]()`), browsers apply these restrictions ([MDN: SVG as an image](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_as_an_image)) 🟡:
- **JavaScript is disabled.**
- **External resources can't be loaded** (images, stylesheets, and in practice web fonts). They *can* be used if they're inlined as `data:` URIs.
- `:visited` styles and OS widget styling are disabled.

What this means for ProofMD:
- ✅ **Custom fonts work inside SVGs when the font is inside the file:** (a) embedded as base64 `@font-face` (T16), or (b) text converted to shapes (T17). Use openly licensed fonts.
- 🚫 **What doesn't work is *linking* to a font on the internet**, such as a Google Fonts `@import` (T4). The browser silently uses a fallback font.
- System fonts also work (T4), but they vary by device.
- **Animation:** CSS `@keyframes` and SMIL `<animate>` inside the SVG both run on GitHub ✅ (T2, T3).
- **No clickable areas inside an SVG.** The whole image can be wrapped in one `<a>`, but there are no separate hotspots. ❓
- `foreignObject` (HTML/CSS inside an SVG) renders on GitHub (T5), but Safari has reported bugs, so prefer native SVG (Research 02 §5).
- ✅ `image/svg+xml` is on Camo's supported MIME list ([atmos/camo mime-types.json](https://raw.githubusercontent.com/atmos/camo/master/mime-types.json)).

**Committed SVGs vs. external services:**
- **External images** go through Camo, GitHub's image proxy. Camo caches them, so updates can be slow, and GitHub recommends `Cache-Control: no-cache` on the origin and `curl -X PURGE` only as a last resort ([about anonymized URLs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-anonymized-urls)). Images behind auth or on private networks can't be shown.
- ✅ **github-readme-stats is no longer maintained.** Its README says to use the successor "GitHub Stats Extended", and the public Vercel instance "is best-effort and can be unreliable due to rate limits and traffic spikes" ([repo](https://github.com/anuraghazra/github-readme-stats)). That's a direct risk for any README that depends on it.
- **Implication (recommendation, to confirm in Research 02):** ProofMD should **generate static SVGs and commit them into the user's profile repo** (`assets/` + relative paths). That means no external hosting, no rate limits, no Camo caching problems, and full design control. Live stats become optional extras, not something the design depends on.

## 5. Light/dark theming (officially supported)

```html
<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Banner for Jane Doe — backend engineer" src="assets/banner-light.svg">
</picture>
```
Source: [quickstart][qs]. The older `#gh-dark-mode-only` URL-fragment trick exists, but I couldn't confirm its current status. **Use `<picture>`.**

❓ Alternative: a single SVG with `@media (prefers-color-scheme: dark)` *inside* it. This depends on the OS/browser setting, not the GitHub theme, so it can show the wrong theme when the two differ. Test and compare.

## 6. Layout toolkit available to ProofMD (summary)

| Goal | Technique |
|---|---|
| Centring | `<p align="center">`, `<div align="center">`, `<h1 align="center">` |
| Floating image beside text | `<img align="right" width="…">` ✅ text wraps around it (T8d) |
| Multi-column | HTML `<table>` with `<td valign="top" width="50%">` (has visible borders) **or** images placed next to each other |
| Spacing | `<br>`, `&nbsp;`, `hspace` ❓, transparent spacer images |
| Visual blocks (cards, banners, headers) | Generated SVGs with `<picture>` light/dark variants |
| Typography beyond Markdown | Only inside SVGs (embedded fonts / outlined text) |
| Colour | Only inside images (SVG/PNG) and shields.io badges. **Text colour can't be set.** |
| Motion | SVG CSS/SMIL animation ✅, animated GIF/WebP |
| Progressive disclosure | `<details>`/`<summary>` |
| Diagrams | Mermaid (styling limited) or generated SVG |
| Hidden metadata | HTML comments |

**Design principle this suggests:** *The Markdown layer is the structure; SVG is the skin.* Each design direction is mostly (a) a layout pattern built from the allowed HTML and (b) a set of SVG component templates (banner, section headers, project cards, stat blocks, dividers) with a colour and typography system.

## 7. What the rendering lab set out to test

_Original question list, kept for reference. Answers are in §8._

`tests/rendering-lab/will-it-render.md` + SVGs test each ❓ item. Push the repo, open that file on GitHub, and record the results in §8 for: desktop light, desktop dark, mobile browser, and the GitHub mobile app.

Priority questions:
1. Do CSS and SMIL animations inside committed SVGs animate?
2. Does an embedded base64 font render inside an SVG? Does a Google Fonts `@import` fail?
3. Does `foreignObject` render?
4. Does in-SVG `prefers-color-scheme` follow the GitHub theme or the OS?
5. `<img align="right">` text wrapping; `width` as a percentage; `hspace`.
6. Are `style`, `class` and `bgcolor` stripped? (Expected: yes.)
7. Are `id` / `name` anchors prefixed with `user-content-`?
8. Table borders: can they be removed with `border="0"`? (Expected: no.)
9. How do tables and side-by-side images behave at mobile width?
10. Mermaid version (`info`).

## 8. Empirical results

**Run 1: 2026-12-02**, viewed on github.com (`tests/rendering-lab/will-it-render.md`). The tester reported a single pass/fail per test, so results are not yet split by device.

| # | Test | Result | Meaning for ProofMD |
|---|---|---|---|
| T1 | `<picture>` light/dark | ✅ Works | Every visual can have light and dark variants. |
| T2 | CSS `@keyframes` in SVG | ✅ Animates | **Motion is available** through committed SVGs. |
| T3 | SMIL `<animate>` in SVG | ✅ Animates | A second animation method. |
| T4 | Font *linked* from Google Fonts, and a system font | 🚫 Linked font blocked (plain fallback shown) · ✅ system font works | Never link to fonts. Put them inside the file instead: **see T16 and T17, which work.** |
| T5 | `foreignObject` (HTML+CSS in SVG) | ✅ Works | **Big result.** Gradients, rounded corners, shadows and CSS layout are all possible *inside* SVG components. Still need to check Safari/iOS and the GitHub app. **Update:** Safari has reported `foreignObject` bugs, so native SVG is preferred (see Research 02 §5). |
| T6 | In-SVG `prefers-color-scheme` | ✅ Switches (**deferred**: OS vs GitHub theme not tested) | Until this is confirmed, use `<picture>` (T1) for theming. It's the documented method. |
| T7 | `style` / `class` / `bgcolor` / `<font>` | 🚫 Stripped (as expected) | Confirms: no styling in the Markdown layer. |
| T8 | `align` on h3/p/div | ✅ Works | Centring and right-alignment are available. Float (T8d) and % width (T8e) confirmed on the live page. |
| T9 | Side-by-side images | ✅ Works | Multi-column "card grids" made from images are possible. Mobile not yet checked. |
| T10 | Table `border="0"` | 🚫 **Corrected:** borders are still there. GitHub strips `border`; the lines are faint in dark mode and easy to miss | Tables can't be an invisible grid. Use side-by-side images (T9) or put the columns inside one SVG. |
| T11 | Anchor ids | ✅ Kept, prefixed with `user-content-` (read from the live HTML) | Low priority (only matters for in-page navigation). |
| T12 | Alerts, `<details>`, footnotes, kbd, sub/sup, emoji | ✅ Works | |
| T13 | Mermaid | ✅ Renders, **v12.3.0** | Mermaid styling is controlled by GitHub; use it for real diagrams only, not decoration. |
| T14 | Inline `<svg>` in Markdown | 🚫 Stripped (as expected) | SVGs must be separate files referenced by `<img>`. |
| T15 | HTML comment | ✅ Hidden | Hidden provenance/evidence markers are viable. |

**Run 2: 2026-12-02**, on github.com (browser not recorded).

| # | Test | Result | Meaning for ProofMD |
|---|---|---|---|
| T16 | Font embedded in SVG | ✅ Handwriting font shows | Embedded fonts work on real GitHub. |
| T17 | Text converted to shapes | ✅ Handwriting font shows | Works, and needs no font support from the browser. |
| T18 | Script + API call in SVG | 🚫 No live data (as expected) | Live data has to be written into the file beforehand. |

**Run 3: 2026-12-02**, live page opened in headless Chrome (logged out, dark, desktop width) and its HTML inspected. Corrected T10 and settled T8d, T8e and T11. The narrow-width attempt failed, so mobile is still untested.

## 9. Open questions carried forward
- Is the GitHub.com production sanitiser allowlist identical to html-pipeline's? This can only be answered by testing.
- Which file sizes are reasonable for SVGs with embedded fonts? Camo doesn't document a size limit.
- How does the GitHub mobile app render profile READMEs? It may differ from the web.

[basic]: https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
[qs]: https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github
[tables]: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-tables
[collapsed]: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections
[code]: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-and-highlighting-code-blocks
[diagrams]: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams
[math]: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions
