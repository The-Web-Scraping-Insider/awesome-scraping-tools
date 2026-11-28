#!/usr/bin/env python3
"""Build README.md from data/tools.yml.

Usage:
    python scripts/build_readme.py          # write README.md
    python scripts/build_readme.py --check  # exit 1 if README.md is out of date (for CI)
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

import yaml

from org_footer import badge_section_md, footer_md, load_org

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "tools.yml"
README = ROOT / "README.md"
STATS = ROOT / "data" / "stats.json"

ORG = "The-Web-Scraping-Insider"
REPO = "awesome-scraping-tools"
NEWSLETTER = "https://thewebscrapinginsider.beehiiv.com"

HEADER = f"""<div align="center">

# Awesome Scraping Tools

**The small open-source tools that sit around your scraper.**<br>
Recon, stealth, unblocking, API discovery, deobfuscation, cleaning and monitoring.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Tools](https://img.shields.io/badge/tools-{{count}}-blue.svg)](#contents)
[![Newsletter](https://img.shields.io/badge/newsletter-Web%20Scraping%20Insider-orange.svg)]({NEWSLETTER})

</div>

---

This is **not** another list of scraping frameworks. You already know Scrapy, Playwright and BeautifulSoup.
This list is for the add-ons, utilities, browser extensions, test pages and CLIs that make those frameworks work on real-world sites:
working out what's blocking you, looking like a real browser, finding the API behind the page, and turning what you get into clean data.

Every entry is free and open source (or source-available, and marked so). Entries are grouped in the order you'd usually reach for them on a new target.

**Last commit** is refreshed weekly from GitHub: 🟢 within 6 months · 🟡 6–18 months · 🔴 over 18 months · 🗄️ archived.
Old doesn't always mean broken (small, finished tools can go quiet), but anti-bot tooling ages fast, so check before you rely on it.

> Maintained by the team behind [The Web Scraping Insider]({NEWSLETTER}). A new tool gets featured in the newsletter most weeks.
"""

FOOTER = f"""## Not on this list (on purpose)

The core libraries are covered everywhere else, so we only link them here:
[Scrapy](https://github.com/scrapy/scrapy) ·
[Playwright](https://github.com/microsoft/playwright) ·
[Puppeteer](https://github.com/puppeteer/puppeteer) ·
[Selenium](https://github.com/SeleniumHQ/selenium) ·
[Crawlee](https://github.com/apify/crawlee) ·
[BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) ·
[httpx](https://github.com/encode/httpx) ·
[requests](https://github.com/psf/requests).
Browsers and browser add-ons have their own list: [awesome-scraping-browsers](https://github.com/The-Web-Scraping-Insider/awesome-scraping-browsers).
For broader lists see [lorien/awesome-web-scraping](https://github.com/lorien/awesome-web-scraping).

## Use responsibly

These tools are listed because they're useful for legitimate scraping, testing and research.
Respect robots.txt and rate limits, read the terms of the sites you scrape, and don't collect personal data you don't have a lawful basis for.
Check each project's licence before you ship it: several here are GPL or AGPL.

## Contributing

Know a tool that belongs here? Add it to [`data/tools.yml`](data/tools.yml) and open a PR.
See [CONTRIBUTING.md](CONTRIBUTING.md) for what gets in and what doesn't. Please don't edit this README by hand: it's generated.

## Stay in the loop

Get one useful scraping tool, technique or AMA insight in your inbox every week:
**[Subscribe to The Web Scraping Insider →]({NEWSLETTER})**

---

<sub>Licensed [CC0](LICENSE). Generated from `data/tools.yml` by `scripts/build_readme.py`; stats refreshed weekly by `scripts/update_stats.py`.</sub>
"""


def anchor(title: str) -> str:
    a = title.lower().strip()
    a = re.sub(r"[^\w\- ]", "", a)
    return a.replace(" ", "-")


def fmt_stars(n: int) -> str:
    return f"{n/1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def freshness(last: str, archived: bool, today: date) -> str:
    if archived:
        return "🗄️ Archived"
    d = date.fromisoformat(last)
    months = (today.year - d.year) * 12 + today.month - d.month
    dot = "🟢" if months <= 6 else "🟡" if months <= 18 else "🔴"
    return f"{dot} {d.strftime('%b %Y')}"


def cells(t: dict, stats: dict, today: date) -> tuple[str, str, str]:
    """Licence, stars and last-commit cells. Falls back to live badges until stats.json exists."""
    st = stats.get(t["repo"])
    lic = t.get("license")
    if lic in (None, "", "check"):
        lic = (st or {}).get("license") or "?"
    if st:
        return lic, f"⭐ {fmt_stars(st['stars'])}", freshness(st["last_commit"], st["archived"], today)
    base = f"https://img.shields.io/github"
    stars = f"![stars]({base}/stars/{t['repo']}?style=flat-square&label=%E2%98%85&color=555)"
    last = f"![last commit]({base}/last-commit/{t['repo']}?style=flat-square&label=)"
    return lic, stars, last


def build(data: dict, stats: dict) -> str:
    today = date.fromisoformat(stats["_updated"]) if "_updated" in stats else date.today()
    tools = [t for t in data["tools"] if t.get("status") == "listed"]
    out = [HEADER.replace("{count}", str(len(tools)))]

    # Contents
    out.append("## Contents\n")
    for s in data["sections"]:
        out.append(f"- [{s['title']}](#{anchor(s['title'])})")
    out.append("- [Not on this list (on purpose)](#not-on-this-list-on-purpose)")
    out.append("- [Contributing](#contributing)")
    out.append("- [Are you listed? Add the badge](#are-you-listed-add-the-badge)\n")

    # Sections
    for s in data["sections"]:
        rows = [t for t in tools if t["category"] in s["categories"]]
        if not rows:
            continue
        out.append(f"## {s['title']}\n")
        out.append(f"{s['intro']}\n")
        if s.get("note"):
            out.append(f"> {s['note']}\n")
        multi = len(s["categories"]) > 1
        for cat in s["categories"]:
            cat_rows = [t for t in rows if t["category"] == cat]
            if not cat_rows:
                continue
            if multi:
                out.append(f"### {cat}\n")
            out.append("| Tool | What it does | Lang | Licence | Stars | Last commit |")
            out.append("|---|---|---|---|---:|---|")
            for t in cat_rows:
                url = f"https://github.com/{t['repo']}"
                desc = t["desc"].replace("|", "\\|")
                lic, stars, last = cells(t, stats, today)
                out.append(
                    f"| [**{t['name']}**]({url}) | {desc} | {t['lang']} | {lic} | {stars} | {last} |"
                )
            out.append("")
        out.append("<div align=\"right\"><a href=\"#contents\">↑ back to top</a></div>\n")

    org = load_org()
    footer = FOOTER.replace("## Stay in the loop", badge_section_md(org, REPO) + "\n## Stay in the loop", 1)
    out.append(footer)
    out.append(footer_md(org, REPO) + "\n")
    return "\n".join(out)


def main() -> int:
    data = yaml.safe_load(DATA.read_text())
    names = [t["name"] for t in data["tools"]]
    dupes = {n for n in names if names.count(n) > 1}
    if dupes:
        print(f"Duplicate tools: {sorted(dupes)}", file=sys.stderr)
        return 1
    cats = {c for s in data["sections"] for c in s["categories"]}
    orphans = [t["name"] for t in data["tools"] if t["category"] not in cats]
    if orphans:
        print(f"Tools with no section: {orphans}", file=sys.stderr)
        return 1

    stats = json.loads(STATS.read_text()) if STATS.exists() else {}
    text = build(data, stats)
    if "--check" in sys.argv:
        if not README.exists() or README.read_text() != text:
            print("README.md is out of date. Run: python scripts/build_readme.py", file=sys.stderr)
            return 1
        return 0
    README.write_text(text)
    listed = sum(1 for t in data["tools"] if t.get("status") == "listed")
    print(f"README.md written: {listed} listed, {len(names) - listed} in review")
    return 0


if __name__ == "__main__":
    sys.exit(main())
