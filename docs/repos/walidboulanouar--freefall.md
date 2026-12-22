---
title: walidboulanouar/freefall
source: https://github.com/walidboulanouar/freefall
stars: 39632
category: AI & Agents
---

# walidboulanouar/freefall

- **URL**: https://github.com/walidboulanouar/freefall
- **Stars**: 39632
- **Language**: Python
- **Category**: AI & Agents
- **Topics**: ai-agent, claude, computer-use, desktop-agent, gemini, linux, llm, macos, mcp, open-source, openai, screen-agent, skydive-alternative, swift, swiftui, voice-assistant, voice-control, windows

## What it does
Freefall is a voice and screen agent designed for macOS, Windows, and Linux that allows users to interact with various AI models through voice commands. It streams screen content and processes voice input to execute tasks in real-time, making it an alternative to OpenAI's Skydive.

## Why it's interesting
Unlike traditional voice assistants, Freefall integrates with multiple AI models (OpenAI, Anthropic, Google Gemini, etc.) and allows for immediate execution of commands based on voice input, without requiring extensive setup or configuration. Its ability to perform actions while the user is still speaking sets it apart from standard voice command systems.

## How it works
Freefall operates by streaming the user's screen and voice to a planner model that generates commands in real-time. It utilizes a decision model to assess the appropriateness of actions and a safety gate to ensure actions are executed only when safe. The architecture includes components for voice recognition, screen capture, and command execution, but specific details about the underlying models and their configurations are not fully disclosed in the README.

## Get started in 5 minutes
To install Freefall, run the following command in your terminal:
```bash
curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh
```
This command checks the SHA-256 of the download and installs the application. For building from source, clone the repository and run `make app` after setting up Python 3.11+.

## Watch out for
Freefall is currently in version 0.3.0, with Windows and Linux versions in preview, which may imply potential instability. The macOS version is not signed with an Apple Developer ID, requiring users to adjust security settings for initial use. Additionally, users must grant multiple permissions for screen recording and accessibility, which may raise security concerns.
