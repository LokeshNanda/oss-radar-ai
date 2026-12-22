---
title: SirilLM/siri-llm
source: https://github.com/SirilLM/siri-llm
stars: 2593
category: AI & Agents
---

# SirilLM/siri-llm

- **URL**: https://github.com/SirilLM/siri-llm
- **Stars**: 2593
- **Language**: JavaScript
- **Category**: AI & Agents
- **Topics**: None

## What it does
Siri 大模型 (Siri LLM) allows users to customize Siri's general Q&A and image generation capabilities using their own large models without requiring a server. It integrates with various tools like Surge, Loon, and Quantumult X for enhanced functionality.

## Why it's interesting
This repository stands out by enabling users to leverage multiple AI models (e.g., Grok, Claude, GPT) and customize their interactions with Siri, which is not commonly available in standard Siri configurations. It also supports real-time image modifications based on user inputs.

## How it works
The project requires users to set up a MITM (Man-in-the-Middle) proxy and trust a certificate to intercept and modify Siri's requests. Users can install modules or plugins specific to their tools (e.g., Surge, Loon) from provided URLs. The README mentions that the system has been tested on various devices, but there are uncertainties regarding the full functionality of Quantumult X and Stash, as they have not been tested on real devices.

## Get started in 5 minutes
1. Enable MITM and trust the certificate.
2. Install the appropriate module/plugin for your tool from the provided URLs in the README.
3. Configure your settings in the iOS settings under 千问 (Qianwen).

## Watch out for
The repository is relatively new (created in December 2026), which may indicate potential maturity issues. Users should be cautious about legal compliance, as the project is intended for educational purposes only. Additionally, the README notes that some functionalities have not been tested on real devices, particularly for Quantumult X and Stash.
