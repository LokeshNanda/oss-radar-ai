---
title: lymvista/DeskDive
source: https://github.com/lymvista/DeskDive
stars: 5191
category: AI & Agents
---

# lymvista/DeskDive

- **URL**: https://github.com/lymvista/DeskDive
- **Stars**: 5191
- **Language**: Rust
- **Category**: AI & Agents
- **Topics**: codex, computer-use, computer-use-agent, deepseek, desktop-agent, desktop-automation, gemini-live, gui-agent, linux, macos, mcp, ollama, openai-skydive, rust, skydive, skydive-alternative, voice-control, windows

## What it does
DeskDive is an open-source desktop control tool written in Rust that allows low-latency screen observation and control of desktop applications across Linux, macOS, and Windows. It enables interaction with any AI model or coding agent, providing features like instant physical takeover and local confirmation for risky actions.

## Why it's interesting
DeskDive differentiates itself from alternatives like OpenAI Skydive by being open-source, supporting multiple platforms, and allowing any AI model to be used without the need for proprietary APIs. It also emphasizes safety with features like a local confirmation gate for risky actions and immediate session halting.

## How it works
DeskDive operates through a four-layer architecture that includes entry points (UI, CLI, MCP, uplink), a resident daemon for safety, an inference router with multiple roles, and unified desktop backends for different operating systems. It captures screen data and user inputs while ensuring that risky actions require local confirmation, preventing unauthorized access from external clients. The README does not provide detailed information on the underlying algorithms or specific implementation details of the inference router.

## Get started in 5 minutes
To install DeskDive, run the following command for your platform:
- For Linux or macOS: `curl -fsSL https://raw.githubusercontent.com/lymvista/DeskDive/main/scripts/install.sh | sh`
- For Windows: `irm https://raw.githubusercontent.com/lymvista/DeskDive/main/scripts/install.ps1 | iex`
After installation, you can start the UI with `deskdive ui` or connect it to a coding agent using `deskdive connect <agent-name>`.

## Watch out for
DeskDive is relatively new, having been created in December 2026, which may affect its maturity and stability. The README mentions that Windows binaries are not Authenticode-signed, so users should verify downloads against provided SHA256SUMS. Additionally, while it supports multiple platforms, specific configurations may require additional setup, particularly on macOS and Linux with permissions for screen recording and accessibility.
