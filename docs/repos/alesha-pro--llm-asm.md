---
title: alesha-pro/llm.asm
source: https://github.com/alesha-pro/llm.asm
stars: 4061
category: AI & Agents
---

# alesha-pro/llm.asm

- **URL**: https://github.com/alesha-pro/llm.asm
- **Stars**: 4061
- **Language**: Python
- **Category**: AI & Agents
- **Topics**: assembly, avx2, bare-metal, llm, machine-learning, nasm, osdev, qwen, transformer, x86-64

## What it does
This repository provides a bare-metal implementation of the Qwen3-0.6B inference model, a bootable OS, and a Mini-GPT trainer, all written in pure x86-64 NASM assembly. It emphasizes minimalism with no dependencies on C or libc, achieving compact sizes for each component.

## Why it's interesting
Unlike typical machine learning frameworks that rely on higher-level languages and libraries, this project operates entirely in assembly, offering a unique approach to low-level programming and performance optimization. It also includes a live Braille TUI for the Mini-GPT trainer, which is uncommon in similar projects.

## How it works
The repository is structured into multiple phases, each targeting a specific functionality: Qwen3 inference, a bare-metal OS, Mini-GPT training, a hypervisor, and an eBPF module. Each phase is built using NASM assembly, with performance benchmarks provided for each component. The README details the build process and system requirements, including AVX2 and FMA support, and mentions that Python is only used for weight export and testing, not for the core functionalities.

## Get started in 5 minutes
Clone the repository and run the following commands:
```bash
git clone https://github.com/alesha-pro/llm.asm.git && cd llm.asm
make all
```
This builds all phases, allowing you to run the Qwen3 inference or the Mini-GPT trainer as described in the Quick Start section of the README.

## Watch out for
The project is relatively new, created in November 2026, and may not have extensive community support or documentation. Users need a compatible x86-64 CPU with specific instruction set support (AVX2, FMA, F16C) to build and run the components. Licensing is under MIT, which is permissive but users should review the implications of using assembly in production environments.
