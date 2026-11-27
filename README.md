<div align="center">

# Awesome Scraping Tools

**The small open-source tools that sit around your scraper.**<br>
Recon, stealth, unblocking, API discovery, deobfuscation, cleaning and monitoring.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Tools](https://img.shields.io/badge/tools-48-blue.svg)](#contents)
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

## 1. Recon: what's protecting this site?

Work out which anti-bot vendor, CAPTCHA and tech stack you're up against before you write a line of scraper code.

### Anti-bot recon

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**Scrapfly Anti-bot Detector**](https://github.com/scrapfly/Antibot-Detector) | Chrome extension that flags which anti-bot vendor (Cloudflare, Akamai, DataDome, AWS WAF), CAPTCHA and fingerprinting tricks a page uses. First thing to run on a new target. | JavaScript | NPOSL-3.0 | ![stars](https://img.shields.io/github/stars/scrapfly/Antibot-Detector?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/scrapfly/Antibot-Detector?style=flat-square&label=) |

### Tech detection

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**webanalyze**](https://github.com/rverton/webanalyze) | Go port of Wappalyzer. CLI that detects a site's tech stack (CMS, frameworks, CDNs) in bulk. | Go | MIT | ![stars](https://img.shields.io/github/stars/rverton/webanalyze?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/rverton/webanalyze?style=flat-square&label=) |
| [**wappalyzergo**](https://github.com/projectdiscovery/wappalyzergo) | Wappalyzer-style tech fingerprinting as a Go library, easy to embed in pipelines. | Go | MIT | ![stars](https://img.shields.io/github/stars/projectdiscovery/wappalyzergo?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/projectdiscovery/wappalyzergo?style=flat-square&label=) |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 2. Test your setup

Fingerprint and bot-detection test pages. Point your scraper at these and see what leaks.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**CreepJS**](https://github.com/abrahamjuliot/creepjs) | Exposes leaks and lies in spoofed browser fingerprints. The standard benchmark for stealth setups (only the GitHub Pages deploy is official). | JavaScript | MIT | ![stars](https://img.shields.io/github/stars/abrahamjuliot/creepjs?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/abrahamjuliot/creepjs?style=flat-square&label=) |
| [**rebrowser-bot-detector**](https://github.com/rebrowser/rebrowser-bot-detector) | Modern tests for Puppeteer/Playwright automation leaks (Runtime.enable, CDP, sourceURL). | JavaScript | ? | ![stars](https://img.shields.io/github/stars/rebrowser/rebrowser-bot-detector?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/rebrowser/rebrowser-bot-detector?style=flat-square&label=) |
| [**Brotector**](https://github.com/kaliiiiiiiiii/brotector) | Aggressive webdriver/CDP detector. A good stress test for stealth browsers. | JavaScript | ? | ![stars](https://img.shields.io/github/stars/kaliiiiiiiiii/brotector?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/kaliiiiiiiiii/brotector?style=flat-square&label=) |
| [**BotD**](https://github.com/fingerprintjs/botd) | FingerprintJS's open-source client-side bot detection. Run your scraper against it to see what gets flagged. | TypeScript | MIT | ![stars](https://img.shields.io/github/stars/fingerprintjs/botd?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/fingerprintjs/botd?style=flat-square&label=) |
| [**FPScanner**](https://github.com/antoinevastel/fpscanner) | Self-hosted fingerprinting and bot detection library by Antoine Vastel. | JavaScript | MIT | ![stars](https://img.shields.io/github/stars/antoinevastel/fpscanner?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/antoinevastel/fpscanner?style=flat-square&label=) |
| [**TrackMe**](https://github.com/pagpeter/TrackMe) | The server behind tls.peet.ws. Echoes your TLS (JA3/JA4) and HTTP/2 fingerprint; self-hostable. | Go | ? | ![stars](https://img.shields.io/github/stars/pagpeter/TrackMe?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/pagpeter/TrackMe?style=flat-square&label=) |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 3. Look like a real browser

Match a real browser's TLS handshake, HTTP/2 settings and headers without running one.

> Need an actual browser? Stealth browsers, patched Playwright/Puppeteer and human-like input live in [awesome-scraping-browsers](https://github.com/The-Web-Scraping-Insider/awesome-scraping-browsers).

### TLS / HTTP impersonation

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**curl-impersonate**](https://github.com/lexiforest/curl-impersonate) | Patched curl that matches real browser TLS and HTTP/2 handshakes. The base layer most impersonation libraries build on. | C | MIT | ![stars](https://img.shields.io/github/stars/lexiforest/curl-impersonate?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/lexiforest/curl-impersonate?style=flat-square&label=) |
| [**curl_cffi**](https://github.com/lexiforest/curl_cffi) | requests-style Python client on curl-impersonate, with HTTP/2, HTTP/3, websockets and async. | Python | MIT | ![stars](https://img.shields.io/github/stars/lexiforest/curl_cffi?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/lexiforest/curl_cffi?style=flat-square&label=) |
| [**tls-client**](https://github.com/bogdanfinn/tls-client) | Go HTTP client with browser TLS profiles, plus Python and Node wrappers. | Go | ? | ![stars](https://img.shields.io/github/stars/bogdanfinn/tls-client?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/bogdanfinn/tls-client?style=flat-square&label=) |
| [**rnet**](https://github.com/0x676e67/rnet) | Python bindings for a fast Rust HTTP client with browser impersonation. | Rust/Python | ? | ![stars](https://img.shields.io/github/stars/0x676e67/rnet?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/0x676e67/rnet?style=flat-square&label=) |

### Headers & fingerprints

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**fingerprint-suite**](https://github.com/apify/fingerprint-suite) | Apify's header-generator, fingerprint-generator and fingerprint-injector, modelled on real traffic. | TypeScript | Apache-2.0 | ![stars](https://img.shields.io/github/stars/apify/fingerprint-suite?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/apify/fingerprint-suite?style=flat-square&label=) |
| [**BrowserForge**](https://github.com/daijro/browserforge) | Python reimplementation of fingerprint-suite. Realistic headers and fingerprints in about 0.1 ms. | Python | Apache-2.0 | ![stars](https://img.shields.io/github/stars/daijro/browserforge?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/daijro/browserforge?style=flat-square&label=) |
| [**fake-useragent**](https://github.com/fake-useragent/fake-useragent) | Up-to-date real-world user-agent strings, filterable by browser and OS. | Python | Apache-2.0 | ![stars](https://img.shields.io/github/stars/fake-useragent/fake-useragent?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/fake-useragent/fake-useragent?style=flat-square&label=) |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 4. Get past challenges

Self-hosted solvers for JS challenges and CAPTCHAs.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**FlareSolverr**](https://github.com/FlareSolverr/FlareSolverr) | Proxy server that solves Cloudflare JS challenges in a real browser and hands back cookies and HTML. | Python | MIT | ![stars](https://img.shields.io/github/stars/FlareSolverr/FlareSolverr?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/FlareSolverr/FlareSolverr?style=flat-square&label=) |
| [**Byparr**](https://github.com/ThePhaseless/Byparr) | Drop-in FlareSolverr alternative built on SeleniumBase and FastAPI. | Python | ? | ![stars](https://img.shields.io/github/stars/ThePhaseless/Byparr?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/ThePhaseless/Byparr?style=flat-square&label=) |
| [**ddddocr**](https://github.com/sml2h3/ddddocr) | Offline OCR for image and slider CAPTCHAs. No API keys. | Python | MIT | ![stars](https://img.shields.io/github/stars/sml2h3/ddddocr?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/sml2h3/ddddocr?style=flat-square&label=) |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 5. Proxies

Check, rotate and run your own proxy layer.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**mubeng**](https://github.com/mubeng/mubeng) | Fast proxy checker and IP rotator that runs as a local rotating proxy. | Go | Apache-2.0 | ![stars](https://img.shields.io/github/stars/mubeng/mubeng?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/mubeng/mubeng?style=flat-square&label=) |
| [**proxy-scraper-checker**](https://github.com/monosans/proxy-scraper-checker) | Scrapes and checks public HTTP, SOCKS4 and SOCKS5 proxies. Actively maintained. | Rust | MIT | ![stars](https://img.shields.io/github/stars/monosans/proxy-scraper-checker?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/monosans/proxy-scraper-checker?style=flat-square&label=) |
| [**proxy.py**](https://github.com/abhinavsingh/proxy.py) | Lightweight, pluggable proxy server. Handy for custom rotation or header logic. | Python | BSD-3 | ![stars](https://img.shields.io/github/stars/abhinavsingh/proxy.py?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/abhinavsingh/proxy.py?style=flat-square&label=) |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 6. Find the hidden API

Intercept traffic, then turn it into something you can call directly. Usually faster and more stable than parsing HTML.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**mitmproxy**](https://github.com/mitmproxy/mitmproxy) | Intercepting HTTPS proxy with Python scripting. The go-to for finding mobile and hidden APIs. | Python | MIT | ![stars](https://img.shields.io/github/stars/mitmproxy/mitmproxy?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/mitmproxy/mitmproxy?style=flat-square&label=) |
| [**HTTP Toolkit**](https://github.com/httptoolkit/httptoolkit) | GUI HTTPS debugger with one-click interception for browsers, Docker and Android. | TypeScript | AGPL-3.0 | ![stars](https://img.shields.io/github/stars/httptoolkit/httptoolkit?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/httptoolkit/httptoolkit?style=flat-square&label=) |
| [**mitmproxy2swagger**](https://github.com/alufers/mitmproxy2swagger) | Turns mitmproxy captures or HAR files into an OpenAPI spec of a site's hidden API. | Python | MIT | ![stars](https://img.shields.io/github/stars/alufers/mitmproxy2swagger?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/alufers/mitmproxy2swagger?style=flat-square&label=) |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 7. Reverse the JavaScript

Deobfuscate and unpack the scripts that generate tokens and sensor data.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**webcrack**](https://github.com/j4k0xb/webcrack) | Deobfuscates obfuscator.io output, unminifies, and unpacks webpack/browserify bundles. | TypeScript | MIT | ![stars](https://img.shields.io/github/stars/j4k0xb/webcrack?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/j4k0xb/webcrack?style=flat-square&label=) |
| [**synchrony**](https://github.com/relative/synchrony) | Cleaner and deobfuscator for javascript-obfuscator output. | TypeScript | ? | ![stars](https://img.shields.io/github/stars/relative/synchrony?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/relative/synchrony?style=flat-square&label=) |
| [**javascript-deobfuscator**](https://github.com/ben-sb/javascript-deobfuscator) | General-purpose deobfuscator behind deobfuscate.io. | TypeScript | ? | ![stars](https://img.shields.io/github/stars/ben-sb/javascript-deobfuscator?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/ben-sb/javascript-deobfuscator?style=flat-square&label=) |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 8. Extract & clean

Turn HTML into clean text, Markdown for LLMs, or structured fields.

### HTML to Markdown

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**mdream**](https://github.com/harlan-zw/mdream) | Zero-dependency, LLM-tuned HTML to Markdown converter with a crawler CLI. | TypeScript | MIT | ![stars](https://img.shields.io/github/stars/harlan-zw/mdream?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/harlan-zw/mdream?style=flat-square&label=) |
| [**html-to-markdown**](https://github.com/xberg-io/html-to-markdown) | Fast Rust converter with Python, Node, Go, PHP and WASM bindings. Extracts metadata too. | Rust | MIT | ![stars](https://img.shields.io/github/stars/xberg-io/html-to-markdown?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/xberg-io/html-to-markdown?style=flat-square&label=) |
| [**dom-to-semantic-markdown**](https://github.com/romansky/dom-to-semantic-markdown) | DOM to semantic Markdown optimised for LLMs, with a CLI. | TypeScript | MIT | ![stars](https://img.shields.io/github/stars/romansky/dom-to-semantic-markdown?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/romansky/dom-to-semantic-markdown?style=flat-square&label=) |
| [**Trafilatura**](https://github.com/adbar/trafilatura) | Extracts main text, metadata and comments; outputs text, Markdown, JSON or XML. | Python | Apache-2.0 | ![stars](https://img.shields.io/github/stars/adbar/trafilatura?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/adbar/trafilatura?style=flat-square&label=) |
| [**Readability.js**](https://github.com/mozilla/readability) | Mozilla's article extractor, the engine behind Firefox Reader View. | JavaScript | Apache-2.0 | ![stars](https://img.shields.io/github/stars/mozilla/readability?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/mozilla/readability?style=flat-square&label=) |

### Parsing & cleaning

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**extruct**](https://github.com/scrapinghub/extruct) | Pulls JSON-LD, microdata, OpenGraph and RDFa out of HTML. Often the easiest data on the page. | Python | BSD-3 | ![stars](https://img.shields.io/github/stars/scrapinghub/extruct?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/scrapinghub/extruct?style=flat-square&label=) |
| [**price-parser**](https://github.com/scrapinghub/price-parser) | Extracts amount and currency from messy price strings. | Python | BSD-3 | ![stars](https://img.shields.io/github/stars/scrapinghub/price-parser?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/scrapinghub/price-parser?style=flat-square&label=) |
| [**dateparser**](https://github.com/scrapinghub/dateparser) | Parses human dates in 200+ languages ("2 days ago", "le 3 mars"). | Python | BSD-3 | ![stars](https://img.shields.io/github/stars/scrapinghub/dateparser?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/scrapinghub/dateparser?style=flat-square&label=) |
| [**chompjs**](https://github.com/Nykakin/chompjs) | Parses JavaScript objects inside <script> tags into Python dicts. | Python | MIT | ![stars](https://img.shields.io/github/stars/Nykakin/chompjs?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/Nykakin/chompjs?style=flat-square&label=) |
| [**html-text**](https://github.com/zytedata/html-text) | Clean, whitespace-aware text extraction from HTML. | Python | MIT | ![stars](https://img.shields.io/github/stars/zytedata/html-text?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/zytedata/html-text?style=flat-square&label=) |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 9. Crawl, run & monitor

Add-ons for running crawls politely and keeping them healthy.

### Crawl helpers

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**Protego**](https://github.com/scrapy/protego) | Modern robots.txt parser with wildcards, crawl-delay and sitemaps. | Python | BSD-3 | ![stars](https://img.shields.io/github/stars/scrapy/protego?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/scrapy/protego?style=flat-square&label=) |
| [**ultimate-sitemap-parser**](https://github.com/GateNLP/ultimate-sitemap-parser) | Finds and parses every sitemap on a site, including nested and gzipped ones. | Python | ? | ![stars](https://img.shields.io/github/stars/GateNLP/ultimate-sitemap-parser?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/GateNLP/ultimate-sitemap-parser?style=flat-square&label=) |

### Scrapy add-ons

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**scrapy-playwright**](https://github.com/scrapy-plugins/scrapy-playwright) | Render JavaScript pages inside Scrapy spiders with Playwright. | Python | BSD-3 | ![stars](https://img.shields.io/github/stars/scrapy-plugins/scrapy-playwright?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/scrapy-plugins/scrapy-playwright?style=flat-square&label=) |
| [**scrapy-impersonate**](https://github.com/jxlil/scrapy-impersonate) | Scrapy download handler that uses curl_cffi for TLS impersonation. | Python | ? | ![stars](https://img.shields.io/github/stars/jxlil/scrapy-impersonate?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/jxlil/scrapy-impersonate?style=flat-square&label=) |
| [**scrapy-rotating-proxies**](https://github.com/TeamHG-Memex/scrapy-rotating-proxies) | Rotates proxies and benches dead ones automatically. | Python | MIT | ![stars](https://img.shields.io/github/stars/TeamHG-Memex/scrapy-rotating-proxies?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/TeamHG-Memex/scrapy-rotating-proxies?style=flat-square&label=) |
| [**Spidermon**](https://github.com/scrapinghub/spidermon) | Monitoring and data validation for Scrapy spiders, with alerts. | Python | BSD-3 | ![stars](https://img.shields.io/github/stars/scrapinghub/spidermon?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/scrapinghub/spidermon?style=flat-square&label=) |
| [**ScrapydWeb**](https://github.com/my8100/scrapydweb) | Web UI for managing Scrapyd clusters, schedules and logs. | Python | GPL-3.0 | ![stars](https://img.shields.io/github/stars/my8100/scrapydweb?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/my8100/scrapydweb?style=flat-square&label=) |

### Monitoring

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**changedetection.io**](https://github.com/dgtlmoon/changedetection.io) | Self-hosted page change monitoring with browser steps and alerts. | Python | Apache-2.0 | ![stars](https://img.shields.io/github/stars/dgtlmoon/changedetection.io?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/dgtlmoon/changedetection.io?style=flat-square&label=) |

<div align="right"><a href="#contents">↑ back to top</a></div>

## 10. Dev utilities

Small things that save time every day.

| Tool | What it does | Lang | Licence | Stars | Last commit |
|---|---|---|---|---:|---|
| [**curlconverter**](https://github.com/curlconverter/curlconverter) | Turns a DevTools 'Copy as cURL' into Python, Node, Go and more. | TypeScript | MIT | ![stars](https://img.shields.io/github/stars/curlconverter/curlconverter?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/curlconverter/curlconverter?style=flat-square&label=) |
| [**SelectorGadget**](https://github.com/cantino/selectorgadget) | Point-and-click CSS selector finder. Old, still useful. | JavaScript | MIT | ![stars](https://img.shields.io/github/stars/cantino/selectorgadget?style=flat-square&label=%E2%98%85&color=555) | ![last commit](https://img.shields.io/github/last-commit/cantino/selectorgadget?style=flat-square&label=) |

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

## Stay in the loop

Get one useful scraping tool, technique or AMA insight in your inbox every week:
**[Subscribe to The Web Scraping Insider →](https://thewebscrapinginsider.beehiiv.com)**

---

<sub>Licensed [CC0](LICENSE). Generated from `data/tools.yml` by `scripts/build_readme.py`; stats refreshed weekly by `scripts/update_stats.py`.</sub>
