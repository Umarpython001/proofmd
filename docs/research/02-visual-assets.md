# Research 02 — How ProofMD Should Produce Visuals

**Date:** 2026-12-02
**Question:** Hosted image services, or SVGs that ProofMD generates and commits to the user's repo?
**Answer:** Generate and commit. Live data, if wanted, comes from a scheduled GitHub Action that rewrites the SVGs.

Labels: ✅ measured or stated in a primary source · 🟡 indirect evidence · ❓ untested

## 1. Hosted services

All of them work the same way: URL parameters go in, a server fills a template, an SVG comes out. No account is described for capsule-render; the URL is the whole interface.

| Service | What it offers | Reliability | Licence |
|---|---|---|---|
| [capsule-render](https://github.com/kyechan99/capsule-render) | Header/footer banners, fixed list of shapes | ✅ README: "best-effort basis and may be unstable"; advises self-hosting | MIT |
| [shields.io](https://github.com/badges/shields) | Badges, static and dynamic | ✅ README claims 1.6 billion images a month; no limits stated there | MIT / Apache-2.0 (per README) |
| [github-readme-stats](https://github.com/anuraghazra/github-readme-stats) | Stats cards | ✅ Unmaintained. **Public server returned HTTP 503 `DEPLOYMENT_PAUSED` on 2026-12-02** (one request) | not checked |
| [github-stats-extended](https://github.com/stats-organization/github-stats-extended) | Its maintained successor | Public Vercel instance, can be self-hosted | MIT |

Problems for ProofMD: limited to the template's options, so profiles look alike; and if the server goes down, the profile breaks.

## 2. Projects that commit their SVGs

- ✅ [github-readme-stats-action](https://github.com/stats-organization/github-readme-stats-action): an Action renders cards, commits `profile/*.svg`, and the README embeds them by relative path. Needs `contents: write`.
- ✅ [lowlighter/metrics](https://github.com/lowlighter/metrics): HTML+CSS inside SVG, commits on each run, needs a personal access token. Its architecture notes warn that SVG "renders differently depending on OS and browsers".
- ✅ [Andrew6rant](https://github.com/Andrew6rant/Andrew6rant): a Python script queries the GitHub API and replaces text in `dark_mode.svg` and `light_mode.svg` by element `id`. Closest to what we need. No licence seen, so learn from the idea and don't copy code.

## 3. Can an SVG run a script and call an API?

**No.** ✅ Tested with `script-api.svg` in headless Chrome:
- Opened directly: the script ran and fetched live data from the GitHub API.
- Through `<img>`, as a README does: the script did not run.

This is browser behaviour for SVG-as-image ([MDN](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_as_an_image): "JavaScript is disabled"), so there's no way around it inside the file.

**The alternative:** move the script out of the SVG.

```
schedule (e.g. daily) -> GitHub Action in the user's profile repo
  -> Python script calls the GitHub API
  -> rewrites the numbers in assets/*.svg -> commits
```

**Chosen approach (2026-12-02).** To make it possible, every live value in a generated SVG gets a stable `id` (e.g. `<text id="stat-public-repos">`), uses a system font, and has room for the number to grow. The Action then changes only those values and never the design.

Limits ([GitHub docs](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)): ✅ minimum interval 5 minutes, runs can be delayed or dropped under load, and in public repos schedules are disabled after 60 days without repository activity. ❓ Whether the Action's own commits count as activity.

## 4. Custom fonts

GitHub's raw server sends committed SVGs with `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; sandbox` ✅. It has no `font-src`, so embedded fonts might have been blocked. Tested locally through `<img>`, with and without that header:

| Method | Chrome / Edge | Firefox / Safari | Size for a short phrase |
|---|---|---|---|
| `@import` from Google Fonts | 🚫 fallback font | ❓ | n/a |
| Embedded font, only the letters used | ✅ both ways | ❓ | 7.7 KB |
| Text converted to shapes (paths) | ✅ both ways | 🟡 no font involved, so should be safe | 7.9 KB |

Embedding all of printable ASCII took 20.7 KB of font data before base64.

**Recommendation:** shapes for short display text (names, headings), system fonts for small text. Shapes can't be changed by simple text replacement, so live numbers should use system fonts. Fonts must be openly licensed, with the licence kept alongside.

## 5. `foreignObject`

Works in Chrome/Edge and in lab test T5. 🟡 [WebKit bug 23113](https://bugs.webkit.org/show_bug.cgi?id=23113) and an [Apple forum report](https://discussions.apple.com/thread/254680843) concern Safari misrendering its content (seen in search summaries, not read in full).

**Recommendation:** build components from native SVG (`rect`, `path`, `text`, gradients, filters). They cover gradients, rounded corners and shadows. The cost is that SVG text doesn't wrap, so ProofMD must measure text and break lines itself.

## 6. Proposed output

```text
<username>/<username>/
├── README.md
└── assets/
    ├── hero-light.svg
    ├── hero-dark.svg
    └── project-<name>-light.svg / -dark.svg
```

Division of work:
- **Agent:** decides the concept, composition, palette and motion for this developer, and writes the SVG. Reference files teach principles and constraints, with examples, rather than fill-in templates.
- **Python scripts:** the exact parts. Measure text, convert text to shapes, and validate (well-formed XML, no scripts or external URLs, size limit, light and dark pair present, alt text present).
- **Render check:** screenshot the SVGs so the agent can see and critique its own work.

Project names, links and key claims should also be real Markdown text. Text inside an image can't be selected or searched, and screen readers only get the `alt` text.

## 7. Open
- Everything on iPhone/Safari and in the GitHub app. (T16–T18 passed on github.com, 2026-12-02.)
- Windows Application Control blocked fontTools' compiled DLL on the dev machine; the pure-Python build worked. User-facing scripts should need as few compiled dependencies as possible.
- How to render screenshots without making users install a lot.
