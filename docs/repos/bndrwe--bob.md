---
title: Bndrwe/bob
source: https://github.com/Bndrwe/bob
stars: 2955
category: AI & Agents
---

# Bndrwe/bob

- **URL**: https://github.com/Bndrwe/bob
- **Stars**: 2955
- **Language**: Python
- **Category**: AI & Agents
- **Topics**: 3d, agents, ai-agents, cad, llm-tools, mcp, path-tracing, rattle, render, rendering

## What it does
Bob is a 3D modeling, animation, and rendering engine designed specifically for AI agents, allowing them to generate 3D models and animations through a simple scripting language. It supports various output formats, including GLB, STL, and OBJ, and features a path tracer for photorealistic rendering.

## Why it's interesting
Bob claims to be significantly faster than Blender, achieving up to 403x speed improvements on benchmark tasks, and it operates as a single static binary with no dependencies, making it lightweight and easy to deploy. Its design focuses on AI agents, enabling them to autonomously generate and refine 3D models based on user input.

## How it works
Bob uses a custom scripting language that fits on one screen, allowing AI agents to specify 3D models in plain language. The engine performs modeling, rendering, and checks for errors in the generated models, providing feedback that the agent can use to correct mistakes. It runs natively on Linux and can be used on macOS and Windows through Docker or WSL. The README does not provide detailed architectural diagrams or internal workings, so some aspects of its implementation remain uncertain.

## Get started in 5 minutes
To install Bob, run the following command in your shell:
```sh
curl -fsSL https://raw.githubusercontent.com/bndrwe/bob/main/tools/install.sh | sh
```
After installation, you can start using it by writing a simple Bob script and executing it with the command `bob eval`. For example, you can ask your agent to create a 3D model by specifying the desired output in plain language.

## Watch out for
Bob is relatively new, created in December 2026, which may imply that it is still maturing and could have undiscovered bugs or limitations. The README does not mention licensing details, which is important to verify before using it in commercial projects. Additionally, while it claims to be faster than Blender, the performance may vary based on the complexity of the tasks and the environment in which it runs.
