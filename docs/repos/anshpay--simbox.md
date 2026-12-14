---
title: anshpay/simbox
source: https://github.com/anshpay/simbox
stars: 3340
category: Developer Tools
---

# anshpay/simbox

- **URL**: https://github.com/anshpay/simbox
- **Stars**: 3340
- **Language**: Python
- **Category**: Developer Tools
- **Topics**: apple, devtools, ios-simulator, kvm, linux, macos, qemu, swift, swiftui, vulkan, x86sim, xcode

## What it does
`simbox` allows developers to run Apple's ecosystem, including simulators for iOS, iPadOS, watchOS, and tvOS, on Linux without the need for macOS or virtual machines. It provides a command-line interface for building and testing Apple applications directly on Linux, offering near-native performance.

## Why it's interesting
Unlike traditional methods that require macOS and Xcode, `simbox` enables a Mac-free development environment on Linux, significantly reducing resource usage and boot times. It leverages technologies like `x86sim` and `reims-vgpu` to run unmodified Apple simulators and macOS VMs efficiently.

## How it works
`simbox` consists of two main backends: 1) Zero-VM simulators for Apple platforms using `x86sim`, which allows running ARM64 simulators directly on Linux, and 2) Instant-On macOS VMs powered by `reims-vgpu` and QEMU/KVM, enabling quick boot and wake times. The architecture supports various hardware configurations, including NVIDIA, AMD, and Intel GPUs, and employs a Python CLI for user interaction. The README does not specify the extent of compatibility with all Apple SDK features or any limitations in functionality.

## Get started in 5 minutes
1. Install Python 3.12+ on Linux.
2. Clone the repository: `git clone https://github.com/anshpay/simbox.git`
3. Navigate to the directory: `cd simbox`
4. Install the package: `pip install -e .`
5. Follow the quickstart guide to set up and boot your first simulator.

## Watch out for
The use of `simbox` may violate Apple's licensing agreements, as Apple restricts the use of its SDKs to Apple hardware running macOS. Developers should be aware of the risks associated with using this tool, including potential app rejection or membership termination in the Apple Developer Program. The repository is relatively new, created in December 2026, which may imply limited community support or maturity.
