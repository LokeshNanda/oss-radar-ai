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
_Week of 2026-12-14_

- [`tiann/iDroid`](https://github.com/tiann/iDroid) — Open an app. You're in iOS. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/tiann--idroid/))
- [`51bodila/all-uncensored-ai`](https://github.com/51bodila/all-uncensored-ai) — Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/51bodila--all-uncensored-ai/))
- [`RitOnchain/awesome-claude-trading`](https://github.com/RitOnchain/awesome-claude-trading) — Curated list of awesome Claude trading resources. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/ritonchain--awesome-claude-trading/))
- [`51bodila/quant-trading-math`](https://github.com/51bodila/quant-trading-math) — The math behind quant trading bots: 10 levels, 50 formulas, 148 tested Python functions for any trading system. Interview questions included. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/51bodila--quant-trading-math/))
- [`anshpay/simbox`](https://github.com/anshpay/simbox) — Run Apple's ecosystem at near-native speed on Linux, zero-VM iOS/iPadOS/watchOS/tvOS 27.2 simulators, Mac-free SwiftUI/XCTest dev, and 316ms instant-wake macOS KVM. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/anshpay--simbox/))
- [`Misakago/langcore-live2d-studio`](https://github.com/Misakago/langcore-live2d-studio) — LangCore Live2D Studio · 语核酱公益站 · 开源 WebGL2 动画与本地面捕工作台 ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/misakago--langcore-live2d-studio/))
- [`QwenLM/Qwen-SVG`](https://github.com/QwenLM/Qwen-SVG) ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/qwenlm--qwen-svg/))
- [`sai2fast/zword`](https://github.com/sai2fast/zword) — The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/sai2fast--zword/))
- [`RitOnchain/awesome-free-ai-apis`](https://github.com/RitOnchain/awesome-free-ai-apis) — Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/ritonchain--awesome-free-ai-apis/))
- [`ACE-Music/ACE-Music-V1-Flash`](https://github.com/ACE-Music/ACE-Music-V1-Flash) — ACE Music V1 Flash: text to whole songs on your own computer, streamed faster than they play. A looped 2B language model, a DiT and an audio decoder for MLX, PyTorch/vLLM and C++. ([analysis](https://lokeshnanda.github.io/oss-radar-ai/repos/ace-music--ace-music-v1-flash/))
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
