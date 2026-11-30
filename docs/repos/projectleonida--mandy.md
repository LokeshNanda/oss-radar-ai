---
title: ProjectLeonida/mandy
source: https://github.com/ProjectLeonida/mandy
stars: 3691
category: Other
---

# ProjectLeonida/mandy

- **URL**: https://github.com/ProjectLeonida/mandy
- **Stars**: 3691
- **Language**: Python
- **Category**: Other
- **Topics**: None

## What it does
This repository provides a runtime environment to play the Xbox Series version of Grand Theft Auto VI on Windows PCs. It translates the game's shaders and reimplements the console's system software, allowing users to load their own game saves and play in an open-world environment.

## Why it's interesting
Unlike traditional game emulators, this project runs the game natively by leveraging the Xbox's x86-64 architecture, which allows for potentially better performance and compatibility. It also includes features like shader translation and support for advanced graphics technologies such as DLSS and frame generation.

## How it works
The project consists of a Direct3D 12 runtime that loads the game's executable and translates its shaders for the PC's graphics card. It builds the runtime on the user's machine, requiring specific hardware and software prerequisites, including a compatible graphics card and the Rust programming language. The repository also includes tools for shader carving and asset exporting, although these are not necessary for gameplay. Performance metrics indicate that the game currently runs at approximately 16 to 18 frames per second on an RTX 4060 Ti, with ongoing development aimed at improving this.

## Get started in 5 minutes
1. Clone the repository: `git clone https://github.com/ProjectLeonida/mandy`
2. Ensure you have your own copy of the Xbox Series game files.
3. Run `d3d12\Get-NVIDIA-DLSS.cmd` if you have an NVIDIA card to fetch necessary files.
4. Execute `Launcher.bat` to start the game.

## Watch out for
The project is still in development, with known performance issues, particularly regarding frame rates, which are currently below the target of 30 frames per second. Users should also be aware that the repository does not contain the game itself, and it requires specific hardware and software configurations to run. Additionally, there are unresolved graphical issues and limitations with certain features like ray tracing and frame generation when used together.
