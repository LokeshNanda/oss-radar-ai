# 📡 Open Source Radar AI

**AI-curated radar of GitHub's hottest new repositories — analyzed, categorized, and published automatically every week.**

[![Open Source Radar](https://github.com/LokeshNanda/oss-radar-ai/actions/workflows/trending.yml/badge.svg)](https://github.com/LokeshNanda/oss-radar-ai/actions/workflows/trending.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Live site](https://img.shields.io/badge/Live%20site-oss--radar--ai-blue)](https://lokeshnanda.github.io/oss-radar-ai/)

👉 **Read this week's radar: [lokeshnanda.github.io/oss-radar-ai](https://lokeshnanda.github.io/oss-radar-ai/)**
📶 Subscribe: [RSS feed](https://lokeshnanda.github.io/oss-radar-ai/feed.xml) · Build on it: [JSON API](https://lokeshnanda.github.io/oss-radar-ai/api/latest.json)

Every Monday, this project finds the most-starred repositories created on GitHub in the last 7 days, generates an honest developer-focused breakdown of each one with an LLM (what it does, why it's interesting, how it works, how to try it, what to watch out for), and publishes everything as a static site — with zero manual steps.

---

## 📡 This week's radar

<!-- RADAR:START -->
_Week of 2026-12-21_

- [`walidboulanouar/freefall`](https://github.com/walidboulanouar/freefall) — The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voice + screen agent for macOS that works with any model. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/walidboulanouar--freefall/))
- [`anthropics/rattle`](https://github.com/anthropics/rattle) ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/anthropics--rattle/))
- [`the-shop/mitnc`](https://github.com/the-shop/mitnc) — MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for everyone except Anthropic, PBC ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/the-shop--mitnc/))
- [`jonathanmuller/NoModem`](https://github.com/jonathanmuller/NoModem) — LTE on a $5 ESP32-S3: no modem chip, no SIM card. The Wi-Fi radio becomes a software-defined LTE phone with a SoftSIM, real IP, UDP and TCP sockets. Includes a receive-only cell scanner. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/jonathanmuller--nomodem/))
- [`saadkamal/opensky`](https://github.com/saadkamal/opensky) — The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your desktop by voice or text with ChatGPT or Gemini Live, or run offline with Ollama and Whisper. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/saadkamal--opensky/))
- [`azakhary/humanoit`](https://github.com/azakhary/humanoit) — Open-source 3D character editor for body and face sculpting, strand-based hair grooming, garment design and animation. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/azakhary--humanoit/))
- [`lymvista/DeskDive`](https://github.com/lymvista/DeskDive) — Open-source ~10-14 MB Rust alternative to OpenAI Skydive for Linux, Windows & macOS. <6 ms capture, DeepSeek / Gemini Live / Ollama / any model + stdio MCP. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/lymvista--deskdive/))
- [`GuangYiDing/OPPO-Pad-Mini-macOS-Release`](https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release) — Native macOS 27.3 on OPPO Pad Mini (OPD2515, 8.8-inch 2.5K 144Hz OLED) with iPadOS-grade touch UX, boot images & dual-boot guides ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/guangyiding--oppo-pad-mini-macos-release/))
- [`Bndrwe/bob`](https://github.com/Bndrwe/bob) — 3D modeling, animation and photoreal rendering for AI agents. 189x faster than Blender on average across 31 benchmark parts. One 1.22 MB file, no dependencies. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/bndrwe--bob/))
- [`SirilLM/siri-llm`](https://github.com/SirilLM/siri-llm) — Siri 大模型：把 Siri 的通用问答和画图改成你自己的大模型 ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/sirillm--siri-llm/))
<!-- RADAR:END -->

---

## ⚙️ How it works

```mermaid
flowchart LR
    A[GitHub Search API<br/>top new repos of the week] --> B[Dedupe against<br/>processed state]
    B --> C[Fetch each repo's README]
    C --> D[LLM analysis<br/>structured JSON output]
    D --> E[Markdown pages<br/>reports, categories, feeds]
    E --> F[MkDocs Material build]
    F --> G[GitHub Pages deploy]
```

Everything runs in a single scheduled GitHub Actions workflow. Generated pages and state are committed back to the repo, so every run is reproducible and diffable.

## ✨ Features

- **Weekly radar reports** — the top 10 new repositories, ranked by stars
- **Developer-focused AI analysis** — grounded in each repo's README, honest about uncertainty, no hype
- **Deterministic & idempotent** — same inputs produce byte-identical output; repos are never analyzed twice
- **Fully automated** — fetch → analyze → publish with no human in the loop
- **Cheap to run** — roughly $0.05/week with `gpt-4o-mini`

## 🍴 Run your own radar

This project is designed to be forked. Point it at your favorite niche — a **Rust radar**, an **AI-agents radar**, a **security radar** — by changing a couple of environment variables, adding an API key, and enabling GitHub Pages. Follow the [10-minute setup guide](https://lokeshnanda.github.io/oss-radar-ai/run-your-own/).

## 🚀 Local development

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

# run the test suite
python -m pytest tests -q

# run the pipeline (needs OPENAI_API_KEY, optional GITHUB_TOKEN)
cp .env.example .env        # then fill in your keys
radar-run

# preview the site
mkdocs serve
```

### Configuration

| Variable                  | Default                  | Purpose                                                                   |
| ------------------------- | ------------------------ | ------------------------------------------------------------------------- |
| `OPENAI_API_KEY`          | —                        | Required. LLM API key                                                     |
| `OPENAI_MODEL`            | `gpt-4o-mini`            | Model used for analysis                                                   |
| `OPENAI_BASE_URL`         | `https://api.openai.com` | Any OpenAI-compatible endpoint                                            |
| `GITHUB_TOKEN`            | —                        | Optional. Raises GitHub API rate limits                                   |
| `GITHUB_PER_PAGE`         | `10`                     | Repos fetched per run                                                     |
| `GITHUB_DAYS_BACK`        | `7`                      | Lookback window in days                                                   |
| `RADAR_MAX_REPOS_PER_RUN` | `10`                     | Cap on repos analyzed per run                                             |
| `RADAR_BLOCKLIST_TERMS`   | —                        | Extra comma-separated terms added to the built-in cheat/malware blocklist |
| `RADAR_BLOCKED_REPOS`     | —                        | Comma-separated `owner/name` repos to never feature                       |

## 🗺 Roadmap

See [ROADMAP.md](ROADMAP.md) and the [design spec](specs/2026-07-24-popularity-roadmap-design.md).

## 📄 License

[MIT](LICENSE)
