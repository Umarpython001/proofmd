<!-- ProofMD rendering lab. Push the proofmd repo, then open tests/rendering-lab/will-it-render.md on GitHub.
     Check it in: desktop light, desktop dark, mobile browser, GitHub app.
     Record results in docs/research/01-github-rendering.md §8. -->

# ProofMD Rendering Lab

Each test says what **should** happen if the feature works. Write down what actually happens.

---

## T1 — `<picture>` light/dark switching (expected: ✅)
Switch the GitHub theme. The text should say which version is showing.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="picture element test" src="assets/banner-light.svg">
</picture>

## T2 — CSS animation inside SVG (expected: ❓)
<img src="assets/anim-css.svg" alt="css animation test">

## T3 — SMIL animation inside SVG (expected: ❓)
<img src="assets/anim-smil.svg" alt="smil animation test">

## T4 — Fonts inside SVG
External Google Font via `@import`. If it shows **cursive Pacifico**, imports work. If it shows **monospace**, they're blocked (expected).

<img src="assets/font-import.svg" alt="font import test">

System font (Georgia italic, expected ✅):

<img src="assets/font-system.svg" alt="system font test">

## T5 — `foreignObject` (HTML+CSS inside SVG) (expected: ❓)
<img src="assets/foreignobject.svg" alt="foreignObject test">

## T6 — `prefers-color-scheme` inside a single SVG (expected: ❓ follows OS, not GitHub theme)
Set the GitHub theme to the **opposite** of your OS theme and compare.

<img src="assets/theme-internal.svg" alt="in-svg theme test">

## T7 — Stripped attributes (expected: all stripped)
<p style="color:red; font-size:40px">T7a: if this is RED and HUGE, style works</p>
<p class="color-fg-danger">T7b: if this is red, class works</p>
<table><tr><td bgcolor="#ff0000">T7c: if this cell is red, bgcolor works</td></tr></table>
<font color="red">T7d: if red, &lt;font&gt; works</font>

## T8 — Alignment and sizing
<h3 align="center">T8a: centred h3</h3>
<p align="center">T8b: centred paragraph</p>
<div align="right">T8c: right-aligned div</div>

<img align="right" width="120" src="assets/font-system.svg" alt="float test" hspace="10">

**T8d — float:** this paragraph should wrap around the image on the right. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.

<br clear="right">

<img width="50%" src="assets/banner-light.svg" alt="percent width test"> ← **T8e:** 50% width

## T9 — Side-by-side images (check at mobile width)
<p align="center">
  <img width="32%" src="assets/banner-light.svg" alt="a">
  <img width="32%" src="assets/banner-light.svg" alt="b">
  <img width="32%" src="assets/banner-light.svg" alt="c">
</p>

## T10 — HTML table layout (borders?)
<table border="0">
  <tr>
    <td width="50%" valign="top"><b>T10 left column</b><br>Can we hide the borders with border="0"? (expected: no)</td>
    <td width="50%" valign="top"><b>T10 right column</b><br>Check how this collapses on mobile.</td>
  </tr>
</table>

## T11 — Anchors
<a id="custom-anchor"></a><a name="named-anchor"></a>
[Jump to #custom-anchor](#custom-anchor) · [Jump to #named-anchor](#named-anchor)
→ Inspect the element. Are the ids prefixed with `user-content-`?

## T12 — Native GitHub features
> [!TIP]
> T12a: an alert should render with a coloured icon.

<details>
<summary><b>T12b: collapsible section (click me)</b></summary>

Hidden content with **Markdown** inside.

</details>

T12c: footnote reference[^1] · <kbd>Ctrl</kbd> + <kbd>K</kbd> · H<sub>2</sub>O · x<sup>2</sup> · <ins>underline</ins> · ~~strike~~ · :rocket:

[^1]: Footnote text.

T12d: line break test — line one
line two (should be on the SAME line as "line one", because a single newline doesn't break)

## T13 — Mermaid (version check + styling)
```mermaid
info
```

```mermaid
flowchart LR
  A[Repo data] --> B[Evidence] --> C[Design] --> D[README]
```

## T14 — Inline `<svg>` directly in Markdown (expected: stripped)
<svg width="100" height="40"><rect width="100" height="40" fill="red"/></svg>
If you see a red rectangle above, inline SVG works.

## T15 — Hidden comment (expected: invisible)
<!-- proofmd:evidence repo=example/test claim="built X" -->
Nothing should be visible between this line and the end.

## T16 — Custom font embedded inside the SVG (expected: Pacifico handwriting)
<img src="assets/font-embedded.svg" alt="embedded font test">

## T17 — Custom font converted to shapes (expected: Pacifico handwriting everywhere)
<img src="assets/font-outlined.svg" alt="outlined text test">

## T18 — JavaScript + API call inside an SVG (expected: "Script did NOT run")
<img src="assets/script-api.svg" alt="script and API test">
