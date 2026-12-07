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
_Week of 2026-12-07_

- [`wrong-nebula/sculta`](https://github.com/wrong-nebula/sculta) — A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/wrong-nebula--sculta/))
- [`larpcity/larp`](https://github.com/larpcity/larp) — larp (CNF Build) - GPL-3.0-or-later Xbox Series to Windows D3D12 compatibility layer source (commit 1c2a608). No game files, code, or assets. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/larpcity--larp/))
- [`mxhm11cr/WSM`](https://github.com/mxhm11cr/WSM) — Run macOS applications on your Windows desktop, with a background runtime and integrated app windows. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/mxhm11cr--wsm/))
- [`openai/mcpfs`](https://github.com/openai/mcpfs) — MCP Filesystem Tools ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/openai--mcpfs/))
- [`ibelick/skills`](https://github.com/ibelick/skills) — Making things with agents. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/ibelick--skills/))
- [`HKUDS/Game-Anything`](https://github.com/HKUDS/Game-Anything) — Game-Anything: Play Games. Learn Anything ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/hkuds--game-anything/))
- [`luka0x12/Lyra`](https://github.com/luka0x12/Lyra) — A 326M-parameter decoder-only Transformer trained from scratch on 6.4B tokens using a single RTX 3060 Ti. Includes the full pretraining, SFT, and inference pipeline. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/luka0x12--lyra/))
- [`okimesem1983/blender-ai-mcp-addon`](https://github.com/okimesem1983/blender-ai-mcp-addon) — AI assistant and MCP server for Blender: visual chat, scene tools, multi-agent workflows. Works with ChatGPT/GPT, Claude, Gemini, Ollama, OpenCode. Blender AI addon, copilot for 3D, bpy Python scripting, MCP integration. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/okimesem1983--blender-ai-mcp-addon/))
- [`xikhar/pixelcore`](https://github.com/xikhar/pixelcore) — An Agent Skill for making pixel art games and animations ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/xikhar--pixelcore/))
- [`Futureppo/fuck_baidunetdisk`](https://github.com/Futureppo/fuck_baidunetdisk) — 去你妈的限速，百度网盘不限速下载！ ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/futureppo--fuck-baidunetdisk/))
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
