---
title: okimesem1983/blender-ai-mcp-addon
source: https://github.com/okimesem1983/blender-ai-mcp-addon
stars: 1584
category: AI & Agents
---

# okimesem1983/blender-ai-mcp-addon

- **URL**: https://github.com/okimesem1983/blender-ai-mcp-addon
- **Stars**: 1584
- **Language**: Unknown
- **Category**: AI & Agents
- **Topics**: ai-agents, ai-assistant, blender, blender-addon, blender-ai, blender-automation, blender-mcp, blender-plugin, blender-scripting, bpy, chatgpt, claude, gemini, llm, mcp, mcp-for-blender, mcp-server, model-context-protocol, ollama, opencode

## What it does
This repository provides an AI assistant for Blender that can interact with 3D scenes, perform operations like object creation and material editing, and facilitate multi-agent workflows through a visual chat interface. It integrates with various AI models, allowing users to automate tasks and streamline their creative processes.

## Why it's interesting
Unlike traditional Blender plugins, this addon combines AI capabilities with a structured workflow system, enabling both individual and team-based project management. It supports multiple AI providers and offers a built-in Model Context Protocol (MCP) server, which is not commonly found in similar tools.

## How it works
The addon operates by connecting to various AI models (e.g., OpenAI, Claude, Gemini) and allows users to send commands and receive responses within Blender. It features a visual workspace that displays chat interactions alongside the Blender viewport, facilitating real-time collaboration and feedback. The architecture includes a task board for managing agent roles and workflows, but specific implementation details about the underlying architecture or data flow are not provided in the README.

## Get started in 5 minutes
1. Download `mcp-for-blender-pro.zip` from the [Releases](https://github.com/okimesem1983/blender-ai-mcp-addon/releases/latest).
2. In Blender, navigate to **Edit → Preferences → Get Extensions → menu → Install from Disk** and select the downloaded ZIP.
3. Enable the addon and open **3D Viewport → N → MCP Pro**.
4. Configure your AI provider and connection details.
5. Start interacting with the assistant by sending messages in Blender.

## Watch out for
The addon is currently targeted at Windows x64 with Blender 4.2 or later, which may limit its usability for other operating systems. The README does not mention extensive testing or community support, so users should be cautious about potential bugs or limitations. Additionally, while it offers a powerful set of features, the lack of detailed security measures or sandboxing for external connections raises potential security concerns.
