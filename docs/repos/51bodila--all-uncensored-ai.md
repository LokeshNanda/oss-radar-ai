---
title: 51bodila/all-uncensored-ai
source: https://github.com/51bodila/all-uncensored-ai
stars: 6629
category: AI & Agents
---

# 51bodila/all-uncensored-ai

- **URL**: https://github.com/51bodila/all-uncensored-ai
- **Stars**: 6629
- **Language**: Python
- **Category**: AI & Agents
- **Topics**: abliterated, cli, gguf, llm, local-ai, local-llm, offline-ai, ollama, privacy, python, self-hosted, uncensored, uncensored-ai

## What it does
This repository provides a command-line interface tool that allows users to install and run uncensored AI models locally on their devices. It automatically checks system specifications, selects the most suitable model based on hardware capabilities, and configures it for use with Ollama.

## Why it's interesting
Unlike many cloud-based AI solutions that impose restrictions on content and require internet connectivity, this tool enables users to run AI models offline, ensuring privacy and freedom from censorship. It also offers a unique feature of automatically selecting and tuning models based on the user's hardware.

## How it works
The tool checks the user's GPU, RAM, and disk space to determine the best uncensored AI model that fits the system's capabilities. It installs the necessary components, including Ollama, and tunes the model's context size based on available memory. The README mentions that it can run tests to evaluate model performance, but specific performance metrics for Mac, Linux, and phones are not provided, indicating some uncertainty in those areas.

## Get started in 5 minutes
To install on macOS or Linux, run:
```bash
curl -fsSL https://raw.githubusercontent.com/51bodila/all-uncensored-ai/main/install.sh | bash
```
For Windows, use:
```powershell
irm https://raw.githubusercontent.com/51bodila/all-uncensored-ai/main/install.ps1 | iex
```
After installation, you can start using the AI model with the command `uai chat`.

## Watch out for
The repository is relatively new, created in December 2026, which may imply limited community support or maturity. It uses the MIT license, which is permissive, but users should be cautious about the implications of running uncensored models locally, especially regarding ethical and legal considerations.
