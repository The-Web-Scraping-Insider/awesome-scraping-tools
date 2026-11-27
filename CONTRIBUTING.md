# Contributing

Thanks for helping. This list stays useful by staying focused, so please read this before opening a PR.

## What gets in

A tool belongs here if it is:

- **A helper, not a framework.** Add-ons, utilities, extensions, test pages, CLIs and small libraries that sit around a scraper. Full frameworks and core HTTP/parsing libraries (Scrapy, Playwright, BeautifulSoup, requests…) are out.
- **Open source or source-available,** with a licence in the repo.
- **Alive.** A commit in the last 18 months, or clearly still working. Archived repos get removed.
- **Focused.** Does one job well, and the README lets someone try it in about five minutes.
- **Not a paid service in disguise.** Open-core is fine if the open part is useful on its own.

## How to add a tool

1. Add an entry to [`data/tools.yml`](data/tools.yml) under the right category:

   ```yaml
   - {name: my-tool, category: Proxy tools, repo: owner/my-tool, lang: Go, license: MIT, status: listed, desc: "One sentence on what it does and why a scraper would care."}
   ```

2. Run `python scripts/build_readme.py` to regenerate the README (needs `pip install pyyaml`).
3. Open a PR with both files. One tool per PR, please.

## Writing the description

- One sentence, two at most. Say what it does, then why it helps when scraping.
- No marketing words ("blazing", "ultimate", "best").
- If it's yours, say so in the PR. That's fine.

## Stale tools

Stars and last-commit dates are refreshed every Monday by a GitHub Action. Anything showing 🔴 (no commit in 18 months) or 🗄️ (archived) gets a look at the next review: if it still works it stays, otherwise it moves to `status: review`.

## Removing or updating

Spotted a dead link, an archived repo or a wrong licence? Open an issue or PR. Use `status: review` to hide an entry without deleting it.
