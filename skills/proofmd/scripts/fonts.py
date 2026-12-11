"""Use the skill's bundled fonts in SVGs. Standard library only: no fonttools needed.

The pack is in <skill folder>/fonts/: 24 weights of 14 SIL Open Font License families, already
cut to Latin (Latin-1, Latin Extended-A, common punctuation, ₦, Yoruba letters). Each font is a
.woff (about 15-35 KB) plus a .json of character widths and glyph outlines.

From the command line:
    python <skill folder>/scripts/fonts.py list                      # every font and its voice
    python <skill folder>/scripts/fonts.py check <id> "Text to draw"  # characters the font lacks

From an SVG builder script:
    import sys; sys.path.insert(0, "<skill folder>/scripts")
    from fonts import Font, style_block

    head = Font("bigshoulders-800")
    body = Font("archivo-400")
    size = head.fit("UMAR", 400)                  # font size that makes the text 400 units wide
    w = body.width("Full-stack, backend first", 28)
    svg_text = body.text("Full-stack", x=40, y=120, size=28, fill="#111")   # <text> using the embedded font
    svg_path = head.path("UMAR", x=40, y=100, size=size, fill="#111")      # the text as outlines: no font file needed
    style = style_block([body])                   # @font-face rules for the fonts you used as <text>, plus credits

Use path() for names and big headings (crisp everywhere, no font embedded), and text() with the
embedded font for smaller lines. Embed only fonts that appear as <text> in that file: style_block
takes exactly those. Widths ignore kerning, so leave a little slack when fitting.
"""

import base64
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

PACK = Path(__file__).resolve().parent.parent / "fonts"


class Font:
    def __init__(self, font_id):
        meta = PACK / f"{font_id}.json"
        if not meta.exists():
            sys.exit(f"No font '{font_id}' in {PACK}. Run 'fonts.py list' to see the ids.")
        self.id = font_id
        self.meta = json.loads(meta.read_text(encoding="utf-8"))
        self.upm = self.meta["upm"]
        self.adv = self.meta["advances"]
        self.paths = self.meta["paths"]
        self.family = "F_" + font_id.replace("-", "_")

    # --- measuring ---
    def missing(self, text):
        return sorted({c for c in text if c not in self.adv and c not in "\n"})

    def width(self, text, size, letter_spacing=0):
        space = self.adv.get(" ", self.upm // 4)
        units = sum(self.adv.get(c, space) for c in text)
        return units * size / self.upm + letter_spacing * max(0, len(text) - 1)

    def fit(self, text, width, letter_spacing=0):
        """Font size that makes `text` exactly `width` units wide."""
        base = self.width(text, 1)
        return (width - letter_spacing * max(0, len(text) - 1)) / base if base else 0

    # --- drawing ---
    def text(self, s, x, y, size, fill, anchor="start", letter_spacing=0, extra=""):
        ls = f' letter-spacing="{letter_spacing}"' if letter_spacing else ""
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        return (f'<text x="{x:g}" y="{y:g}" font-family="{self.family}" font-size="{size:g}" fill="{fill}"{a}{ls}'
                f'{extra}>{html.escape(s, quote=False)}</text>')

    def path(self, s, x, y, size, fill, anchor="start", letter_spacing=0, extra=""):
        """Text as outlines (baseline at y). If any character has no outline, the whole line comes
        back as <text> instead, so no letter is ever dropped: then include this font in style_block()."""
        lacking = sorted({c for c in s if c != " " and c not in self.paths})
        if lacking:
            sys.stderr.write(f"fonts.py: {self.id} has no outline for {''.join(lacking)!r}; returned <text> "
                             "instead, so include this font in style_block().\n")
            return self.text(s, x, y, size, fill, anchor, letter_spacing, extra)
        w = self.width(s, size, letter_spacing)
        x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
        k = size / self.upm
        parts, cursor, prev = [], x0, None
        for c in unicodedata.normalize("NFC", s):
            d = self.paths.get(c)
            if d and unicodedata.combining(c) and prev:
                # a tone or accent mark: centre it over the letter before it, don't advance
                lo, hi = self._xrange(c)
                mx = prev[0] + prev[1] / 2 - (lo + hi) / 2 * k
                parts.append(f'<path transform="translate({mx:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" d="{d}"/>')
                continue
            if d:
                parts.append(f'<path transform="translate({cursor:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" d="{d}"/>')
            step = self.adv.get(c, self.upm // 4) * k
            prev = (cursor, step)
            cursor += step + letter_spacing
        return f'<g fill="{fill}"{extra}>' + "".join(parts) + "</g>"

    def _xrange(self, c):
        nums = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", self.paths.get(c, ""))]
        xs = nums[0::2] or [0]
        return min(xs), max(xs)

    # --- embedding ---
    def face(self):
        data = base64.b64encode((PACK / f"{self.id}.woff").read_bytes()).decode()
        return f"@font-face{{font-family:{self.family};src:url(data:font/woff;base64,{data}) format('woff')}}"


def style_block(fonts, extra_css=""):
    """<style> with @font-face for each font used as <text>, plus the licence credit comment."""
    fonts = list({f.id: f for f in fonts}.values())
    names = sorted({f.meta["family"] for f in fonts})
    credit = f"<!-- Fonts: {', '.join(names)}. SIL Open Font License 1.1, https://openfontlicense.org -->\n" if names else ""
    faces = "\n".join(f.face() for f in fonts)
    if not faces and not extra_css:
        return credit
    return f"{credit}<style>\n{faces}\n{extra_css}</style>\n"


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("list", "check"):
        sys.exit('Usage: fonts.py list | fonts.py check <id> "text"')
    if sys.argv[1] == "list":
        for meta_path in sorted(PACK.glob("*.json")):
            m = json.loads(meta_path.read_text(encoding="utf-8"))
            extra = [label for label, chars in (("Yoruba", "ẸỌṢ"), ("Latin Ext-A", "ŁŚĞ"), ("₦", "₦"))
                     if all(c in m["advances"] for c in chars)]
            print(f"{m['id']:22} {m['family']:18} {m['weight']:>4}  {m['voice']}"
                  + (f"  [also: {', '.join(extra)}]" if extra else ""))
        return
    font = Font(sys.argv[2])
    gaps = font.missing(sys.argv[3] if len(sys.argv) > 3 else "")
    print("all characters covered" if not gaps else f"missing: {''.join(gaps)}")


if __name__ == "__main__":
    main()
