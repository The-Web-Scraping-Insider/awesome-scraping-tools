#!/usr/bin/env python3
"""Fetch stars, last commit date, archived flag and licence for every tool.

Writes data/stats.json, which build_readme.py reads. Runs weekly in GitHub
Actions (see .github/workflows/refresh.yml). Locally:

    GITHUB_TOKEN=$(gh auth token) python scripts/update_stats.py
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "tools.yml"
STATS = ROOT / "data" / "stats.json"
API = "https://api.github.com"


def get(path: str, token: str | None):
    req = urllib.request.Request(f"{API}{path}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "awesome-scraping-tools")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (403, 429, 502, 503) and attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            raise


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    tools = yaml.safe_load(DATA.read_text())["tools"]
    old = json.loads(STATS.read_text()) if STATS.exists() else {}
    stats, missing = {}, []

    for t in tools:
        repo = t["repo"]
        info = get(f"/repos/{repo}", token)
        if info is None:
            missing.append(repo)
            if repo in old:
                stats[repo] = old[repo]
            continue
        if info.get("full_name", repo).lower() != repo.lower():
            print(f"  moved: {repo} -> {info['full_name']} (update tools.yml)")
        commits = get(f"/repos/{repo}/commits?per_page=1&sha={info['default_branch']}", token) or []
        last = commits[0]["commit"]["committer"]["date"] if commits else info["pushed_at"]
        lic = (info.get("license") or {}).get("spdx_id")
        stats[repo] = {
            "stars": info["stargazers_count"],
            "last_commit": last[:10],
            "archived": info["archived"],
            "license": None if lic in (None, "NOASSERTION") else lic,
        }

    stats["_updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    STATS.write_text(json.dumps(stats, indent=2, sort_keys=True) + "\n")
    print(f"stats.json: {len(stats) - 1} repos")
    if missing:
        print(f"Not found (renamed or deleted?): {missing}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
