---
title: openai/mcpfs
source: https://github.com/openai/mcpfs
stars: 2892
category: Developer Tools
---

# openai/mcpfs

- **URL**: https://github.com/openai/mcpfs
- **Stars**: 2892
- **Language**: Rust
- **Category**: Developer Tools
- **Topics**: None

## What it does
The `mcpfs` repository provides tools to expose one or more MCP (Model Context Protocol) servers as a read-only filesystem on Linux, utilizing FUSE (Filesystem in Userspace) or virtio-fs for virtual machines. It allows users to interact with resources and tools from these servers using standard Unix commands.

## Why it's interesting
Unlike typical file systems, `mcpfs` integrates with MCP servers, enabling developers to access and execute tools and resources directly from the filesystem interface. This approach allows for seamless integration of remote resources into local workflows, which is not commonly found in traditional file systems.

## How it works
The architecture consists of several binaries: `mcpfs-fusefs` for local mounts, `mcpfs-virtiofs` for VM backends, and `mcpfs` as a guest helper. The system mounts the MCP servers, processes their catalogs, and allows interaction with tools and resources through a unified directory structure. Each server's resources and tools are merged into a single namespace, and the system caches entries to optimize performance. However, the README does not specify how the underlying MCP servers are implemented or what protocols they use, leaving some uncertainty about compatibility and performance.

## Get started in 5 minutes
1. Clone the repository: `git clone https://github.com/openai/mcpfs`
2. Navigate to the directory: `cd mcpfs`
3. Build the binaries: `cargo build --workspace --locked --release`
4. Create a mount point: `mkdir -p /tmp/openai-docs`
5. Mount an MCP server: `target/release/mcpfs-fusefs mount https://developers.openai.com/mcp /tmp/openai-docs`

## Watch out for
The README explicitly states that `mcpfs` is a developer demo and not production-ready, advising users to only connect to trusted MCP servers. Additionally, performance may be affected by slow or faulty servers, as the catalog is processed immediately upon mounting. There are no licensing details provided in the README, which could be a concern for potential users.
