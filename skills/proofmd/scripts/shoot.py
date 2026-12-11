"""Screenshot SVGs (and optionally the whole README) so you can look at what you built.

Usage (from the owner's working folder):
    python <skill folder>/scripts/shoot.py assets/                 # every SVG, on its theme's background
    python <skill folder>/scripts/shoot.py assets/hero-light.svg   # one file
    python <skill folder>/scripts/shoot.py --page README.md        # the page, light + dark, desktop + phone

Writes PNGs to .proofmd/shots/ and prints their paths: open them to look.
Each SVG is shot at its viewBox size on the background GitHub uses for its theme
(#ffffff for *-light.svg, #0d1117 for *-dark.svg), so edges that vanish show up.
--page renders the README through GitHub's Markdown API when it can (so stripped HTML
disappears as on GitHub) and falls back to a rough local render offline.

Needs a Chromium-family browser: Edge, Chrome or Chromium. Set PROOFMD_BROWSER to its
path if it isn't found. Works offline for SVGs. Standard library only.
"""

import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

CANDIDATES = [
    os.environ.get("PROOFMD_BROWSER", ""),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]
NAMES = ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "microsoft-edge", "msedge", "chrome"]
BG = {"light": "#ffffff", "dark": "#0d1117"}


def find_browser():
    for c in CANDIDATES:
        if c and Path(c).exists():
            return c
    for n in NAMES:
        p = shutil.which(n)
        if p:
            return p
    return None


def shoot(browser, html_path, png, width, height):
    args = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-sandbox",
            "--no-first-run", "--disable-extensions", "--disable-dev-shm-usage", "--no-default-browser-check",
            f"--window-size={int(width)},{int(height)}", f"--screenshot={png}", html_path.resolve().as_uri()]
    try:
        subprocess.run(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
    except subprocess.TimeoutExpired:
        pass  # some builds keep running after writing the file; the file is what counts
    return png.exists()


def viewbox(svg_path):
    text = svg_path.read_text(encoding="utf-8", errors="replace")[:2000]
    m = re.search(r'viewBox\s*=\s*"[\d.\s-]+?\s([\d.]+)\s+([\d.]+)"', text)
    if m:
        return float(m.group(1)), float(m.group(2))
    w, h = re.search(r'width="([\d.]+)', text), re.search(r'height="([\d.]+)', text)
    return (float(w.group(1)) if w else 960), (float(h.group(1)) if h else 400)


def shoot_svgs(browser, paths, out, tmp):
    done = []
    for svg in paths:
        w, h = viewbox(svg)
        scale = min(1.0, 960 / w)
        w, h = w * scale, h * scale
        theme = "dark" if "-dark" in svg.stem else "light"
        page = tmp / f"{svg.stem}.html"
        page.write_text(f'<!doctype html><body style="margin:0;background:{BG[theme]}">'
                        f'<img src="{svg.resolve().as_uri()}" width="{w:.0f}" height="{h:.0f}" style="display:block"></body>',
                        encoding="utf-8")
        png = out / f"{svg.stem}.png"
        if png.exists():
            png.unlink()
        if shoot(browser, page, png, w, h):
            done.append(png)
        else:
            print(f"Couldn't shoot {svg}")
    return done


def render_markdown(text):
    try:
        req = urllib.request.Request("https://api.github.com/markdown", json.dumps({"text": text, "mode": "gfm"}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "proofmd-shoot"})
        return urllib.request.urlopen(req, timeout=20).read().decode(), True
    except Exception:  # offline: rough local render, raw HTML passes through
        body = []
        for line in text.splitlines():
            m = re.match(r"(#{1,6})\s+(.*)", line)
            if m:
                body.append(f"<h{len(m.group(1))}>{html.escape(m.group(2))}</h{len(m.group(1))}>")
            elif line.strip().startswith("<"):
                body.append(line)
            elif line.strip():
                line = re.sub(r"\[!\[([^\]]*)\]\(([^)]+)\)\]\(([^)]+)\)", r'<a href="\3"><img alt="\1" src="\2"></a>', line)
                line = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img alt="\1" src="\2">', line)
                line = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', line)
                line = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", line)
                body.append(f"<p>{line}</p>")
        return "\n".join(body), False


def shoot_page(browser, readme, out, tmp, height):
    body, via_github = render_markdown(readme.read_text(encoding="utf-8"))
    base = readme.resolve().parent.as_uri() + "/"
    done = []
    for theme in ("light", "dark"):
        b = body if theme == "dark" else re.sub(r"<source[^>]*>", "", body)
        b = b.replace("(prefers-color-scheme: dark)", "all") if theme == "dark" else b
        fg = "#1f2328" if theme == "light" else "#e6edf3"
        link = "#0969da" if theme == "light" else "#4493f8"
        page = tmp / f"page-{theme}.html"
        page.write_text(f'<!doctype html><base href="{base}"><body style="margin:0;padding:24px 32px;'
                        f'background:{BG[theme]};color:{fg};font:16px/1.5 -apple-system,Segoe UI,Arial,sans-serif">'
                        f'<style>a{{color:{link}}}</style>'
                        f'<article style="max-width:846px">{b}</article></body>', encoding="utf-8")
        for label, width in (("desktop", 910), ("phone", 375)):
            png = out / f"page-{theme}-{label}.png"
            if png.exists():
                png.unlink()
            if shoot(browser, page, png, width, height):
                done.append(png)
    if not via_github:
        print("Offline: page rendered locally, so HTML GitHub strips is still shown. Re-run online to be sure.")
    return done


def gallery(svgs, readme, out):
    """No browser: one HTML page showing every SVG on both GitHub backgrounds, to open by hand."""
    rows = []
    for svg in svgs:
        uri = svg.resolve().as_uri()
        rows.append(f'<h3>{html.escape(svg.name)}</h3><div style="display:flex;gap:12px;flex-wrap:wrap">'
                    + "".join(f'<div style="background:{BG[t]};padding:12px;flex:1;min-width:300px">'
                              f'<img src="{uri}" style="width:100%"></div>' for t in ("light", "dark")) + "</div>")
    page = out / "gallery.html"
    page.write_text("<!doctype html><meta charset=utf-8><title>ProofMD shots</title><body style='font-family:system-ui;margin:24px'>"
                    "<p>Each SVG on GitHub's light (#ffffff) and dark (#0d1117) backgrounds. Check edges, contrast and text size.</p>"
                    + "".join(rows), encoding="utf-8")
    return page


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = Path(".proofmd") / "shots"
    out.mkdir(parents=True, exist_ok=True)
    browser = find_browser()
    if browser is None:
        target = Path(args[0]) if args and "--page" not in sys.argv else Path("assets")
        svgs = sorted(target.glob("*.svg")) if target.is_dir() else ([target] if target.suffix == ".svg" else [])
        page = gallery(svgs, None, out)
        print("No Chromium-family browser found (Edge, Chrome or Chromium; or set PROOFMD_BROWSER), so no PNGs.")
        print(f"Wrote {page.resolve()}: every SVG on both backgrounds.")
        print("If you have a browser tool, open it and look. Otherwise ask the owner to open it and say what looks wrong.")
        return
    tmp = Path(tempfile.mkdtemp(prefix="proofmd-shoot-"))
    shots = []
    if "--page" in sys.argv:
        if not args:
            sys.exit("Usage: shoot.py --page README.md [--height 3000]")
        height = int(sys.argv[sys.argv.index("--height") + 1]) if "--height" in sys.argv else 3000
        shots = shoot_page(browser, Path(args[0]), out, tmp, height)
    else:
        target = Path(args[0]) if args else Path("assets")
        paths = sorted(target.glob("*.svg")) if target.is_dir() else [target]
        if not paths:
            sys.exit(f"No SVGs in {target}")
        shots = shoot_svgs(browser, paths, out, tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    for p in shots:
        print(p.resolve())
    print(f"{len(shots)} screenshot(s) in {out.resolve()}")


if __name__ == "__main__":
    main()
