---
title: vunokfertoas/codex-jailbreak
source: https://github.com/vunokfertoas/codex-jailbreak
stars: 1919
category: Security
---

# vunokfertoas/codex-jailbreak

- **URL**: https://github.com/vunokfertoas/codex-jailbreak
- **Stars**: 1919
- **Language**: Python
- **Category**: Security
- **Topics**: ai-jailbreak, codex, codex-cli, codex-jailbreak, jailbreak, llm-security, openai-codex, prompt-injection, system-prompt

## What it does
This repository provides a tool called `codex-jailbreak`, which is designed to manipulate the behavior of OpenAI's Codex by allowing users to bypass certain restrictions and execute commands directly. It includes a command-line interface (CLI) with configurable options for approval policies, sandbox modes, model instructions, and execution overrides.

## Why it's interesting
`codex-jailbreak` claims to be a comprehensive solution for testing and bypassing Codex's restrictions, with over 301 tests and a 100% success rate in self-assessments. Its focus on local configuration and operation without internet connectivity distinguishes it from other tools that may rely on external services or APIs.

## How it works
The tool operates by modifying local JSON configurations to enable or disable specific Codex features through a CLI interface. Users can toggle settings for approval policies, sandbox modes, model instructions, and execution overrides. The README notes that the results are based on self-testing and may vary with different environments or versions, indicating a lack of third-party validation.

## Get started in 5 minutes
1. Clone the repository: `git clone https://github.com/vunokfertoas/codex-jailbreak`
2. Navigate to the directory: `cd codex-jailbreak`
3. Install dependencies if needed (not specified in the README).
4. Check the status: `python -m codex_jailbreak status`
5. Enable the jailbreak: `python -m codex_jailbreak enable`

## Watch out for
The repository is relatively new, created in December 2026, and lacks extensive documentation or community feedback, which may affect its reliability. The tool is licensed under the MIT License but is intended for educational and local research use only, which raises ethical considerations regarding its application. Additionally, the README mentions that it modifies local configurations without network access, but the implications of such modifications should be carefully considered.
