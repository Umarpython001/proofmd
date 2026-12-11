"""Check a generated profile README for things that break or vanish on GitHub.

Usage:
    python <skill folder>/scripts/lint.py README.md [--full]

check.py runs these checks too, plus the ones that need the ledger. Run check.py.
Hosted-image warnings are grouped per host; --full lists each one.

Checks:
  - HTML that GitHub strips (script, style, iframe, form, ...) and attributes
    that have no effect (style, class).
  - Images without alt text.
  - Hosted images other than shields.io (a warning: allowed when the owner asked
    for them, but they depend on someone else's server).
  - Local image paths that don't exist.
  - Local SVGs shown without a light/dark <picture> pair.
  - <picture> blocks missing a dark <source> or an <img> fallback.
  - shields.io badges that aren't wrapped in a link.
  - Inside each local SVG: scripts, event handlers, external resources,
    and foreignObject (unreliable: github-rendering.md says avoid it).

Exit code 1 if any error was found, 0 otherwise. Warnings don't fail.
Standard library only.
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

STRIPPED_TAGS = {"script", "style", "iframe", "form", "object", "embed", "link", "meta",
                 "frame", "frameset", "applet", "base", "noscript"}
NO_EFFECT_ATTRS = {"style", "class"}
ALLOWED_REMOTE_IMAGE_HOSTS = ("img.shields.io",)
MD_IMAGE = re.compile(r"!\[([^\]]*)\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
MD_LINKED_IMAGE = re.compile(r"\[!\[[^\]]*\]\([^)]*\)\]\([^)]*\)")


class Report:
    def __init__(self):
        self.items = []

    def error(self, line, msg):
        self.items.append(("ERROR", line, msg))

    def warn(self, line, msg):
        self.items.append(("WARN", line, msg))

    @property
    def errors(self):
        return sum(1 for kind, _, _ in self.items if kind == "ERROR")


class ReadmeHTML(HTMLParser):
    """Walks the HTML inside the README, tracking <picture> and <a> nesting."""

    def __init__(self, report, line_offset=0):
        super().__init__(convert_charrefs=True)
        self.report = report
        self.offset = line_offset
        self.pictures = []      # each: {"line", "dark_source", "img", "srcs"}
        self.in_picture = None
        self.link_depth = 0
        self.images = []        # (line, src, alt, in_picture, in_link)

    def line(self):
        return self.getpos()[0] + self.offset

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in STRIPPED_TAGS:
            self.report.error(self.line(), f"<{tag}> is removed by GitHub")
        for name in NO_EFFECT_ATTRS & a.keys():
            self.report.warn(self.line(), f'{name}="..." on <{tag}> has no effect on GitHub')
        for name in a:
            if name.startswith("on"):
                self.report.error(self.line(), f"event handler {name} on <{tag}> is removed by GitHub")
        if tag == "a":
            self.link_depth += 1
        elif tag == "picture":
            self.in_picture = {"line": self.line(), "dark_source": False, "img": False, "srcs": []}
        elif tag == "source" and self.in_picture is not None:
            media = (a.get("media") or "").replace(" ", "")
            src = a.get("srcset") or ""
            if "prefers-color-scheme:dark" in media:
                self.in_picture["dark_source"] = True
            if src:
                self.in_picture["srcs"].append(src.split()[0])
        elif tag == "img":
            src = a.get("src") or ""
            alt = a.get("alt")
            if self.in_picture is not None:
                self.in_picture["img"] = True
                self.in_picture["srcs"].append(src)
            self.images.append((self.line(), src, alt, self.in_picture is not None, self.link_depth > 0))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == "a":
            self.link_depth = max(0, self.link_depth - 1)
        elif tag == "picture" and self.in_picture is not None:
            self.pictures.append(self.in_picture)
            self.in_picture = None


def is_remote(src):
    return src.startswith(("http://", "https://", "//"))


def host_of(src):
    return re.sub(r"^(https?:)?//", "", src).split("/")[0].lower()


def check_svg(path, report, shown_as):
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return
    where = f"{shown_as}"
    if re.search(r"<script\b", text, re.I):
        report.error(0, f"{where}: contains <script>; GitHub won't run it and it may be blocked")
    if re.search(r"\son[a-z]+\s*=", text, re.I):
        report.error(0, f"{where}: contains an event handler (onclick, onload, ...)")
    for m in re.finditer(r"(?:xlink:)?href\s*=\s*[\"'](https?:[^\"']+)", text, re.I):
        report.error(0, f"{where}: loads or links to {m.group(1)}; external resources don't load in a README image")
    for m in re.finditer(r"url\(\s*[\"']?(https?:[^)\"']+)", text, re.I):
        report.error(0, f"{where}: CSS url() loads {m.group(1)}; external resources don't load")
    if re.search(r"@import", text, re.I):
        report.error(0, f"{where}: @import won't load inside a README image")
    if re.search(r"<foreignObject\b", text, re.I):
        report.warn(0, f"{where}: uses <foreignObject>; it renders in Chrome but has Safari bugs: use native SVG instead")
    if not re.search(r"viewBox\s*=", text):
        report.warn(0, f"{where}: has no viewBox, so it may not scale on narrow screens")


def lint(readme):
    """Run every check on one README. Returns a Report."""
    base = readme.resolve().parent
    text = readme.read_text(encoding="utf-8", errors="replace")
    report = Report()

    # Skip fenced code blocks: examples inside them aren't rendered as HTML.
    lines = text.splitlines()
    visible = []
    in_fence = False
    for ln in lines:
        if ln.strip().startswith(("```", "~~~")):
            in_fence = not in_fence
            visible.append("")
            continue
        visible.append("" if in_fence else ln)

    parser = ReadmeHTML(report)
    parser.feed("\n".join(visible))
    parser.close()
    if parser.in_picture is not None:
        report.error(parser.in_picture["line"], "<picture> is never closed")

    images = list(parser.images)
    for i, ln in enumerate(visible, start=1):
        for m in MD_IMAGE.finditer(ln):
            alt, src = m.group(1), m.group(2)
            linked = bool(MD_LINKED_IMAGE.search(ln))
            images.append((i, src, alt, False, linked))

    local_in_pictures = set()
    for pic in parser.pictures:
        if not pic["dark_source"]:
            report.error(pic["line"], "<picture> has no <source media=\"(prefers-color-scheme: dark)\">")
        if not pic["img"]:
            report.error(pic["line"], "<picture> has no <img> fallback")
        local_in_pictures.update(s for s in pic["srcs"] if s and not is_remote(s))
        for s in pic["srcs"]:
            if s and not is_remote(s) and not (base / s).exists():
                report.error(pic["line"], f"image not found: {s}")

    checked_svgs = set()
    for line, src, alt, in_picture, in_link in images:
        if not src:
            report.error(line, "image with no src")
            continue
        if not alt or not alt.strip():
            report.error(line, f"image has no alt text: {src}")
        if is_remote(src):
            host = host_of(src)
            if host not in ALLOWED_REMOTE_IMAGE_HOSTS:
                report.warn(line, f"hosted image from {host}: keep it only if the owner asked for it, "
                                  "and tell them it depends on that server")
            elif not in_link:
                report.warn(line, "shields.io badge isn't wrapped in a link, so it can't be clicked")
            continue
        path = base / src
        if not path.exists():
            report.error(line, f"image not found: {src}")
            continue
        if src.lower().endswith(".svg"):
            if not in_picture:
                report.error(line, f"{src} isn't in a light/dark <picture> pair")
    for src in {s for _, s, _, _, _ in images if s and not is_remote(s)} | local_in_pictures:
        path = base / src
        if src.lower().endswith(".svg") and path.exists() and path not in checked_svgs:
            checked_svgs.add(path)
            check_svg(path, report, src)
    return report


def print_report(report, label, full=False):
    """Print findings. Hosted-image warnings are grouped per host unless full=True."""
    hosted = {}
    for kind, line, msg in sorted(report.items, key=lambda item: (item[1], item[0])):
        m = re.match(r"hosted image from (\S+):", msg)
        if m and not full:
            hosted.setdefault(m.group(1), []).append(line)
            continue
        where = f"line {line}" if line else "file"
        print(f"{kind:5}  {where:>9}  {msg}")
    for host, lines in hosted.items():
        print(f"WARN   {'hosted':>9}  {len(lines)} image(s) from {host} (lines {', '.join(map(str, lines[:6]))}"
              f"{'…' if len(lines) > 6 else ''}): keep only if the owner asked; tell them it depends on that server")
    warns = len(report.items) - report.errors
    print(f"\n{report.errors} error(s), {warns} warning(s) in {label}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit("Usage: python scripts/lint.py README.md [--full]")
    readme = Path(args[0])
    if not readme.exists():
        sys.exit(f"No file at {readme}")
    report = lint(readme)
    print_report(report, readme, full="--full" in sys.argv)
    sys.exit(1 if report.errors else 0)


if __name__ == "__main__":
    main()