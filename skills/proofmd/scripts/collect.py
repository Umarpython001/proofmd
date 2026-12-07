"""Collect public GitHub evidence for one user, within the unauthenticated rate limit.

Usage:
    python <skill folder>/scripts/collect.py <username> [--top 6] [--out .proofmd]
                                             [--max-age 24] [--no-cache]

Run it from the owner's working folder: --out is relative to where you run it.

No login, token or GitHub CLI needed. If a GITHUB_TOKEN environment variable is
set it is used (5,000 requests/hour instead of 60), but it is never required.

Writes into <out>/raw/:
    profile.json          the user's profile fields
    profile_readme.md     their current profile README (if any)
    repos.json            every public repo they own, newest push first
    merged_prs.json       their merged PRs to other people's repos
    repos/<name>.json     details for the top repos: languages, commit share,
                          README, root files, manifests, signals
    summary.json          totals, ranking, hints and what was skipped
Responses are cached in <out>/cache/ for --max-age hours (default 24), so running
it again soon after costs nothing.

Standard library only.
"""

import argparse
import base64
import hashlib
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

API = os.environ.get("PROOFMD_API_BASE", "https://api.github.com")  # override only for testing
USER_AGENT = "proofmd-collect"

# Manifest files worth reading, in priority order. At most MAX_MANIFESTS per repo.
MANIFESTS = [
    "requirements.txt", "pyproject.toml", "package.json", "Pipfile", "setup.py",
    "environment.yml", "go.mod", "Cargo.toml", "pom.xml", "build.gradle",
    "composer.json", "Gemfile", "pubspec.yaml",
]
MAX_MANIFESTS = 2
MAX_TEXT = 20_000  # characters kept from any README or manifest
CALLS_PER_REPO = 4 + MAX_MANIFESTS  # languages, contributors, readme, root listing, manifests
RESERVE = 2  # requests left untouched at the end
MAX_FORKS_CHECKED = 4  # forks pushed to after forking, checked for the owner's own commits

# Names and descriptions that look like coursework or tutorials. Only a hint: the agent asks.
COURSEWORK = re.compile(
    r"\b(assignment|homework|coursework|course|bootcamp|tutorial|follow[- ]?along|exercise|"
    r"cs50|lab ?\d+|week ?\d+|day ?\d+|group ?\d+|grp[- ]?\d+|[a-z]{2,4}[- ]?\d{3})\b", re.I)

# Dependency names that suggest an area of work. Used only to summarise; the
# agent decides what they mean and confirms with the owner.
AREAS = {
    "data/ML": ["pandas", "numpy", "scikit-learn", "sklearn", "torch", "pytorch", "tensorflow",
                "keras", "matplotlib", "seaborn", "jupyter", "xgboost", "transformers",
                "langchain", "openai", "anthropic", "polars", "scipy"],
    "backend": ["fastapi", "flask", "django", "sqlalchemy", "express", "nestjs", "uvicorn",
                "gunicorn", "celery", "psycopg", "psycopg2", "pymongo", "redis", "prisma",
                "spring-boot", "gin", "fastify", "koa"],
    "frontend": ["react", "next", "vue", "nuxt", "svelte", "angular", "tailwindcss", "vite",
                 "@angular/core", "solid-js"],
    "mobile": ["react-native", "expo", "flutter"],
    "automation/scraping": ["selenium", "playwright", "beautifulsoup4", "bs4", "scrapy",
                            "requests-html", "puppeteer"],
}


class RateLimited(Exception):
    """The main hourly limit ran out. Stops collection."""

    def __init__(self, reset):
        super().__init__("rate limited")
        self.reset = reset


class SearchLimited(RateLimited):
    """The separate search limit (10 a minute without a token) ran out. Only skips the search."""


class Client:
    def __init__(self, cache_dir, use_cache=True, max_age_hours=24):
        self.token = os.environ.get("GITHUB_TOKEN") or None
        self.cache_dir = cache_dir
        self.use_cache = use_cache
        self.max_age = max_age_hours * 3600
        self.used = 0          # core requests actually sent
        self.search_used = 0   # search requests actually sent
        self.remaining = None
        self.reset = None
        cache_dir.mkdir(parents=True, exist_ok=True)

    def _cache_path(self, url, accept):
        key = hashlib.sha256(f"{accept}|{url}".encode()).hexdigest()[:24]
        return self.cache_dir / f"{key}.json"

    def get(self, path, accept="application/vnd.github+json", search=False):
        """Return (status, body). body is parsed JSON, or text for raw media types."""
        url = path if path.startswith("http") else API + path
        cpath = self._cache_path(url, accept)
        if self.use_cache and cpath.exists():
            cached = json.loads(cpath.read_text(encoding="utf-8"))
            if time.time() - cached.get("saved", 0) < self.max_age:
                return cached["status"], cached["body"]

        headers = {"Accept": accept, "User-Agent": USER_AGENT, "X-GitHub-Api-Version": "2022-11-28"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        req = urllib.request.Request(url, headers=headers)
        if search:
            self.search_used += 1
        else:
            self.used += 1
        try:
            with urllib.request.urlopen(req, timeout=30) as res:
                status = res.status
                raw = res.read().decode("utf-8", errors="replace")
                self._note_limits(res.headers, search)
        except urllib.error.HTTPError as err:
            self._note_limits(err.headers, search)
            status = err.code
            raw = err.read().decode("utf-8", errors="replace")
            if status in (403, 429) and (err.headers.get("X-RateLimit-Remaining") == "0" or status == 429):
                raise (SearchLimited if search else RateLimited)(err.headers.get("X-RateLimit-Reset"))
        except urllib.error.URLError as err:
            sys.exit(f"Network error reaching GitHub: {err.reason}")

        if status == 204 or not raw:
            body = None
        elif "json" in accept and "raw" not in accept:
            try:
                body = json.loads(raw)
            except json.JSONDecodeError:
                body = raw
        else:
            body = raw

        # Cache successes and 404s (a missing file stays missing); never errors.
        if self.use_cache and (200 <= status < 300 or status == 404):
            cpath.write_text(json.dumps({"status": status, "body": body, "saved": time.time()}), encoding="utf-8")
        return status, body

    def _note_limits(self, headers, search):
        if headers is None or search:
            return
        rem = headers.get("X-RateLimit-Remaining")
        if rem is not None:
            self.remaining = int(rem)
            self.reset = headers.get("X-RateLimit-Reset")

    def check_budget(self):
        """GET /rate_limit does not count against the limit."""
        use_cache, self.use_cache = self.use_cache, False  # never cache the budget
        try:
            status, body = self.get("/rate_limit")
        finally:
            self.use_cache = use_cache
        self.used -= 1  # GitHub doesn't count this call
        if status == 200 and isinstance(body, dict):
            core = body.get("resources", {}).get("core", {})
            self.remaining = core.get("remaining")
            self.reset = core.get("reset")
        return self.remaining


def reset_text(reset):
    if not reset:
        return "later"
    when = datetime.fromtimestamp(int(reset), tz=timezone.utc).astimezone()
    return when.strftime("%H:%M (%Z)")


def trim(text):
    if text is None:
        return None
    return text if len(text) <= MAX_TEXT else text[:MAX_TEXT] + "\n[...truncated by collect.py]"


def when(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def looks_like_coursework(repo):
    return bool(COURSEWORK.search(f"{repo.get('name', '')} {repo.get('description') or ''}".replace("_", " ")))


def worked_on_fork(repo):
    """A fork pushed to more than a day after it was made probably has the owner's own commits."""
    return repo.get("fork") and when(repo["pushed_at"]) - when(repo["created_at"]) > timedelta(days=1)


def score_repo(repo, now):
    """Substance first, then stars, then recency. Coursework sinks but isn't dropped."""
    days = (now - when(repo["pushed_at"])).days
    return (
        min(math.log10(repo.get("size", 0) + 1) / 4.5, 1) * 2   # about 30 MB scores full marks
        + min(repo.get("stargazers_count", 0), 50) / 50 * 2
        + max(0, 730 - days) / 730 * 2                           # fades over two years
        + (1 if repo.get("description") else 0)
        + (1 if repo.get("homepage") else 0)
        + (0.5 if repo.get("topics") else 0)
        - (2 if looks_like_coursework(repo) else 0)
    )


def rank_repos(repos, username, forks_with_commits=()):
    """Repos the user built, best first: their own repos, plus forks they've committed to."""
    now = datetime.now(timezone.utc)
    ranked = []
    for r in repos:
        if r.get("fork") and r["name"] not in forks_with_commits:
            continue
        if r.get("archived") and not r.get("stargazers_count"):
            continue
        if r["name"].lower() == username.lower():  # the profile repo itself
            continue
        if r.get("size", 0) == 0:  # empty repo
            continue
        ranked.append((score_repo(r, now), r))
    ranked.sort(key=lambda pair: pair[0], reverse=True)
    return [r for _, r in ranked]


def owner_commits_on(client, owner, repo):
    status, contribs = client.get(f"/repos/{owner}/{repo['name']}/contributors?per_page=100")
    if status != 200 or not isinstance(contribs, list):
        return 0
    return sum(c.get("contributions", 0) for c in contribs if (c.get("login") or "").lower() == owner.lower())


def dependency_names(filename, text):
    """Rough list of dependency names from a manifest. Good enough to spot areas."""
    names = set()
    if not text:
        return names
    lower = text.lower()
    if filename == "package.json":
        try:
            data = json.loads(text)
            for key in ("dependencies", "devDependencies"):
                names.update(k.lower() for k in (data.get(key) or {}))
        except (json.JSONDecodeError, AttributeError):
            pass
        return names
    for line in lower.splitlines():
        line = line.strip().strip('",\'')
        if not line or line.startswith(("#", "[", "//")):
            continue
        for sep in ("==", ">=", "<=", "~=", "!=", ">", "<", "=", " ", "[", ";"):
            line = line.split(sep)[0]
        if line:
            names.add(line.strip('",\' '))
    return names


def areas_for(deps):
    hits = {}
    for area, words in AREAS.items():
        found = sorted(d for d in deps if d in words)
        if found:
            hits[area] = found
    return hits


def collect_repo(client, owner, repo):
    name = repo["name"]
    base = f"/repos/{owner}/{name}"
    out = {
        "name": name,
        "url": repo.get("html_url"),
        "description": repo.get("description"),
        "homepage": repo.get("homepage") or None,
        "topics": repo.get("topics", []),
        "stars": repo.get("stargazers_count", 0),
        "forks": repo.get("forks_count", 0),
        "created_at": repo.get("created_at"),
        "pushed_at": repo.get("pushed_at"),
        "primary_language": repo.get("language"),
        "fork": bool(repo.get("fork")),
        "coursework_hint": looks_like_coursework(repo),
    }

    status, langs = client.get(f"{base}/languages")
    out["languages"] = langs if status == 200 and isinstance(langs, dict) else {}

    status, contribs = client.get(f"{base}/contributors?per_page=100")
    people = []
    if status == 200 and isinstance(contribs, list):
        people = [{"login": c.get("login"), "commits": c.get("contributions", 0)} for c in contribs]
    total = sum(p["commits"] for p in people)
    mine = sum(p["commits"] for p in people if (p["login"] or "").lower() == owner.lower())
    out["contributors"] = people
    out["owner_commits"] = mine
    out["total_commits"] = total
    out["owner_commit_share"] = round(mine / total, 2) if total else None

    status, readme = client.get(f"{base}/readme", accept="application/vnd.github.raw+json")
    out["readme"] = trim(readme) if status == 200 else None

    status, root = client.get(f"{base}/contents/")
    files = []
    if status == 200 and isinstance(root, list):
        files = [{"name": f.get("name"), "type": f.get("type")} for f in root]
    out["root_files"] = [f["name"] for f in files]
    names = {f["name"] for f in files}
    lower = {n.lower() for n in names}
    out["signals"] = {
        "tests": any(n in lower for n in ("tests", "test", "__tests__", "spec")),
        "ci_folder": ".github" in lower,
        "dockerfile": "dockerfile" in lower or "docker-compose.yml" in lower or "compose.yaml" in lower,
        "notebooks": any(n.endswith(".ipynb") for n in lower),
        "deployed_link": bool(repo.get("homepage")),
        "license": any(n.startswith("license") for n in lower),
    }

    manifests = {}
    deps = set()
    for m in MANIFESTS:
        if len(manifests) >= MAX_MANIFESTS:
            break
        if m in names:
            status, body = client.get(f"{base}/contents/{urllib.parse.quote(m)}")
            if status == 200 and isinstance(body, dict) and body.get("encoding") == "base64":
                text = base64.b64decode(body.get("content", "")).decode("utf-8", errors="replace")
                manifests[m] = trim(text)
                deps |= dependency_names(m, text)
    out["manifests"] = manifests
    out["dependencies"] = sorted(deps)
    out["areas"] = areas_for(deps)
    return out


def main():
    parser = argparse.ArgumentParser(description="Collect public GitHub evidence for ProofMD")
    parser.add_argument("username")
    parser.add_argument("--top", type=int, default=6, help="how many repos to read in depth (default 6)")
    parser.add_argument("--out", default=".proofmd", help="output folder (default .proofmd)")
    parser.add_argument("--max-age", type=float, default=24, help="hours a cached response stays fresh (default 24)")
    parser.add_argument("--no-cache", action="store_true", help="ignore cached responses")
    args = parser.parse_args()

    user = args.username.strip().lstrip("@")
    out_dir = Path(args.out).resolve()
    if (Path(__file__).resolve().parent.parent / ".proofmd") == out_dir:
        print("Warning: writing inside the skill folder. Run this from the owner's working folder instead.")
    raw = out_dir / "raw"
    (raw / "repos").mkdir(parents=True, exist_ok=True)
    client = Client(out_dir / "cache", use_cache=not args.no_cache, max_age_hours=args.max_age)
    write = lambda name, data: (raw / name).write_text(
        data if isinstance(data, str) else json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    remaining = client.check_budget()
    mode = "token" if client.token else "no token"
    print(f"GitHub requests available: {remaining} ({mode})")
    if remaining is not None and remaining < 4:
        sys.exit(f"Not enough requests left. The limit resets at {reset_text(client.reset)}. "
                 "Cached results are reused, so re-running after that costs less.")

    skipped = []
    summary = {"username": user, "collected_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    repos, merged, ranked, details, forks_with_commits = [], [], [], [], {}
    try:
        status, profile = client.get(f"/users/{urllib.parse.quote(user)}")
        if status == 404:
            sys.exit(f"No GitHub user named '{user}'.")
        if status != 200:
            sys.exit(f"Could not read the profile (HTTP {status}).")
        keep = ["login", "name", "bio", "company", "location", "blog", "email", "twitter_username",
                "html_url", "public_repos", "followers", "following", "created_at", "hireable"]
        write("profile.json", {k: profile.get(k) for k in keep})
        owner = profile["login"]

        status, readme = client.get(f"/repos/{owner}/{owner}/readme", accept="application/vnd.github.raw+json")
        if status == 200 and readme:
            write("profile_readme.md", readme)
            summary["profile_readme"] = True
            summary["profile_repo_exists"] = True
        else:
            summary["profile_readme"] = False
            status_repo, _ = client.get(f"/repos/{owner}/{owner}")
            summary["profile_repo_exists"] = status_repo == 200

        page = 1
        while page <= 3:
            status, batch = client.get(f"/users/{owner}/repos?per_page=100&sort=pushed&type=owner&page={page}")
            if status != 200 or not batch:
                break
            repos.extend(batch)
            if len(batch) < 100:
                break
            page += 1
        repo_keep = ["name", "html_url", "description", "homepage", "topics", "language", "fork",
                     "archived", "stargazers_count", "forks_count", "size", "created_at", "pushed_at"]
        write("repos.json", [{k: r.get(k) for k in repo_keep} for r in repos])

        query = f"author:{owner} type:pr is:merged -user:{owner}"
        try:
            status, prs = client.get(f"/search/issues?q={urllib.parse.quote(query)}&per_page=50&sort=updated",
                                     search=True)
        except SearchLimited as err:
            status, prs = f"search limit reached, resets at {reset_text(err.reset)}", None
        if status == 200 and isinstance(prs, dict):
            for item in prs.get("items", []):
                merged.append({
                    "title": item.get("title"),
                    "url": item.get("html_url"),
                    "repo": item.get("repository_url", "").replace(API + "/repos/", ""),
                    "merged_at": (item.get("pull_request") or {}).get("merged_at"),
                })
        else:
            skipped.append(f"merged PR search ({status if isinstance(status, str) else f'HTTP {status}'})")
        write("merged_prs.json", merged)

        # Forks only count if the owner committed to them. Check the likeliest few.
        likely = sorted((r for r in repos if worked_on_fork(r)), key=lambda r: r["pushed_at"], reverse=True)
        for repo in likely[:MAX_FORKS_CHECKED]:
            if client.remaining is not None and client.remaining - 1 < RESERVE + CALLS_PER_REPO:
                skipped.append(f"fork check: {repo['name']} (rate limit budget)")
                continue
            commits = owner_commits_on(client, owner, repo)
            if commits:
                forks_with_commits[repo["name"]] = commits

        ranked = rank_repos(repos, owner, forks_with_commits)
        chosen = ranked[: args.top]
        for repo in chosen:
            if client.remaining is not None and client.remaining - CALLS_PER_REPO < RESERVE:
                skipped.append(f"repo details: {repo['name']} (rate limit budget)")
                continue
            info = collect_repo(client, owner, repo)
            write(f"repos/{repo['name']}.json", info)
            details.append(info)

    except RateLimited as err:
        skipped.append(f"stopped early: rate limit reached, resets at {reset_text(err.reset)}")

    # Totals across the repos read in depth.
    lang_bytes = {}
    area_counts = {}
    for d in details:
        for lang, n in d["languages"].items():
            lang_bytes[lang] = lang_bytes.get(lang, 0) + n
        for area in d["areas"]:
            area_counts[area] = area_counts.get(area, 0) + 1
    total_bytes = sum(lang_bytes.values()) or 1
    primary_counts = {}
    for r in repos:
        if not r.get("fork") and r.get("language"):
            primary_counts[r["language"]] = primary_counts.get(r["language"], 0) + 1

    summary.update({
        "repos_total": len(repos),
        "repos_forks": sum(1 for r in repos if r.get("fork")),
        "repos_ranked": [r["name"] for r in ranked],
        "repos_read_in_depth": [d["name"] for d in details],
        "forks_with_owner_commits": forks_with_commits,
        "coursework_hints": [r["name"] for r in ranked if looks_like_coursework(r)],
        "language_share_in_depth": {k: round(v / total_bytes, 3)
                                    for k, v in sorted(lang_bytes.items(), key=lambda kv: -kv[1])},
        "primary_language_counts_all_repos": dict(sorted(primary_counts.items(), key=lambda kv: -kv[1])),
        "areas_in_depth_repos": area_counts,
        "merged_prs_to_others": len(merged),
        "skipped": skipped,
        "requests_used": client.used,
        "search_requests_used": client.search_used,
        "requests_remaining": client.remaining,
        "used_token": bool(client.token),
    })
    write("summary.json", summary)

    print(f"Profile README: {'found' if summary.get('profile_readme') else 'none'}")
    print(f"Repos: {summary['repos_total']} ({summary['repos_forks']} forks); "
          f"read in depth: {', '.join(summary['repos_read_in_depth']) or 'none'}")
    print(f"Merged PRs to other repos: {summary['merged_prs_to_others']}")
    if forks_with_commits:
        print(f"Forks with the owner's commits: {', '.join(forks_with_commits)}")
    if summary["coursework_hints"]:
        print(f"Might be coursework (ask the owner): {', '.join(summary['coursework_hints'])}")
    for item in skipped:
        print(f"Skipped: {item}")
    print(f"Requests used: {client.used} core, {client.search_used} search. "
          f"Remaining: {client.remaining}")
    print(f"Output: {raw}")  # absolute, so it's clear where the files went


if __name__ == "__main__":
    main()