---
title: luka0x12/Lyra
source: https://github.com/luka0x12/Lyra
stars: 1794
category: AI & Agents
---

# luka0x12/Lyra

- **URL**: https://github.com/luka0x12/Lyra
- **Stars**: 1794
- **Language**: Python
- **Category**: AI & Agents
- **Topics**: None

## What it does
Lyra is a 326M-parameter decoder-only Transformer model trained from scratch on 6.4 billion tokens. It includes a complete pipeline for data streaming, pretraining, supervised fine-tuning (SFT), and a terminal chat interface.

## Why it's interesting
Lyra is notable for being developed on a single NVIDIA RTX 3060 Ti by a 14-year-old, showcasing the potential for training large models on consumer hardware. It also provides a detailed failure ledger, which documents the challenges faced during development, offering insights into the training process that are often overlooked in other projects.

## How it works
The architecture includes custom components like RMSNorm and SwiGLU, and the training process involves a mixture of datasets for pretraining and a specific corpus for SFT. The README details various bugs encountered during development, such as issues with loss reporting and memory management, indicating a hands-on approach to debugging and optimization. However, the README does not specify the exact model architecture beyond mentioning it is a custom GPT variant, leaving some uncertainty about its specific design choices.

## Get started in 5 minutes
To use Lyra, clone the instruct model repository and install the required dependencies:
```bash
# Clone the repository
git clone https://huggingface.co/luka0x12/Lyra-326M-Instruct
cd Lyra-326M-Instruct

# Install dependencies
pip install torch sentencepiece safetensors numpy

# Start chatting
python chat.py
```

## Watch out for
The model weights are licensed under CC-BY-NC-4.0, which restricts commercial use. Additionally, the README indicates that the training process faced multiple bugs, which may affect stability or performance. Users should be cautious about relying on the model for production use without thorough testing.
