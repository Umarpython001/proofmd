"""Check a built README before the critique: lint, plus everything a script can catch.

Usage (from the owner's working folder):
    python <skill folder>/scripts/check.py README.md [--ledger .proofmd/evidence.json] [--online] [--full]

--online also fetches every hosted image (icons, badges, stats cards) and reports broken ones.

Runs lint.py's checks, then:
  - Truth: names and numbers in the README (text, image alt text, SVG text) that appear
    nowhere in the approved ledger's kept entries. Each one is a claim to trace or cut.
  - SVG text too small for a phone (below 12 px at 375 px wide), fonts embedded but never
    used, light/dark files whose text differs, animations without a reduced-motion guard
    or that never stop, files over 100 KB.
  - Badges: mixed styles, or logos on some badges and not others.
  - The same sentence repeated, and leftover placeholders (TODO, TBD).
  - Hosted images showing another user's data (their snake or stats) or from dead hosts.
  - Images from the owner's `output` branch (snake): the workflow that makes them must
    exist, name the file, have write permission and use valid expressions.

Exit code 1 if any error was found. Fix errors; judge warnings. Standard library only.
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lint import Report, lint, print_report  # noqa: E402

DEAD_HOSTS = {
    "github-readme-stats.vercel.app": "paused (HTTP 503): use github-stats-extended.vercel.app",
    "github-readme-streak-stats.herokuapp.com": "gone: use streak-stats.demolab.com",
}
EXPR_CONTEXTS = {"github", "env", "vars", "job", "jobs", "steps", "runner", "secrets", "strategy",
                 "matrix", "needs", "inputs", "true", "false", "null"}
# Words that are capitalised for grammar or layout, not because they name something.
COMMON = set("""a an and are as at be but by for from get has have he her his how i i'm i've if in into is it
its me my no not of on or our she so that the their them then there these they this those to up us was we
what when where which who why will with you your also about all any each every more most other some such
here now new next one two three see find email me hire hiring contact reach get touch built build building
end paper pencils down section rough work experience projects project about live site repo repos read more
q1 q2 q3 q4 q5 q6 does do did he she they build builds status where it what is in development jan feb mar apr may jun jul aug sep oct nov dec
january february march april june july august september october november december monday""".split())


def text_of_markdown(md):
    """Visible prose with line numbers: skips code fences, comments, headings-only lines and badge rows."""
    md = re.sub(r"<!--[\s\S]*?-->", lambda m: "\n" * m.group(0).count("\n"), md)
    out, fence = [], False
    for n, line in enumerate(md.splitlines(), start=1):
        if line.strip().startswith(("```", "~~~")):
            fence = not fence
            continue
        if fence:
            continue
        alts = re.findall(r"""alt\s*=\s*["']([^"']*)""", line) + re.findall(r"!\[([^\]]*)\]", line)
        prose = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", line)
        prose = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", prose)
        prose = re.sub(r"<[^>]+>", " ", prose)
        prose = re.sub(r"https?://\S+", " ", prose)
        prose = re.sub(r"[*_`>|]", " ", prose)
        out.append((n, " ".join(prose.split()), alts))
    return out


def svg_texts(path):
    try:
        s = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return "", []
    texts = [(m.group(1), re.sub(r"<[^>]+>", "", m.group(2))) for m in
             re.finditer(r"<text\b([^>]*)>([\s\S]*?)</text>", s)]
    return s, texts


def ledger_corpus(ledger):
    parts = []
    for e in ledger.get("entries", []):
        if e.get("status", "keep") == "dropped" or e.get("kind") == "inferred":
            continue
        parts.append(e.get("claim", ""))
        parts += [str(d) for d in e.get("details", [])]
        parts += [str(s) for s in e.get("sources", [])]
    parts += [str(d) for d in ledger.get("design_decisions", [])]
    return " ".join(parts).lower().replace("-", " ")


def check_truth(lines, svgs, corpus, report):
    missing = {}

    def scan(text, where):
        for sentence in re.split(r"(?<=[.!?:])\s+", text):
            words = re.findall(r"[A-Za-z][\w.+#'-]*[\w+#]|\d[\d,.]*\+?%?|[A-Za-z]", sentence)
            for i, w in enumerate(words):
                wl = w.lower().strip(".,;:!?'\"()").replace("-", " ")
                if wl in COMMON or len(wl) < 2:
                    continue
                is_number = wl[0].isdigit()
                named = any(c.isupper() for c in w[1:]) or (w[0].isupper() and i > 0) or is_number
                if not named:
                    continue
                if is_number and (len(wl.strip("+%")) < 2 or re.fullmatch(r"0\d", wl)):
                    continue  # small counters and row numbers
                if not wl or wl in COMMON:
                    continue
                if wl not in corpus and wl.rstrip("s") not in corpus:
                    missing.setdefault(w, where)

    for n, prose, alts in lines:
        if prose.startswith("#"):
            continue
        scan(prose, f"line {n}")
        for alt in alts:
            scan(alt, f"alt, line {n}")
    for name, texts in svgs.items():
        scan(" · ".join(t for _, t in texts), name)
    for word, where in list(missing.items())[:30]:
        report.warn(0, f"truth: '{word}' ({where}) isn't in any kept ledger entry: trace it, add it with the owner's ok, or cut it")
    if len(missing) > 30:
        report.warn(0, f"truth: {len(missing) - 30} more terms not in the ledger")


def check_svg_extra(path, src, text, texts, report):
    vb = re.search(r'viewBox\s*=\s*"[\d.\s-]+?\s([\d.]+)\s+([\d.]+)"', text)
    if vb:
        width = float(vb.group(1))
        floor = 12 * width / 375
        small = []
        for attrs, content in texts:
            fs = re.search(r'font-size\s*=\s*"([\d.]+)', attrs)
            if fs and float(fs.group(1)) < floor * 0.8 and len(content.strip()) > 2:  # skip glyphs and row numbers
                small.append((float(fs.group(1)), content.strip()))
        if small:
            small.sort()
            sample = ", ".join(f"'{c[:24]}' {s:g}" for s, c in small[:4])
            report.warn(0, f"{src}: {len(small)} text(s) under {floor * 0.8:.0f} units (≈ {floor:.0f} keeps 12 px on a phone): {sample}")
    for fam in re.findall(r"@font-face\s*\{[^}]*font-family\s*:\s*['\"]?([\w -]+)", text):
        uses = len(re.findall(r"font-family\s*[:=]\s*['\"]?[^;'\"]*\b" + re.escape(fam.strip()) + r"\b", text))
        if uses <= 1:  # only the @font-face itself
            report.warn(0, f"{src}: font '{fam.strip()}' is embedded but never used: remove it")
    kb = path.stat().st_size / 1024
    if kb > 100:
        report.warn(0, f"{src}: {kb:.0f} KB; aim for under 100 KB (subset fonts, fewer nodes)")
    if re.search(r"@keyframes|<animate", text):
        if "prefers-reduced-motion" not in text:
            report.warn(0, f"{src}: animated without @media (prefers-reduced-motion: no-preference)")
        if re.search(r"infinite|repeatCount\s*=\s*\"indefinite\"", text):
            report.warn(0, f"{src}: animation loops forever; play once and hold the last frame")


def check_pairs(svgs, report):
    for name, texts in svgs.items():
        if "-light." in name:
            other = name.replace("-light.", "-dark.")
            if other in svgs and [t for _, t in texts] != [t for _, t in svgs[other]]:
                report.warn(0, f"{name} and {other} have different text: keep the pair in sync")


def check_badges(md, report):
    badges = re.findall(r"img\.shields\.io/badge/[^)\s\"']+", md)
    if len(badges) < 2:
        return
    styles = {(re.search(r"style=([\w-]+)", b) or [None, "flat"])[1] for b in badges}
    if len(styles) > 1:
        report.warn(0, f"badges: mixed styles ({', '.join(sorted(styles))}); use one")
    with_logo = sum(1 for b in badges if "logo=" in b)
    if 0 < with_logo < len(badges):
        report.warn(0, f"badges: {with_logo} of {len(badges)} have a logo; give all or none one")


def check_repeats(lines, report):
    seen = {}
    for n, prose, _ in lines:
        for sentence in re.split(r"(?<=[.!?])\s+", prose):
            key = re.sub(r"\W+", " ", sentence.lower()).strip()
            if len(key.split()) >= 6:
                seen.setdefault(key, []).append(n)
    for key, where in seen.items():
        if len(where) > 1:
            report.warn(where[0], f"repeated on lines {', '.join(map(str, where))}: '{key[:60]}…'")
    for n, prose, _ in lines:
        if re.search(r"\b(TODO|TBD|FIXME|lorem ipsum)\b", prose, re.I):
            report.warn(n, f"placeholder left for the owner: {prose[:80]}")


def check_hosted(md, owner, report):
    for n, line in enumerate(md.splitlines(), start=1):
        for src in re.findall(r"""(?:src|srcset)\s*=\s*["']([^"'\s]+)|!\[[^\]]*\]\(\s*<?(https?://[^)\s>]+)""", line):
            url = src[0] or src[1]
            host = re.sub(r"^https?://", "", url).split("/")[0].lower()
            if host in DEAD_HOSTS:
                report.error(n, f"{host} is {DEAD_HOSTS[host]}")
            m = re.match(r"https?://raw\.githubusercontent\.com/([^/]+)/([^/]+)/", url, re.I)
            if m and owner and m.group(1).lower() != owner.lower() and (
                    m.group(1).lower() == m.group(2).lower() or re.search(r"snake|contribution|metrics|stats|streak", url, re.I)):
                report.error(n, f"image shows {m.group(1)}'s data, not {owner}'s: {url}")


def check_output_branch(md, base, owner, report):
    files = set(re.findall(r"raw\.githubusercontent\.com/[^/]+/[^/]+/output/([^\"'\s)?]+)", md, re.I))
    if not files:
        return
    wf_dir = base / ".github" / "workflows"
    workflows = {p: p.read_text(encoding="utf-8", errors="replace") for p in wf_dir.glob("*.y*ml")} if wf_dir.exists() else {}
    if not workflows:
        report.error(0, f"README loads {', '.join(sorted(files))} from the 'output' branch, but there's no "
                        ".github/workflows/*.yml next to it to make them (see github-rendering.md section 7)")
        return
    for f in sorted(files):
        if not any(f in text for text in workflows.values()):
            report.error(0, f"no workflow writes '{f}', which the README loads from the output branch")
    for path, text in workflows.items():
        bad = sorted({e for e in re.findall(r"\$\{\{\s*([A-Za-z_][\w-]*)\s*\}\}", text)
                      if e.split(".")[0] not in EXPR_CONTEXTS})
        if bad:
            report.error(0, f"{path.name}: invalid expression {', '.join('${{ %s }}' % b for b in bad)}: the workflow won't start")
        if "output" in text and not re.search(r"contents\s*:\s*write", text):
            report.error(0, f"{path.name}: needs 'permissions: contents: write' to push the output branch")
    report.warn(0, "output-branch images stay broken until the workflow has run once on the default branch: "
                   "tell the owner to push, then check the Actions tab")


def check_online(md, report):
    """Fetch every hosted image once: a dead icon URL or a paused service shows as a broken image."""
    import urllib.request
    urls = []
    for n, line in enumerate(md.splitlines(), start=1):
        for a, b in re.findall(r"""(?:src|srcset)\s*=\s*["'](https?://[^"'\s]+)|!\[[^\]]*\]\(\s*<?(https?://[^)\s>]+)""", line):
            urls.append((n, a or b))
    seen = set()
    for n, url in urls[:60]:
        if url in seen:
            continue
        seen.add(url)
        if "/output/" in url and "raw.githubusercontent.com" in url:
            continue  # made by the owner's workflow after the push
        try:
            req = urllib.request.Request(url.replace("&amp;", "&"), headers={"User-Agent": "proofmd-check"})
            with urllib.request.urlopen(req, timeout=10) as res:
                kind = res.headers.get("Content-Type", "")
                if not kind.startswith("image/"):
                    report.warn(n, f"hosted image answers with {kind or 'no type'}, not an image: {url}")
        except urllib.error.HTTPError as err:
            report.error(n, f"hosted image is broken (HTTP {err.code}): {url}")
        except Exception as err:  # network down: say so once, don't guess
            report.warn(0, f"couldn't test hosted images ({err}); run again online")
            return


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit("Usage: python scripts/check.py README.md [--ledger .proofmd/evidence.json] [--full]")
    readme = Path(args[0])
    if not readme.exists():
        sys.exit(f"No file at {readme}")
    ledger_path = Path(sys.argv[sys.argv.index("--ledger") + 1]) if "--ledger" in sys.argv else None
    if ledger_path is None:
        for cand in (readme.parent / ".proofmd" / "evidence.json", Path(".proofmd") / "evidence.json",
                     readme.parent.parent / ".proofmd" / "evidence.json"):
            if cand.exists():
                ledger_path = cand
                break
    ledger = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path and ledger_path.exists() else None

    report = lint(readme)
    base = readme.resolve().parent
    md = readme.read_text(encoding="utf-8", errors="replace")
    lines = text_of_markdown(md)
    srcs = set(re.findall(r"""(?:src|srcset)\s*=\s*["']([^"'\s]+\.svg)""", md))
    svgs = {}
    for src in sorted(s for s in srcs if not s.startswith("http")):
        path = base / src
        if path.exists():
            text, texts = svg_texts(path)
            svgs[src] = texts
            check_svg_extra(path, src, text, texts, report)
    check_pairs(svgs, report)
    check_badges(md, report)
    check_repeats(lines, report)
    owner = (ledger or {}).get("username")
    check_hosted(md, owner, report)
    check_output_branch(md, base, owner, report)
    if "--online" in sys.argv:
        check_online(md, report)
    if ledger:
        if not ledger.get("approved"):
            report.warn(0, "the ledger isn't approved yet (ledger.py approve after the owner says yes)")
        corpus = ledger_corpus(ledger)
        design = ledger_path.parent / "design.md"
        if design.exists():  # the direction's own vocabulary (labels like ANSWER SHEET) was approved with the pick
            corpus += " " + design.read_text(encoding="utf-8", errors="replace").lower().replace("-", " ")
        check_truth(lines, svgs, corpus, report)
    else:
        report.warn(0, "no .proofmd/evidence.json found: truth check skipped (pass --ledger)")

    print_report(report, readme, full="--full" in sys.argv)
    sys.exit(1 if report.errors else 0)


if __name__ == "__main__":
    main()
