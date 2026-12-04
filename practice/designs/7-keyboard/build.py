"""Keyboard: every project is a key you can press. Run: python build.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svgkit import Font, save, svg

FIRST, LAST = "UMAR", "Olowonyo"
LINE = "Backend engineer. Always building something."
KEYS = [  # file name, project, what it is, cap
    ("bringideas", "BringIdeas", "Building now", "hot"),
    ("proofmd", "ProofMD", "Building now", "hot"),
    ("flask-connect", "Flask Connect", "Real-time chat", "pale"),
    ("finix", "Finix", "Escrow marketplace", "pale"),
    ("ade-footwear", "ADE Footwear", "Online shop", "pale"),
    ("url-shortener", "URL shortener", "Short links", "pale"),
]
NEXT = ["AI engineering", "Next key to fit"]
THEMES = {  # caps are: top, side, letters. At night the letters light up.
    "light": dict(bg="#ff7438", ink="#3a1204", pale=("#fff6ee", "#e3c9b8", "#3a1204"), hot=("#17324d", "#0a1c2e", "#ffffff"), plate="#17324d", slot="#0a1c2e", stem="#ff7438", words="#ffffff"),
    "dark": dict(bg="#0b4f63", ink="#d9f7ff", pale=("#1b3542", "#0c1f29", "#8df0ff"), hot=("#ff7438", "#b8431a", "#2b0d02"), plate="#1b3542", slot="#0c1f29", stem="#ff7438", words="#8df0ff"),
}
display = Font("Nunito.ttf", FIRST + LAST + NEXT[0] + "".join(k[1] for k in KEYS), {"wght": 900})
plain = Font("Nunito.ttf", LINE + NEXT[1] + "".join(k[2] for k in KEYS), {"wght": 800})


def cap(x, y, w, h, colours, r=24):
    """A keycap from above: the sides show around a smaller top."""
    top, side, _ = colours
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{side}"/>'
            f'<rect x="{x + 13}" y="{y + 7}" width="{w - 26}" height="{h - 31}" rx="{r - 6}" fill="{top}"/>')


for theme, c in THEMES.items():
    keys = ""
    for i, letter in enumerate(FIRST):
        x, colours = 44 + i * 220, c["hot"] if i == 0 else c["pale"]
        keys += f'<g class="k" style="animation-delay:{.3 + i * .22:.2f}s">{cap(x, 42, 212, 204, colours, 28)}<text class="d" x="{x + 38}" y="154" font-size="112" fill="{colours[2]}">{letter}</text></g>'
    keys += f'<g class="k" style="animation-delay:1.3s">{cap(44, 256, 872, 150, c["pale"], 28)}<text class="d" x="480" y="353" text-anchor="middle" font-size="92" fill="{c["pale"][2]}">{LAST}</text></g>'
    move = "<style>@media (prefers-reduced-motion:no-preference){.k{animation:press .3s ease-in-out}}@keyframes press{50%{transform:translateY(9px)}}</style>"
    hero = f'{move}<rect width="960" height="486" rx="20" fill="{c["bg"]}"/>{keys}<text x="480" y="453" text-anchor="middle" font-size="33" fill="{c["ink"]}">{LINE}</text>'
    save(__file__, f"hero-{theme}.svg", svg(960, 486, f"Umar {LAST}. {LINE}", "Keyboard keys that spell Umar Olowonyo.", hero, display, plain, "Nunito"))

    for name, title, line, kind in KEYS:
        k = c[kind]
        body = cap(0, 0, 470, 168, k) + f'<text class="d" x="40" y="76" font-size="{min(52, display.fit(title, 385)):.1f}" fill="{k[2]}">{title}</text><text x="41" y="119" font-size="32" fill="{k[2]}">{line}</text>'
        save(__file__, f"key-{name}-{theme}.svg", svg(470, 168, title, line, body, display, plain, "Nunito"))

    # The missing key: an empty socket with the switch showing.
    switch = (f'<rect x="778" y="28" width="112" height="112" rx="12" fill="{c["slot"]}"/><rect x="796" y="46" width="76" height="76" rx="10" fill="{c["plate"]}"/>'
              f'<path d="M834 62v44M812 84h44" stroke="{c["stem"]}" stroke-width="16"/>')
    body = (f'<rect width="960" height="168" rx="24" fill="{c["plate"]}"/><rect x="14" y="14" width="932" height="140" rx="16" fill="none" stroke="{c["stem"]}" stroke-width="4" stroke-dasharray="1 13" stroke-linecap="round"/>{switch}'
            f'<text class="d" x="46" y="80" font-size="54" fill="{c["words"]}">{NEXT[0]}</text><text x="47" y="122" font-size="32" fill="{c["words"]}">{NEXT[1]}</text>')
    save(__file__, f"key-next-{theme}.svg", svg(960, 168, NEXT[0], NEXT[1], body, display, plain, "Nunito"))
