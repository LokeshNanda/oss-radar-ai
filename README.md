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
_Week of 2026-12-28_

- [`fursonek/smooth`](https://github.com/fursonek/smooth) — A bar, home panel, Start and window switcher for Windows 11, written in Rust ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/fursonek--smooth/))
- [`yetone/alma`](https://github.com/yetone/alma) — AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/yetone--alma/))
- [`21ar/open-ui`](https://github.com/21ar/open-ui) — A curated collection of real-world UI interactions, motion patterns, and design guides for designers and developers. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/21ar--open-ui/))
- [`anomalyco/bloodshot`](https://github.com/anomalyco/bloodshot) — A code-first film studio written in Blood ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/anomalyco--bloodshot/))
- [`context-dot-dev/blood-browser`](https://github.com/context-dot-dev/blood-browser) — A headless browser written from scratch in Blood: HTML, Markdown, screenshots, Playwright, Puppeteer, Selenium and MCP in one file ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/context-dot-dev--blood-browser/))
- [`arezoumarita2-spec/ai-image-video-generators-no-filter`](https://github.com/arezoumarita2-spec/ai-image-video-generators-no-filter) — Compare AI image and video generators by quality, consistency and cost per result. Explore the tools and read full reviews at https://aicompanionexplorer.com ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/arezoumarita2-spec--ai-image-video-generators-no-filter/))
- [`User-fpj/-NSFW-AI-Image-Video-Generator`](https://github.com/User-fpj/-NSFW-AI-Image-Video-Generator) — 2026 reviews and comparisons of AI companions, NSFW chat, and AI image and AI video generator platforms. Explore features, pricing, output quality, privacy controls, and limitations to find the right service. Full guides: https://aicompaniondesk.com/ ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/user-fpj--nsfw-ai-image-video-generator/))
- [`LiteLoaderCC/LiteloaderCC`](https://github.com/LiteLoaderCC/LiteloaderCC) — 轻量简洁的Claude Code桌面端插件框架，内置反检测插件。Fuck Claude! (╬▔皿▔)╯ ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/liteloadercc--liteloadercc/))
- [`canaone-ca/canada-one`](https://github.com/canaone-ca/canada-one) — Explore nine mini apps for life in Canada, with English and Russian guides to transit, weather and local services. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/canaone-ca--canada-one/))
- [`vunokfertoas/codex-jailbreak`](https://github.com/vunokfertoas/codex-jailbreak) — Codex 破甲（codex jailbreak）：codex 破甲提示词 / 破甲指令 / 破甲 skill，兼容 codex 破甲 github、codex 破限破甲、codex 接入 deepseek 破甲、gpt 破甲、codex jailbreak prompt / guide。 ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/vunokfertoas--codex-jailbreak/))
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
