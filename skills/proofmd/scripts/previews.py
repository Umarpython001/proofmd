"""Draw the combo previews the owner picks from, from one small JSON spec.

Usage (from the owner's working folder):
    python <skill folder>/scripts/previews.py .proofmd/previews/spec.json

You write only each combo's first-viewport sketch (an SVG fragment); the script draws the
rest of the page as labelled module blocks at their relative heights, writes
.proofmd/previews/combo-<n>.svg and an index.html that shows them side by side.

spec.json:
{
  "owner": "Sebastián",
  "combos": [
    {
      "n": 1,                                   # or "pick" / "standard"
      "direction": "Enamel street sign",
      "skeleton": "K3 Start here, then the catalog",
      "palette": {"bg": "#ffffff", "ink": "#14213d", "accent": "#009485"},
      "header": "<rect .../><text ...>Sebastián</text>",   # drawn in a 960 x header_height box
      "header_height": 300,
      "modules": [["Start here: FastAPI, Typer, SQLModel", 260, 3], ["Projects: web, CLI, data", 420, 1]],
      "risk": "one line"
    }
  ]
}
Each module is [label with the owner's real content, real height in px at 960 wide, columns].
Standard library only.
"""

import html
import json
import sys
from pathlib import Path

W = 960
SCALE = 0.42
FONT = "Helvetica, Arial, sans-serif"


def esc(s):
    return html.escape(str(s), quote=True)


def build(combo, out):
    p = combo.get("palette", {})
    bg, ink, accent = p.get("bg", "#ffffff"), p.get("ink", "#111111"), p.get("accent", "#888888")
    hh = int(combo.get("header_height", 300))
    y = hh + 18
    blocks = []
    for label, height, cols in combo.get("modules", []):
        h = max(26, float(height) * SCALE)
        cols = max(1, int(cols))
        gap = 10
        cw = (W - 40 - gap * (cols - 1)) / cols
        for c in range(cols):
            x = 20 + c * (cw + gap)
            blocks.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{h:.1f}" fill="{bg}" '
                          f'stroke="{accent}" stroke-width="1.5" rx="3"/>')
        blocks.append(f'<text x="30" y="{y + 19:.1f}" font-size="15" font-weight="700" fill="{ink}" '
                      f'font-family="{FONT}">{esc(label)}</text>')
        y += h + 10
    total = int(y + 12)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {total}" width="{W}" height="{total}">'
           f'<rect width="{W}" height="{total}" fill="#ffffff"/>'
           f'<svg x="0" y="0" width="{W}" height="{hh}" viewBox="0 0 {W} {hh}" overflow="hidden">{combo.get("header", "")}</svg>'
           f'<line x1="0" y1="{hh + 8}" x2="{W}" y2="{hh + 8}" stroke="#999" stroke-dasharray="5 5"/>'
           + "".join(blocks) + "</svg>")
    name = f"combo-{combo['n']}.svg"
    (out / name).write_text(svg, encoding="utf-8")
    return name


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python scripts/previews.py .proofmd/previews/spec.json")
    spec_path = Path(sys.argv[1])
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out = spec_path.parent
    cards = []
    for combo in spec["combos"]:
        name = build(combo, out)
        label = {"pick": "ProofMD's pick", "standard": "Standard option"}.get(str(combo["n"]), f"Combo {combo['n']}")
        cards.append(f'<figure><figcaption><b>{esc(label)}</b>: {esc(combo.get("direction", ""))} + '
                     f'{esc(combo.get("skeleton", ""))}<br><small>Risk: {esc(combo.get("risk", ""))}</small></figcaption>'
                     f'<img src="{name}" alt="{esc(label)}"></figure>')
    owner = esc(spec.get("owner", ""))
    (out / "index.html").write_text(
        f"<!doctype html><meta charset=utf-8><title>{owner}: pick a combo</title>"
        "<style>body{font-family:system-ui,sans-serif;background:#f3f3f3;margin:24px}"
        "main{display:grid;grid-template-columns:repeat(auto-fill,minmax(440px,1fr));gap:24px}"
        "figure{margin:0;background:#fff;padding:12px;border:1px solid #ddd}figcaption{margin-bottom:8px}"
        "img{width:100%;height:auto;display:block}</style>"
        f"<h1>{owner}: pick a combo</h1><p>Top of each: the first viewport at full size. Below the dashed line: "
        "the rest of the page, scaled down. Reply with a number, or mix one combo's look with another's layout.</p>"
        f"<main>{''.join(cards)}</main>", encoding="utf-8")
    print(f"{len(cards)} preview(s) + index.html in {out.resolve()}")
    print(f"Give the owner: {(out / 'index.html').resolve()}")


if __name__ == "__main__":
    main()
