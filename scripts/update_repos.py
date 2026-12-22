#!/usr/bin/env python3
"""Auto-sync GOWTHAM.OS with live GitHub repos.

Fetches ALL public repos for USER (archived included, marked archived —
old versions orbit their current version in the UI), appends any new repo
as a new world in index.html REPOS, prunes only worlds whose repo is
deleted or private (curated entries untouched), refreshes
stars/forks/updated, updates SNAPSHOT_DATE and the README repo table
between <!-- REPOS:START --> / <!-- REPOS:END --> markers.
Uses GITHUB_TOKEN if set (Actions provides one). --fixture FILE for tests.

Note: index.html assigns deterministic ring/orbit slots by group and
parent mapping, so auto-sync can add repos without breaking the ecosystem.
"""
import json, os, re, sys, urllib.request
from datetime import date
from pathlib import Path

USER = "Gowthamkumar09"
EXCLUDE = set()  # all repos shown, incl. portfolio + profile + archived
ROOT = Path(__file__).resolve().parent.parent

def fetch():
    if "--fixture" in sys.argv:
        return json.loads(Path(sys.argv[sys.argv.index("--fixture") + 1]).read_text())
    repos, page = [], 1
    while True:
        req = urllib.request.Request(
            f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner",
            headers={"User-Agent": "gowtham-os-sync", "Accept": "application/vnd.github+json",
                     **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get("GITHUB_TOKEN") else {})})
        batch = json.load(urllib.request.urlopen(req, timeout=30))
        repos += batch
        if len(batch) < 100:
            return repos
        page += 1

def js(v):
    return json.dumps(v, ensure_ascii=False)

def entry(r):
    name = r["name"]
    desc = (r.get("description") or "A new world in the ecosystem — freshly shipped, details landing soon.").strip()
    lang = r.get("language") or "Code"
    return (" {name:%s,display:%s,role:\"new world\",\n"
            "  desc:%s,\n"
            "  feats:[],stack:[%s],lang:%s,stars:%d,forks:%d,updated:%s,\n"
            "  topics:%s,\n"
            "  url:%s,home:%s,archived:%d,created:%s}" % (
                js(name), js(name.replace("-", " ").upper()), js(desc),
                js(lang), js(lang), r.get("stargazers_count", 0), r.get("forks_count", 0),
                js((r.get("updated_at") or "")[:10]), js(r.get("topics") or []),
                js(r["html_url"]), js(r.get("homepage") or None), 1 if r.get("archived") else 0, js((r.get("created_at") or "")[:10])))

def prune(html, keep):
    """Remove REPOS entries not in keep (archived/excluded/deleted repos)."""
    i = html.index("var REPOS = [")
    j = html.index("\n];", i)
    seg = html[i:j]
    head, _, body = seg.partition("[\n")
    parts = re.split(r'(?m)(?=^ \{name:")', body)
    kept, removed = [], []
    for part in parts:
        m = re.match(r' \{name:"([^"]+)"', part)
        if not m:
            kept.append(part)
        elif m.group(1) in keep:
            kept.append(part)
        else:
            removed.append(m.group(1))
    body = "".join(kept).rstrip()
    body = re.sub(r",\s*$", "", body)
    # normalise separators between surviving entries
    body = re.sub(r"\}\s*\n(?= \{name:)", "},\n", body)
    return html[:i] + head + "[\n" + body + html[j:], removed

def main():
    repos = [r for r in fetch() if not r.get("private") and r["name"] not in EXCLUDE]
    html_path, readme_path = ROOT / "index.html", ROOT / "README.md"
    html = html_path.read_text()
    keep = {r["name"] for r in repos}  # archived kept, labelled old version
    html, removed = prune(html, keep)
    seg = html[html.index("var REPOS = ["):html.index("\n];", html.index("var REPOS = ["))]
    existing = set(re.findall(r'\{name:"([^"]+)"', seg))
    new = [r for r in repos if r["name"] not in existing]
    if new:
        i = html.index("var REPOS = [")
        j = html.index("\n];", i)
        html = html[:j] + ",\n" + ",\n".join(entry(r) for r in sorted(new, key=lambda r: r.get("created_at", ""))) + html[j:]
    # refresh stars/forks/updated for known repos
    for r in repos:
        pat = re.compile(r'(\{name:"%s".*?stars:)\d+(,forks:)\d+(,updated:")[^"]*(")' % re.escape(r["name"]), re.S)
        html = pat.sub(lambda m: f'{m.group(1)}{r.get("stargazers_count",0)}{m.group(2)}{r.get("forks_count",0)}{m.group(3)}{(r.get("updated_at") or "")[:10]}{m.group(4)}', html, count=1)
    for r in repos:
        pat = re.compile(r'(\{name:"%s".*?home:(?:null|"[^"]*"))(?:,archived:\d+)?(?:,created:"[^"]*")?(\})' % re.escape(r["name"]), re.S)
        html = pat.sub(lambda m: f'{m.group(1)},archived:{1 if r.get("archived") else 0},created:"{(r.get("created_at") or "")[:10]}"{m.group(2)}', html, count=1)
    today = date.today().strftime("%d %b %Y").upper()
    html = re.sub(r'var SNAPSHOT_DATE = "[^"]*";', f'var SNAPSHOT_DATE = "{today}";', html)
    html_path.write_text(html)
    seg = html[html.index("var REPOS = ["):html.index("\n];", html.index("var REPOS = ["))]
    count = len(set(re.findall(r'\{name:"([^"]+)"', seg)))
    rows = "\n".join(f"| [{r['name']}]({r['html_url']}) | {r.get('language') or '—'} | {'Archived — old version' if r.get('archived') else 'Active'} | {r.get('stargazers_count',0)} | {(r.get('updated_at') or '')[:10]} |"
                     for r in sorted(repos, key=lambda r: (bool(r.get("archived")), r.get("created_at", ""))))
    table = f"<!-- REPOS:START -->\n| Repo | Language | Status | Stars | Updated |\n|---|---|---|---:|---|\n{rows}\n<!-- REPOS:END -->"
    readme = readme_path.read_text()
    if "<!-- REPOS:START -->" in readme:
        readme = re.sub(r"<!-- REPOS:START -->.*?<!-- REPOS:END -->", table, readme, flags=re.S)
    else:
        readme = readme.rstrip() + "\n\n## All repositories (auto-synced daily)\n\n" + table + "\n"
    readme = re.sub(r"\d+ projects as glowing worlds", f"{count} projects as glowing worlds", readme)
    readme = re.sub(r"all \d+ projects", f"all {count} projects", readme)
    readme_path.write_text(readme)
    print(f"repos={len(repos)} worlds={count} added={[r['name'] for r in new]} removed={removed}")

if __name__ == "__main__":
    main()
