---
title: Marvisak/VIctory
source: https://github.com/Marvisak/VIctory
stars: 14563
category: Other
---

# Marvisak/VIctory

- **URL**: https://github.com/Marvisak/VIctory
- **Stars**: 14563
- **Language**: Rust
- **Category**: Other
- **Topics**: None

## What it does
VIctory is a project aimed at running Grand Theft Auto VI (originally for Xbox Series X|S) natively on Windows using user-supplied game files. It executes the game's x86-64 code within its own process, providing necessary platform services and converting game data as needed.

## Why it's interesting
This repository stands out due to its ambitious goal of enabling a console game to run on PC without an official port, leveraging Rust for performance and safety. It also provides detailed insights into the game's architecture and the challenges faced in emulating its functionality.

## How it works
The architecture involves running the game's executable and its DLLs, with various subsystems handling tasks like loading, input, audio, and GPU rendering. Currently, the game is not playable due to low framerate (around 1 fps), but it can boot and display menus and cutscenes. The README outlines specific components that are operational and those that require further development, such as ray-tracing support and shader translation. Uncertainties include the stability of GPU interactions and the completeness of the implemented features, as some graphics elements are missing or untested.

## Get started in 5 minutes
1. Ensure you have Windows 10/11 x64, a CPU with AVX2, and a Direct3D 12 GPU.
2. Install Rust using rustup.
3. Clone the repository and set a short path for the build.
4. Run the following commands:
   ```powershell
   cargo xtask install-hooks
   copy victory.example.toml victory.toml
   cargo test --workspace
   cargo run -p victory -- config
   ```
5. Follow the instructions to translate shaders and run the game.

## Watch out for
The project is still in an early stage, with significant performance issues (1 fps) and incomplete features (e.g., missing ray-traced shadows). There are warnings about potential GPU hangs and crashes, and the project is licensed under GPL-3.0-or-later, which may impose restrictions on commercial use.
