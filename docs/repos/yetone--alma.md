---
title: yetone/alma
source: https://github.com/yetone/alma
stars: 7555
category: AI & Agents
---

# yetone/alma

- **URL**: https://github.com/yetone/alma
- **Stars**: 7555
- **Language**: Go
- **Category**: AI & Agents
- **Topics**: None

## What it does
Alma is an AI agent harness and GUI client for the herdr platform, supporting multiple operating systems including macOS, Windows, Linux, iPhone, and Android. It allows users to interact with various AI models through a chat interface and includes features like local memory and a built-in browser.

## Why it's interesting
Alma differentiates itself by providing a unified interface for multiple AI models and agents, enabling users to manage interactions across different platforms seamlessly. Its support for both desktop and mobile environments, along with a headless backend, offers flexibility in usage scenarios.

## How it works
The architecture consists of a desktop application built with Go, a headless Node.js backend (`alma-server`), and native mobile applications for iOS and Android. The repository includes various components such as a relay server for encrypted connections, shared contracts for API types, and a dedicated folder for incident write-ups. However, the README does not specify the exact mechanisms of the AI interactions or the specific models supported beyond mentioning "Claude Code, Codex, and pi agent."

## Get started in 5 minutes
To quickly try Alma, install the required dependencies (Go, Node.js, pnpm), then run the following commands:
```sh
pnpm install
pnpm build:server
cd desktop-native && go run .
```
This will start the desktop app and the backend server.

## Watch out for
The repository is relatively new, created in December 2026, which may imply that it is still in development and could have stability issues. Additionally, while it mentions incident write-ups, there is no detailed information on known issues or limitations in the README. The licensing is MIT, but third-party code may have different licenses, which requires careful review.
