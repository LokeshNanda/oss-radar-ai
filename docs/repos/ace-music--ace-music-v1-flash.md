---
title: ACE-Music/ACE-Music-V1-Flash
source: https://github.com/ACE-Music/ACE-Music-V1-Flash
stars: 2404
category: AI & Agents
---

# ACE-Music/ACE-Music-V1-Flash

- **URL**: https://github.com/ACE-Music/ACE-Music-V1-Flash
- **Stars**: 2404
- **Language**: Python
- **Category**: AI & Agents
- **Topics**: llama-cpp, local-ai, looped-transformer, mlx, music-generation, song-generation, text-to-audio, text-to-music, vllm

## What it does
ACE Music V1 Flash is a music generation tool that creates whole songs from text prompts, capable of streaming audio faster than real-time playback. It supports multiple languages and allows users to edit musical scores in ABC notation.

## Why it's interesting
This repository leverages a looped transformer architecture, which enables efficient processing and high-quality music generation. It claims to outperform other open-weight models in terms of speed and quality, as evidenced by its rankings on various benchmarks.

## How it works
The architecture is based on the Qwen3.5 2B model, modified into a looped transformer that processes tokens through multiple passes to enhance output quality. The system consists of a language model that generates song plans, a draft model that proposes music tokens, and a convolutional decoder that converts these tokens into audio. The README provides detailed descriptions of the model's performance metrics, but specific implementation details regarding the training process and dataset used are not disclosed.

## Get started in 5 minutes
To quickly try ACE Music V1 Flash, download the latest release from the [releases page](https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest) for your OS. For terminal installation, use the provided curl or PowerShell commands to install the program and its dependencies. After installation, run a sample song generation command like `acemusic run --example 009 -o duet.flac` to generate audio.

## Watch out for
The application is relatively new, having been created in December 2026, which may imply some maturity issues. Additionally, macOS users may encounter a warning about the app being damaged due to lack of signing. The model weights are released under a specific community license, which may impose restrictions on usage. Always check the licensing terms before deploying in a commercial environment.
