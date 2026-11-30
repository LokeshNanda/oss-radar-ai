---
title: fxceless/victory-fork
source: https://github.com/fxceless/victory-fork
stars: 3398
category: Other
---

# fxceless/victory-fork

- **URL**: https://github.com/fxceless/victory-fork
- **Stars**: 3398
- **Language**: Rust
- **Category**: Other
- **Topics**: None

## What it does
This repository is a work-in-progress fork of the VIctory compatibility layer, designed to enable an Xbox Series title to run on Windows PCs using Rust. It builds on the VIctory-NVIDIA project to improve performance and rendering quality on NVIDIA RTX graphics cards.

## Why it's interesting
Unlike other compatibility layers, this fork focuses specifically on optimizing performance for NVIDIA RTX cards, incorporating features like ray tracing and DLSS frame generation. It also emphasizes a community-driven approach, merging contributions from various projects and measuring performance improvements rigorously.

## How it works
The repository integrates code from multiple sources, including VIctory-NVIDIA and foxhound, to enhance rendering and frame rates. It employs a launcher script to set up the environment and manage game execution, while specific settings can be adjusted through a menu during gameplay. The README details performance metrics and known issues, such as the lack of ray tracing support and memory management challenges during frame generation.

## Get started in 5 minutes
1. Ensure you have Windows 10 or 11, an NVIDIA RTX card, and the necessary software (Rust and Visual Studio Build Tools).
2. Clone the repository and run the provided scripts to set up the environment:
   ```powershell
   git clone https://github.com/fxceless/victory-fork
   cd victory-fork
   .\Get-NVIDIA-DLSS.cmd
   scripts\play-nvidia.ps1 -Exe 'D:\Games\MyDump\game_scarlett_master.exe'
   ```
3. Follow the prompts to configure your game dump and start playing.

## Watch out for
This repository is a work-in-progress, meaning it may have stability issues and incomplete features. It requires a specific hardware setup (NVIDIA RTX card, 32 GB RAM) and does not include any game files, which must be provided by the user. Additionally, the README notes several known issues, including performance stutters on first runs and limitations with ray tracing and frame generation under certain conditions.
