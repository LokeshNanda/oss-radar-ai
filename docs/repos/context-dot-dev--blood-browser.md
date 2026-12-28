---
title: context-dot-dev/blood-browser
source: https://github.com/context-dot-dev/blood-browser
stars: 3920
category: Developer Tools
---

# context-dot-dev/blood-browser

- **URL**: https://github.com/context-dot-dev/blood-browser
- **Stars**: 3920
- **Language**: JavaScript
- **Category**: Developer Tools
- **Topics**: automation, blood, browser, cdp, headless-browser, mcp, playwright, puppeteer, selenium, web-scraping

## What it does
Blood Browser is a headless browser designed for web scraping and automation, built entirely in the Blood programming language. It allows users to retrieve HTML, take screenshots, and perform browser automation tasks without relying on Chromium or other external dependencies.

## Why it's interesting
Unlike traditional headless browsers like Chromium, Blood Browser is significantly lighter, using only 26 MB of disk space and 29 MB of memory to crawl 933 pages, which is 34 times less than Headless Chromium. It also claims to be faster, with benchmarks showing it can crawl the same number of pages in 3.8 seconds compared to 14.5 seconds for Headless Chromium.

## How it works
Blood Browser operates as a command-line interface (CLI) tool that can be invoked using `npx`. It supports various commands for scraping, automation, and integration with existing tools like Playwright, Puppeteer, and Selenium. The architecture is built around a minimalistic design that does not include a full browser engine, which contributes to its reduced resource consumption. However, it has not undergone a security audit, and its performance may vary on heavy web applications.

## Get started in 5 minutes
To quickly try Blood Browser, run the following command in your terminal:
```sh
npx -y @context-dot-dev/blood-browser html example.com
```
This command retrieves the HTML of the specified website without any installation required.

## Watch out for
Blood Browser is still in early development, and certain features like audio and video playback are not supported. It may also be blocked by websites that restrict bot access. Additionally, it has not been audited for security, so caution is advised when using it to browse untrusted sites.
