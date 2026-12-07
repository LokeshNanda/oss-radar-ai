---
title: larpcity/larp
source: https://github.com/larpcity/larp
stars: 8508
category: Developer Tools
---

# larpcity/larp

- **URL**: https://github.com/larpcity/larp
- **Stars**: 8508
- **Language**: HLSL
- **Category**: Developer Tools
- **Topics**: None

## What it does
larp is a compatibility layer that allows Xbox Series games to run natively on Windows using Direct3D 12. It requires users to supply their own game files and does not include any game assets or code.

## Why it's interesting
This project is a community-enhanced fork of the original VIctory compatibility layer, providing additional features and optimizations specifically for running Xbox Series titles on Windows. It aims to improve performance and compatibility compared to existing solutions.

## How it works
The repository contains both the original and enhanced versions of the larp compatibility layer. Users must set up a specific folder structure and run configuration scripts to link their game files. The README outlines detailed troubleshooting steps and common issues, indicating a focus on user support and community engagement. The architecture involves various command-line tools and environment variables to optimize performance based on the user's hardware.

## Get started in 5 minutes
1. Download the FULL zip from the [Releases](https://github.com/gamingwithhomie/larp/releases/latest).
2. Extract the zip and run `configure.cmd`, pointing it to your game folder.
3. For NVIDIA GPUs, set the shader heap using PowerShell with the command provided in the README.
4. Launch the game using `series-s.cmd` or `series-x.cmd`.

## Watch out for
The project is licensed under GPL-3.0-or-later, which may impose restrictions on redistribution. Users need to ensure they have the correct game files and follow setup instructions closely to avoid common issues. The README indicates that the project is actively maintained, but users should be aware of potential bugs and the need for community support for troubleshooting.
