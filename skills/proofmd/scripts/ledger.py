"""Draft and maintain the evidence ledger (.proofmd/evidence.json) without hand-writing JSON.

Usage (run from the owner's working folder, after collect.py):
    python <skill folder>/scripts/ledger.py draft            # build a draft from .proofmd/raw/
    python <skill folder>/scripts/ledger.py summary          # the summary to show the owner
    python <skill folder>/scripts/ledger.py add <id> "<claim>" --kind owner-stated --source interview:q1
    python <skill folder>/scripts/ledger.py set <id> --claim "<new wording>" [--note "..."]
    python <skill folder>/scripts/ledger.py keep <id> [<id> ...]      # the owner wants it shown
    python <skill folder>/scripts/ledger.py confirm <id> [<id> ...]   # an inference the owner said yes to
    python <skill folder>/scripts/ledger.py drop <id> [<id> ...] --why "owner: not featured"
    python <skill folder>/scripts/ledger.py approve                   # the owner approved the ledger

The draft holds every candidate fact with its full detail (stack, status line, PR titles),
so the owner approves the detail once, here, and the build never has to go back to raw data.

Entry fields: id, claim, kind (owner-stated | observed | inferred | confirmed), sources,
details (extra facts the README may use), status (draft | keep | dropped), note.
Only entries with status "keep" may reach the README. Inferred entries must be confirmed first.
Standard library only.
"""

import argparse
import html
import json
import re
import sys
from pathlib import Path

ICON_HOSTS = ("devicon", "vectorlogo.zone", "worldvectorlogo", "simpleicons", "skillicons", "svg-logos",
              "icons8", "cdn.jsdelivr.net/gh/devicons")
PLACEHOLDER_BIO = re.compile(r"\b(lemme think|something about me|smth about me|coming soon|todo)\b", re.I)


def load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:40]


def fix_url(url):
    """Generators sometimes paste a full URL after a prefix: keep the last one."""
    parts = re.findall(r"https?://", url)
    if len(parts) > 1:
        return url[url.rfind("http"):]
    return url


def clean_line(line):
    line = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", line)              # markdown images
    line = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)            # links -> text
    line = re.sub(r"<[^>]+>", " ", line)                              # html tags
    line = html.unescape(line)
    line = re.sub(r"[*_`#>]+", "", line)
    line = re.sub(r"^\s*[-+]\s+", "", line)
    return " ".join(line.split()).strip(" -·|")


def readme_entries(text):
    """Owner-stated lines, links, contact and tools from the current profile README."""
    entries = []
    text_nc = re.sub(r"<!--[\s\S]*?-->", lambda m: "\n" * m.group(0).count("\n"), text)
    for n, raw in enumerate(text_nc.splitlines(), start=1):
        line = clean_line(raw)
        if len(line.split()) < 3 or re.fullmatch(r"[\W\d\s]+", line):
            continue
        if re.search(r"(languages and tools|connect with me)\s*:?$", line, re.I):
            continue
        entries.append({"id": f"readme-{n}", "claim": line, "kind": "owner-stated",
                        "sources": [f"profile-readme:line {n}"], "details": [], "status": "draft",
                        "note": "From the current README: kept unless the owner says to remove it."})

    links = {}
    # Links that only wrap a tool icon point at the tool's website, not the owner: skip them.
    icon_link = re.compile(r"<a\b[^>]*>\s*<img[^>]*(?:" + "|".join(re.escape(h) for h in ICON_HOSTS) + r")[^>]*>\s*</a>", re.I)
    text_links = icon_link.sub("", text_nc)
    for m in re.finditer(r"""href\s*=\s*["']([^"']+)|\]\(\s*<?(https?://[^)\s>]+|mailto:[^)\s>]+)""", text_links, re.I):
        url = fix_url(m.group(1) or m.group(2))
        if not url.startswith(("http", "mailto:")) or re.search(r"(shields\.io|komarev|vercel\.app/api|herokuapp|github\.com)", url):
            continue
        host = "email" if url.startswith("mailto:") else re.sub(r"^https?://(www\.)?", "", url).split("/")[0]
        links.setdefault(host, url)
    for m in re.finditer(r"[\w.+-]+@[\w-]+\.[\w.]+", text_nc):
        links.setdefault("email", "mailto:" + m.group(0))
    for host, url in links.items():
        entries.append({"id": f"link-{slug(host.split('.')[0])}", "claim": f"{host}: {url}", "kind": "owner-stated",
                        "sources": ["profile-readme:links"], "details": [], "status": "keep", "note": ""})

    tools = []
    for m in re.finditer(r"<img[^>]+>", text_nc, re.I):
        tag = m.group(0)
        src = re.search(r"src\s*=\s*[\"']([^\"']+)", tag)
        alt = re.search(r"alt\s*=\s*[\"']([^\"']*)", tag)
        if src and alt and any(h in src.group(1) for h in ICON_HOSTS) and alt.group(1).strip():
            name = alt.group(1).strip()
            if not name.startswith("http") and name.lower() not in (t.lower() for t in tools):
                tools.append(name)
    if tools:
        entries.append({"id": "tools", "claim": "Languages and tools: " + ", ".join(tools), "kind": "owner-stated",
                        "sources": ["profile-readme:icon row"], "details": tools, "status": "draft",
                        "note": "Owner's own list. Shown as they choose (text, or icons if they ask)."})
    return entries


def profile_entries(profile):
    out = []
    for field in ("name", "bio", "company", "location", "blog", "twitter_username", "email"):
        value = profile.get(field)
        if not value:
            continue
        note = ""
        status = "draft"
        if field == "bio" and PLACEHOLDER_BIO.search(value):
            note, status = "Looks like a placeholder, not a claim.", "dropped"
        out.append({"id": f"profile-{field}", "claim": f"{field}: {' '.join(str(value).split())}", "kind": "owner-stated",
                    "sources": [f"profile-field:{field}"], "details": [], "status": status, "note": note})
    return out


def repo_sections(readme):
    found = []
    if not readme:
        return found
    for part in re.split(r"^#{1,3}\s+", readme, flags=re.M)[1:]:
        title, _, body = part.partition("\n")
        if re.search(r"tech stack|built with|stack", title, re.I):
            rows = re.findall(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", body, re.M)
            for k, v in rows:
                if not set(k) <= set("-: ") and k.lower() not in ("part", "layer", "component"):
                    found.append(f"stack · {k}: {clean_line(v)}")
            for b in re.findall(r"^\s*[-*]\s+(.+)$", body, re.M)[:10]:
                found.append("stack · " + clean_line(b))
    for line in readme.splitlines():
        if re.search(r"\b(project status|status:|in development|work in progress|coming soon)\b", line, re.I):
            found.append("status · " + clean_line(line))
    return found[:20]


def project_entries(raw):
    out = []
    for path in sorted((raw / "repos").glob("*.json")):
        d = load(path)
        share = d.get("owner_commit_share")
        details = []
        if share is not None:
            details.append(f"commits · {d.get('owner_commits')}/{d.get('total_commits')} by owner ({round(share * 100)}%)")
        if d.get("stars") or d.get("forks"):
            details.append(f"popularity · {d.get('stars', 0)} stars, {d.get('forks', 0)} forks")
        if d.get("homepage"):
            details.append(f"live · {d['homepage']}")
        if d.get("languages"):
            details.append("languages · " + ", ".join(list(d["languages"])[:6]))
        if d.get("dependencies"):
            details.append("dependencies · " + ", ".join(d["dependencies"][:25]))
        details += repo_sections(d.get("readme"))
        sig = [k for k, v in (d.get("signals") or {}).items() if v]
        if sig:
            details.append("signals · " + ", ".join(sig))
        note = []
        if d.get("coursework_hint"):
            note.append("Looks like coursework: ask before showing.")
        if share is not None and share < 0.5:
            note.append(f"Owner made {round(share * 100)}% of commits: 'contributed to' or 'co-built', or ask.")
        out.append({"id": f"proj-{slug(d['name'])}", "claim": f"{d['name']}: {d.get('description') or '(no description)'}",
                    "kind": "observed", "sources": [f"repo:{d.get('url')}"], "details": details,
                    "status": "draft", "note": " ".join(note)})
    return out


def pr_entries(merged):
    by = {}
    for pr in merged or []:
        by.setdefault(pr["repo"], []).append(pr)
    out = []
    for repo, prs in by.items():
        trivial = all(re.search(r"contributors? list|added my name|first[- ]contribution", p["title"] or "", re.I) for p in prs)
        out.append({"id": f"prs-{slug(repo)}", "claim": f"{len(prs)} merged PR(s) to {repo}", "kind": "observed",
                    "sources": [p["url"] for p in prs],
                    "details": [f"pr · {p['title']} ({str(p.get('merged_at'))[:10]}) {p['url']}" for p in prs],
                    "status": "dropped" if trivial else "draft",
                    "note": "Tutorial PRs (adding a name to a list)." if trivial else ""})
    return out


def inferred_entries(summary):
    out = []
    share = summary.get("language_share_in_depth") or {}
    top = [f"{k} {round(v * 100)}%" for k, v in list(share.items())[:3] if v >= 0.05]
    if top:
        out.append({"id": "infer-languages", "claim": "Main languages by code in the top repos: " + ", ".join(top),
                    "kind": "inferred", "sources": ["summary:language_share_in_depth"], "details": [],
                    "status": "draft", "note": "Ask before using."})
    areas = summary.get("areas_in_depth_repos") or {}
    if areas:
        out.append({"id": "infer-areas", "claim": "Areas suggested by dependencies: " +
                    ", ".join(f"{k} ({v} repos)" for k, v in areas.items()),
                    "kind": "inferred", "sources": ["summary:areas_in_depth_repos"], "details": [],
                    "status": "draft", "note": "Ask before using."})
    return out


def cmd_draft(args, base):
    raw = base / "raw"
    target = base / "evidence.json"
    if target.exists() and not args.force:
        sys.exit(f"{target} already exists. Use the edit commands, or --force to start over.")
    summary = load(raw / "summary.json") or {}
    profile = load(raw / "profile.json") or {}
    readme_path = raw / "profile_readme.md"
    entries = []
    if readme_path.exists():
        entries += readme_entries(readme_path.read_text(encoding="utf-8"))
    entries += profile_entries(profile)
    entries += project_entries(raw)
    entries += pr_entries(load(raw / "merged_prs.json"))
    entries += inferred_entries(summary)
    seen = set()
    for e in entries:  # unique ids
        base_id, n = e["id"], 2
        while e["id"] in seen:
            e["id"] = f"{base_id}-{n}"
            n += 1
        seen.add(e["id"])
    ledger = {"username": summary.get("username") or profile.get("login"), "approved": False,
              "collected_at": summary.get("collected_at"), "entries": entries,
              "readme_issues": summary.get("readme_issues", []),
              "coursework_hints": summary.get("coursework_hints", []), "design_decisions": []}
    target.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Draft ledger: {len(entries)} entries -> {target}")
    print_summary(ledger, compact=True)


def print_summary(ledger, compact=False):
    groups = [("Will say (from your README and profile)", lambda e: e["kind"] == "owner-stated" and e["status"] != "dropped"),
              ("Seen on GitHub: pick what to show", lambda e: e["kind"] == "observed" and e["status"] != "dropped"),
              ("Confirmed by you", lambda e: e["kind"] == "confirmed" and e["status"] != "dropped"),
              ("My readings: shown only if you confirm", lambda e: e["kind"] == "inferred" and e["status"] != "dropped"),
              ("Leaving out", lambda e: e["status"] == "dropped")]
    for title, test in groups:
        items = [e for e in ledger["entries"] if test(e)]
        if not items:
            continue
        print(f"\n{title}:")
        for e in items:
            mark = {"keep": "✓", "draft": "?", "dropped": "✗"}.get(e["status"], "?")
            print(f"  {mark} [{e['id']}] {e['claim'][:150]}")
            if not compact:
                for d in e.get("details", [])[:6]:
                    print(f"        · {str(d)[:140]}")
            if e.get("note"):
                print(f"        ({e['note']})")
    if ledger.get("readme_issues"):
        print("\nProblems found in the current README:")
        for i in ledger["readme_issues"]:
            print(f"  ! {i}")
    print(f"\nApproved: {'yes' if ledger.get('approved') else 'no'}  (✓ keep · ? undecided · ✗ left out)")


def find(ledger, eid):
    for e in ledger["entries"]:
        if e["id"] == eid:
            return e
    sys.exit(f"No entry '{eid}'. Run 'ledger.py summary' to see the ids.")


def main():
    parser = argparse.ArgumentParser(description="ProofMD evidence ledger")
    parser.add_argument("--dir", default=".proofmd", help="the .proofmd folder (default .proofmd)")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("draft"); p.add_argument("--force", action="store_true")
    p = sub.add_parser("summary"); p.add_argument("--compact", action="store_true")
    p = sub.add_parser("add"); p.add_argument("id"); p.add_argument("claim")
    p.add_argument("--kind", default="owner-stated", choices=["owner-stated", "observed", "confirmed"])
    p.add_argument("--source", action="append", default=[]); p.add_argument("--detail", action="append", default=[])
    p.add_argument("--note", default="")
    p = sub.add_parser("set"); p.add_argument("id"); p.add_argument("--claim"); p.add_argument("--note")
    p.add_argument("--detail", action="append", help="replace details with these")
    for name in ("keep", "confirm", "drop"):
        p = sub.add_parser(name); p.add_argument("ids", nargs="+")
        if name == "drop":
            p.add_argument("--why", default="")
        if name == "confirm":
            p.add_argument("--source", default="interview")
    sub.add_parser("approve")
    p = sub.add_parser("decide"); p.add_argument("text", help="a design decision to record (widgets, counters)")
    args = parser.parse_args()

    base = Path(args.dir)
    if args.cmd == "draft":
        return cmd_draft(args, base)
    path = base / "evidence.json"
    ledger = load(path)
    if ledger is None:
        sys.exit(f"No {path}. Run 'ledger.py draft' first.")
    if args.cmd == "summary":
        print_summary(ledger, compact=args.compact)
        return
    if args.cmd == "add":
        if any(e["id"] == args.id for e in ledger["entries"]):
            sys.exit(f"'{args.id}' exists: use 'set'.")
        ledger["entries"].append({"id": args.id, "claim": args.claim, "kind": args.kind,
                                  "sources": args.source or ["interview"], "details": args.detail,
                                  "status": "keep", "note": args.note})
    elif args.cmd == "set":
        e = find(ledger, args.id)
        if args.claim:
            e["claim"] = args.claim
        if args.note is not None:
            e["note"] = args.note
        if args.detail:
            e["details"] = args.detail
    elif args.cmd in ("keep", "confirm", "drop"):
        for eid in args.ids:
            e = find(ledger, eid)
            if args.cmd == "drop":
                e["status"] = "dropped"
                if args.why:
                    e["note"] = args.why
            else:
                if e["kind"] == "inferred" and args.cmd == "keep":
                    sys.exit(f"'{eid}' is an inference: use 'confirm' once the owner says yes.")
                if args.cmd == "confirm" and e["kind"] == "inferred":
                    e["kind"] = "confirmed"
                    e["sources"].append(args.source)
                e["status"] = "keep"
    elif args.cmd == "approve":
        for e in ledger["entries"]:
            if e["status"] != "draft":
                continue
            if e["kind"] == "owner-stated":  # the owner's own words carry over unless they said remove
                e["status"] = "keep"
            else:
                e["status"] = "dropped"
                e["note"] = (e.get("note", "") + " Not chosen at approval.").strip()
                print(f"Left out (not chosen): {e['id']}")
        ledger["approved"] = True
    elif args.cmd == "decide":
        ledger.setdefault("design_decisions", []).append(args.text)
    path.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
