<div align="center">

# Awesome Scraping Tools

**The small open-source tools that sit around your scraper.**<br>
Recon, stealth, unblocking, API discovery, deobfuscation, cleaning and monitoring.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Tools](https://img.shields.io/badge/tools-69-blue.svg)](#contents)
[![Newsletter](https://img.shields.io/badge/newsletter-Web%20Scraping%20Insider-orange.svg)](https://thewebscrapinginsider.beehiiv.com)

</div>

---

This is **not** another list of scraping frameworks. You already know Scrapy, Playwright and BeautifulSoup.
This list is for the add-ons, utilities, browser extensions, test pages and CLIs that make those frameworks work on real-world sites:
working out what's blocking you, looking like a real browser, finding the API behind the page, and turning what you get into clean data.

Every entry is free and open source (or source-available, and marked so). Entries are grouped in the order you'd usually reach for them on a new target.

**Last commit** is refreshed weekly from GitHub: 🟢 within 6 months · 🟡 6–18 months · 🔴 over 18 months · 🗄️ archived.
Old doesn't always mean broken (small, finished tools can go quiet), but anti-bot tooling ages fast, so check before you rely on it.

> Maintained by the team behind [The Web Scraping Insider](https://thewebscrapinginsider.beehiiv.com). A new tool gets featured in the newsletter most weeks.

## Contents

- [1. Recon: what's protecting this site?](#1-recon-whats-protecting-this-site)
- [2. Test your setup](#2-test-your-setup)
- [3. Look like a real browser](#3-look-like-a-real-browser)
- [4. Get past challenges](#4-get-past-challenges)
- [5. Proxies](#5-proxies)
- [6. Find the hidden API](#6-find-the-hidden-api)
- [7. Reverse the JavaScript](#7-reverse-the-javascript)
- [8. Extract & clean](#8-extract--clean)
- [9. Crawl, run & monitor](#9-crawl-run--monitor)
- [10. Dev utilities](#10-dev-utilities)
- [Not on this list (on purpose)](#not-on-this-list-on-purpose)
- [Contributing](#contributing)
- [Are you listed? Add the badge](#are-you-listed-add-the-badge)

## 1. Recon: what's protecting this site?

Work out which anti-bot vendor, CAPTCHA and tech stack you're up against before you write a line of scraper code.

### Anti-bot recon

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**Scrapfly Anti-bot Detector**](https://github.com/scrapfly/Antibot-Detector) | Chrome extension that flags which anti-bot vendor (Cloudflare, Akamai, DataDome, AWS WAF), CAPTCHA and fingerprinting tricks a page uses. First thing to run on a new target. | JavaScript | NPOSL-3.0 | ⭐ 650 | 🟢 Nov 2026 |
| [**wafw00f**](https://github.com/EnableSecurity/wafw00f) | CLI that identifies the web application firewall in front of a site, such as Cloudflare, Imperva or PerimeterX. It can send attack-like requests when a normal one is inconclusive, so get permission before using it on a site you do not own. | Python | BSD-3 | ⭐ 6.6k | 🟢 Dec 2026 |

### Tech detection

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**webanalyze**](https://github.com/rverton/webanalyze) | Go port of Wappalyzer. CLI that detects a site's tech stack (CMS, frameworks, CDNs) in bulk. | Go | MIT | ⭐ 1.2k | 🟢 Sep 2026 |
| [**wappalyzergo**](https://github.com/projectdiscovery/wappalyzergo) | Wappalyzer-style tech fingerprinting as a Go library, easy to embed in pipelines. | Go | MIT | ⭐ 1.1k | 🟢 Dec 2026 |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 2. Test your setup

Fingerprint and bot-detection test pages. Point your scraper at these and see what leaks.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**CreepJS**](https://github.com/abrahamjuliot/creepjs) | Exposes leaks and lies in spoofed browser fingerprints. The standard benchmark for stealth setups (only the GitHub Pages deploy is official). | JavaScript | MIT | ⭐ 2.6k | 🟢 Jun 2026 |
| [**rebrowser-bot-detector**](https://github.com/rebrowser/rebrowser-bot-detector) | Modern tests for Puppeteer/Playwright automation leaks (Runtime.enable, CDP, sourceURL). | JavaScript | ? | ⭐ 171 | 🟢 Oct 2026 |
| [**Brotector**](https://github.com/kaliiiiiiiiii/brotector) | Aggressive webdriver/CDP detector. A good stress test for stealth browsers. | JavaScript | MIT | ⭐ 283 | 🗄️ Archived |
| [**BotD**](https://github.com/fingerprintjs/botd) | FingerprintJS's open-source client-side bot detection. Run your scraper against it to see what gets flagged. | TypeScript | MIT | ⭐ 1.5k | 🟢 Nov 2026 |
| [**FPScanner**](https://github.com/antoinevastel/fpscanner) | Self-hosted fingerprinting and bot detection library by Antoine Vastel. | JavaScript | MIT | ⭐ 807 | 🟢 Aug 2026 |
| [**bot-signal**](https://github.com/okasi/bot-signal) | Bot detection library with a live demo page that checks for headless Chrome, Playwright/Puppeteer/Selenium artifacts, CDP leaks and robotic input. Useful for seeing which checks your setup fails. | TypeScript | MIT | ⭐ 473 | 🟢 Dec 2026 |
| [**TrackMe**](https://github.com/pagpeter/TrackMe) | The server behind tls.peet.ws. Echoes your TLS (JA3/JA4) and HTTP/2 fingerprint; self-hostable. | Go | GPL-3.0 | ⭐ 490 | 🟢 Dec 2026 |
| [**fingerproxy**](https://github.com/wi1dcard/fingerproxy) | Self-hosted HTTPS reverse proxy that computes JA3, JA4 and Akamai HTTP/2 fingerprints for each request and passes them to a backend as headers. Put it in front of a test endpoint to see exactly what your client sends. | Go | Apache-2.0 | ⭐ 348 | 🟢 Oct 2026 |
| [**Finch**](https://github.com/0x4D31/finch) | Fingerprint-aware TLS reverse proxy. Its echo mode returns your JA3, JA4, JA4H and HTTP/2 fingerprints as JSON, so you can self-host a check of what your client sends. | Go | Apache-2.0 | ⭐ 324 | 🟢 Oct 2026 |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 3. Look like a real browser

Match a real browser's TLS handshake, HTTP/2 settings and headers without running one.

> Need an actual browser? Stealth browsers, patched Playwright/Puppeteer and human-like input live in [awesome-scraping-browsers](https://github.com/The-Web-Scraping-Insider/awesome-scraping-browsers).

### TLS / HTTP impersonation

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**curl-impersonate**](https://github.com/lexiforest/curl-impersonate) | Patched curl that matches real browser TLS and HTTP/2 handshakes. The base layer most impersonation libraries build on. | C | MIT | ⭐ 3k | 🟢 Dec 2026 |
| [**curl_cffi**](https://github.com/lexiforest/curl_cffi) | requests-style Python client on curl-impersonate, with HTTP/2, HTTP/3, websockets and async. | Python | MIT | ⭐ 7k | 🟢 Dec 2026 |
| [**tls-client**](https://github.com/bogdanfinn/tls-client) | Go HTTP client with browser TLS profiles, plus Python and Node wrappers. | Go | BSD-3-Clause | ⭐ 2k | 🟢 Dec 2026 |
| [**rnet**](https://github.com/0x676e67/rnet) | Python bindings for a fast Rust HTTP client with browser impersonation. | Rust/Python | Apache-2.0 | ⭐ 1.6k | 🟢 Dec 2026 |
| [**impit**](https://github.com/apify/impit) | Rust HTTP client from Apify with patched rustls that matches Chrome and Firefox TLS and HTTP/2/3 fingerprints. Ships Node and Python bindings, so you get impersonation without curl. | Rust/Node/Python | Apache-2.0 | ⭐ 680 | 🟢 Dec 2026 |
| [**httpcloak**](https://github.com/sardanioss/httpcloak) | Go HTTP client that copies Chrome, Firefox and Safari TLS (JA3/JA4), HTTP/2 settings and header order, with HTTP/3, sessions and proxy support. A newer alternative to tls-client. | Go | MIT | ⭐ 1.4k | 🟢 Nov 2026 |
| [**primp**](https://github.com/deedy5/primp) | Python HTTP client built in Rust that copies the TLS and HTTP/2 fingerprints of Chrome, Safari, Edge, Firefox or Opera. Pick a browser and OS profile, or a random one. | Rust/Python | MIT | ⭐ 654 | 🟢 Dec 2026 |
| [**wreq-js**](https://github.com/sqdshguy/wreq-js) | Node.js HTTP client with Chrome and Firefox TLS and HTTP/2 fingerprints, cookie sessions, proxies and WebSockets. Lets JavaScript scrapers match a browser handshake without launching one. | TypeScript/Rust | MIT | ⭐ 477 | 🟢 Dec 2026 |
| [**impers**](https://github.com/lexiforest/impers) | Node.js binding to curl-impersonate from the curl_cffi author, with sessions, WebSockets and HTTP/3. Brings curl_cffi-style impersonation to JavaScript scrapers; still alpha. | TypeScript | MIT | ⭐ 175 | 🟢 Dec 2026 |

### Headers & fingerprints

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**fingerprint-suite**](https://github.com/apify/fingerprint-suite) | Apify's header-generator, fingerprint-generator and fingerprint-injector, modelled on real traffic. | TypeScript | Apache-2.0 | ⭐ 2.7k | 🟢 Dec 2026 |
| [**BrowserForge**](https://github.com/daijro/browserforge) | Python reimplementation of fingerprint-suite. Realistic headers and fingerprints in about 0.1 ms. | Python | Apache-2.0 | ⭐ 1.4k | 🟢 Dec 2026 |
| [**fake-useragent**](https://github.com/fake-useragent/fake-useragent) | Up-to-date real-world user-agent strings, filterable by browser and OS. | Python | Apache-2.0 | ⭐ 4k | 🗄️ Archived |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 4. Get past challenges

Self-hosted solvers for JS challenges and CAPTCHAs.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**FlareSolverr**](https://github.com/FlareSolverr/FlareSolverr) | Proxy server that solves Cloudflare JS challenges in a real browser and hands back cookies and HTML. | Python | MIT | ⭐ 16.5k | 🟢 Oct 2026 |
| [**Byparr**](https://github.com/ThePhaseless/Byparr) | Drop-in FlareSolverr alternative built on SeleniumBase and FastAPI. | Python | GPL-3.0 | ⭐ 2.2k | 🟢 Dec 2026 |
| [**ddddocr**](https://github.com/sml2h3/ddddocr) | Offline OCR for image and slider CAPTCHAs. No API keys. | Python | MIT | ⭐ 15k | 🟡 Mar 2026 |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 5. Proxies

Check, rotate and run your own proxy layer.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**mubeng**](https://github.com/mubeng/mubeng) | Fast proxy checker and IP rotator that runs as a local rotating proxy. | Go | Apache-2.0 | ⭐ 2.8k | 🟢 Sep 2026 |
| [**proxy-scraper-checker**](https://github.com/monosans/proxy-scraper-checker) | Scrapes and checks public HTTP, SOCKS4 and SOCKS5 proxies. Actively maintained. | Rust | MIT | ⭐ 1.4k | 🟢 Dec 2026 |
| [**Rota**](https://github.com/alpkeskin/rota) | Self-hosted rotating proxy server with health checks, rotation strategies and a web dashboard. Point your scraper at one endpoint and let it manage the pool. | Go | Apache-2.0 | ⭐ 785 | 🟢 Dec 2026 |
| [**proxy.py**](https://github.com/abhinavsingh/proxy.py) | Lightweight, pluggable proxy server. Handy for custom rotation or header logic. | Python | BSD-3 | ⭐ 3.6k | 🔴 Mar 2025 |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 6. Find the hidden API

Intercept traffic, then turn it into something you can call directly. Usually faster and more stable than parsing HTML.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**mitmproxy**](https://github.com/mitmproxy/mitmproxy) | Intercepting HTTPS proxy with Python scripting. The go-to for finding mobile and hidden APIs. | Python | MIT | ⭐ 47.8k | 🟢 Dec 2026 |
| [**HTTP Toolkit**](https://github.com/httptoolkit/httptoolkit) | GUI HTTPS debugger with one-click interception for browsers, Docker and Android. | TypeScript | AGPL-3.0 | ⭐ 3.7k | 🟡 Feb 2026 |
| [**mitmproxy2swagger**](https://github.com/alufers/mitmproxy2swagger) | Turns mitmproxy captures or HAR files into an OpenAPI spec of a site's hidden API. | Python | MIT | ⭐ 9.8k | 🟢 Jun 2026 |
| [**Reverse API Engineer**](https://github.com/kalil0321/reverse-api-engineer) | Records browser traffic (manually or via an AI coding agent) and generates a typed client for the endpoints a site actually calls. Python, TypeScript, Go and other output languages. | Python | MIT | ⭐ 6.6k | 🟢 Dec 2026 |
| [**Vespasian**](https://github.com/praetorian-inc/vespasian) | Crawls a site in a headless browser, or imports HAR, Burp or mitmproxy captures, and generates OpenAPI, GraphQL SDL or WSDL specs for the endpoints it saw. A quick map of a site's hidden API. | Go | Apache-2.0 | ⭐ 146 | 🟢 Dec 2026 |
| [**Spectral**](https://github.com/spectral-mcp/spectral) | Captures a web or mobile app's traffic via a Chrome extension or MITM proxy and uses an LLM to label each call, then generates OpenAPI/GraphQL specs and callable tools. Works with local models through Ollama. | Python | MIT | ⭐ 126 | 🟡 Mar 2026 |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 7. Reverse the JavaScript

Deobfuscate and unpack the scripts that generate tokens and sensor data.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**webcrack**](https://github.com/j4k0xb/webcrack) | Deobfuscates obfuscator.io output, unminifies, and unpacks webpack/browserify bundles. | TypeScript | MIT | ⭐ 3.1k | 🟢 Dec 2026 |
| [**synchrony**](https://github.com/relative/synchrony) | Cleaner and deobfuscator for javascript-obfuscator output. | TypeScript | GPL-3.0 | ⭐ 1.3k | 🟢 Jul 2026 |
| [**javascript-deobfuscator**](https://github.com/ben-sb/javascript-deobfuscator) | General-purpose deobfuscator behind deobfuscate.io. | TypeScript | Apache-2.0 | ⭐ 1.2k | 🟡 Jul 2025 |
| [**REstringer**](https://github.com/HumanSecurity/restringer) | Detects the obfuscation type and applies 40+ safe and sandboxed passes to recover strings and simplify control flow. Useful on anti-bot scripts that webcrack does not fully unpack. | JavaScript | MIT | ⭐ 627 | 🟡 Dec 2025 |
| [**wakaru**](https://github.com/pionxzh/wakaru) | Splits webpack, esbuild, Browserify and Metro bundles into modules and rewrites minified or transpiled code as modern JavaScript. Helps when tracing how a site builds its API requests. | Rust | Apache-2.0 | ⭐ 1.1k | 🟢 Dec 2026 |
| [**humanify**](https://github.com/jehna/humanify) | Uses an LLM (OpenAI, Anthropic, Gemini or a local Ollama model) to suggest readable names for minified variables and functions, then renames them at the AST level so the code still runs the same. Run it after webcrack to make anti-bot scripts easier to read. | Rust | MIT | ⭐ 3.3k | 🟢 Nov 2026 |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 8. Extract & clean

Turn HTML into clean text, Markdown for LLMs, or structured fields.

### HTML to Markdown

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**mdream**](https://github.com/harlan-zw/mdream) | Zero-dependency, LLM-tuned HTML to Markdown converter with a crawler CLI. | TypeScript | MIT | ⭐ 1k | 🟢 Dec 2026 |
| [**html-to-markdown**](https://github.com/xberg-io/html-to-markdown) | Fast Rust converter with Python, Node, Go, PHP and WASM bindings. Extracts metadata too. | Rust | MIT | ⭐ 906 | 🟢 Dec 2026 |
| [**dom-to-semantic-markdown**](https://github.com/romansky/dom-to-semantic-markdown) | DOM to semantic Markdown optimised for LLMs, with a CLI. | TypeScript | MIT | ⭐ 1k | 🔴 May 2025 |
| [**html-to-markdown (Go)**](https://github.com/JohannesKaufmann/html-to-markdown) | Go library and CLI that converts HTML, or whole pages, to clean Markdown with plugin rules. Handy for Go scrapers feeding pages to LLMs. | Go | MIT | ⭐ 3.9k | 🟢 Dec 2026 |
| [**Trafilatura**](https://github.com/adbar/trafilatura) | Extracts main text, metadata and comments; outputs text, Markdown, JSON or XML. | Python | Apache-2.0 | ⭐ 7.4k | 🟢 Dec 2026 |
| [**Readability.js**](https://github.com/mozilla/readability) | Mozilla's article extractor, the engine behind Firefox Reader View. | JavaScript | Apache-2.0 | ⭐ 11.6k | 🟢 Jul 2026 |
| [**Defuddle**](https://github.com/kepano/defuddle) | Strips sidebars, headers, footers and comments from a page and returns the main content as clean HTML or Markdown. Runs in the browser, in Node.js or as a CLI. | TypeScript | MIT | ⭐ 10.5k | 🟢 Dec 2026 |
| [**curl.md**](https://github.com/wevm/curl.md) | Turns a URL into clean Markdown with menus and cookie banners stripped, as a CLI, TypeScript SDK or MCP server. Self-hostable; the hosted version has a free hourly quota. | TypeScript | MIT | ⭐ 296 | 🟢 Dec 2026 |

### Parsing & cleaning

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**extruct**](https://github.com/scrapinghub/extruct) | Pulls JSON-LD, microdata, OpenGraph and RDFa out of HTML. Often the easiest data on the page. | Python | BSD-3 | ⭐ 992 | 🟢 Oct 2026 |
| [**price-parser**](https://github.com/scrapinghub/price-parser) | Extracts amount and currency from messy price strings. | Python | BSD-3 | ⭐ 355 | 🟢 Nov 2026 |
| [**dateparser**](https://github.com/scrapinghub/dateparser) | Parses human dates in 200+ languages ("2 days ago", "le 3 mars"). | Python | BSD-3 | ⭐ 2.9k | 🟢 Dec 2026 |
| [**chompjs**](https://github.com/Nykakin/chompjs) | Parses JavaScript objects inside <script> tags into Python dicts. | Python | MIT | ⭐ 223 | 🟢 Oct 2026 |
| [**html-text**](https://github.com/zytedata/html-text) | Clean, whitespace-aware text extraction from HTML. | Python | MIT | ⭐ 20 | 🟢 Dec 2026 |
| [**Lightfeed Extractor**](https://github.com/lightfeed/extractor) | TypeScript library that converts HTML to cleaned Markdown and extracts fields into a Zod schema with any LangChain chat model. Useful when writing selectors for every layout is not worth it. | TypeScript | Apache-2.0 | ⭐ 324 | 🟢 Jun 2026 |
| [**LLM Scraper**](https://github.com/mishushakov/llm-scraper) | Takes a Playwright page and returns typed data that matches a Zod or JSON schema, using an LLM on its HTML, Markdown, text or a screenshot. It can also generate reusable extraction code, so you do not pay for an LLM call on every page. | TypeScript | MIT | ⭐ 7k | 🟢 Oct 2026 |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 9. Crawl, run & monitor

Add-ons for running crawls politely and keeping them healthy.

### Crawl helpers

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**Protego**](https://github.com/scrapy/protego) | Modern robots.txt parser with wildcards, crawl-delay and sitemaps. | Python | BSD-3 | ⭐ 101 | 🟢 Dec 2026 |
| [**ultimate-sitemap-parser**](https://github.com/GateNLP/ultimate-sitemap-parser) | Finds and parses every sitemap on a site, including nested and gzipped ones. | Python | GPL-3.0 | ⭐ 259 | 🟢 Nov 2026 |

### Scrapy add-ons

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**scrapy-playwright**](https://github.com/scrapy-plugins/scrapy-playwright) | Render JavaScript pages inside Scrapy spiders with Playwright. | Python | BSD-3 | ⭐ 1.5k | 🟢 Dec 2026 |
| [**scrapy-impersonate**](https://github.com/jxlil/scrapy-impersonate) | Scrapy download handler that uses curl_cffi for TLS impersonation. | Python | MIT | ⭐ 244 | 🟢 Nov 2026 |
| [**scrapy-rotating-proxies**](https://github.com/TeamHG-Memex/scrapy-rotating-proxies) | Rotates proxies and benches dead ones automatically. | Python | MIT | ⭐ 771 | 🟡 Apr 2026 |
| [**Spidermon**](https://github.com/scrapinghub/spidermon) | Monitoring and data validation for Scrapy spiders, with alerts. | Python | BSD-3 | ⭐ 564 | 🟢 Oct 2026 |
| [**ScrapydWeb**](https://github.com/my8100/scrapydweb) | Web UI for managing Scrapyd clusters, schedules and logs. | Python | GPL-3.0 | ⭐ 3.4k | 🔴 Feb 2025 |

### Monitoring

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**changedetection.io**](https://github.com/dgtlmoon/changedetection.io) | Self-hosted page change monitoring with browser steps and alerts. | Python | Apache-2.0 | ⭐ 36.6k | 🟢 Dec 2026 |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 10. Dev utilities

Small things that save time every day.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**curlconverter**](https://github.com/curlconverter/curlconverter) | Turns a DevTools 'Copy as cURL' into Python, Node, Go and more. | TypeScript | MIT | ⭐ 8.2k | 🟢 Dec 2026 |
| [**SelectorGadget**](https://github.com/cantino/selectorgadget) | Point-and-click CSS selector finder. Old, still useful. | JavaScript | MIT | ⭐ 1.1k | 🟡 May 2026 |

<div align="right"><a href="#contents">↑ back to top</a></div>

## Not on this list (on purpose)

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

## Are you listed? Add the badge

If your project is on this list, show it off in your README:

[![Listed in Awesome Scraping Tools](https://img.shields.io/badge/listed%20in-Awesome%20Scraping%20Tools-2F64F7?labelColor=111A2D)](https://github.com/The-Web-Scraping-Insider/awesome-scraping-tools)

**Markdown**

```markdown
[![Listed in Awesome Scraping Tools](https://img.shields.io/badge/listed%20in-Awesome%20Scraping%20Tools-2F64F7?labelColor=111A2D)](https://github.com/The-Web-Scraping-Insider/awesome-scraping-tools)
```

**HTML**

```html
<a href="https://github.com/The-Web-Scraping-Insider/awesome-scraping-tools"><img src="https://img.shields.io/badge/listed%20in-Awesome%20Scraping%20Tools-2F64F7?labelColor=111A2D" alt="Listed in Awesome Scraping Tools"></a>
```

<sub>Prefer a bigger badge? Add <code>&amp;style=for-the-badge</code> to the image URL.</sub>

## Stay in the loop

Get one useful scraping tool, technique or AMA insight in your inbox every week:
**[Subscribe to The Web Scraping Insider →](https://thewebscrapinginsider.beehiiv.com)**

---

<sub>Licensed [CC0](LICENSE). Generated from `data/tools.yml` by `scripts/build_readme.py`; stats refreshed weekly by `scripts/update_stats.py`.</sub>

<!-- ORG-FOOTER:START - generated from shared/org.yml (canonical copy in The-Web-Scraping-Insider/.github); don't edit here -->

---

<div align="center">

### More from [The Web Scraping Insider](https://github.com/The-Web-Scraping-Insider)

| Project | What it is |
|---|---|
| [**Awesome Web Scraping Skills**](https://github.com/The-Web-Scraping-Insider/awesome-web-scraping-skills) | Agent Skills that teach AI agents to scrape, ranked daily |
| [**Awesome Web Scraping MCP Servers**](https://github.com/The-Web-Scraping-Insider/awesome-web-scraping-mcp-servers) | MCP servers for fetching pages, driving browsers and extracting data, ranked daily |
| [**Web Scraping Expert AMAs**](https://github.com/The-Web-Scraping-Insider/web-scraping-expert-amas) | Transcripts and a Q&A dataset from our expert AMAs on r/WebScrapingInsider |

📬 [Newsletter](https://thewebscrapinginsider.beehiiv.com?utm_source=awesome-scraping-tools&utm_medium=github&utm_campaign=org-footer) · 💬 [r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/) · 🧭 [Hub](https://scrapeops.io/web-scraping-insider/?utm_source=awesome-scraping-tools&utm_medium=github&utm_campaign=org-footer) · 🐙 [All our repos](https://github.com/The-Web-Scraping-Insider)

<sub>Built and maintained by the team at <a href="https://scrapeops.io/?utm_source=awesome-scraping-tools&utm_medium=github&utm_campaign=org-footer">ScrapeOps</a>.</sub>

</div>

<!-- ORG-FOOTER:END -->
