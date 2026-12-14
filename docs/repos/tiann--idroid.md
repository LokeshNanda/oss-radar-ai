---
title: tiann/iDroid
source: https://github.com/tiann/iDroid
stars: 12934
category: Other
---

# tiann/iDroid

- **URL**: https://github.com/tiann/iDroid
- **Stars**: 12934
- **Language**: C++
- **Category**: Other
- **Topics**: android, ios, virtual-machine

## What it does
The iDroid project allows users to run unmodified iOS natively on Android devices without requiring root access or flashing the device. It utilizes a small program called `ikernel` to replace Apple's XNU kernel, enabling iOS applications to run directly on the Android phone's arm64 CPU.

## Why it's interesting
iDroid stands out because it does not rely on CPU emulation or hypervisors, which typically introduce performance overhead. Instead, it achieves native speed by directly interfacing with the hardware, allowing for hardware-accelerated graphics and seamless integration with Android's existing system.

## How it works
The architecture involves intercepting system calls made by iOS through `seccomp`, which are then handled by `ikernel`. Each iOS process runs as a Linux process within the app's sandbox, sharing kernel state via shared memory. The project supports Vulkan for GPU rendering on compatible devices, falling back to CPU rendering when necessary. The app downloads the required iOS firmware directly from Apple's servers during setup, complying with Apple's licensing terms. Uncertainties include the specific limitations of device compatibility and the full extent of features that may be missing, as the project is labeled as a work in progress.

## Get started in 5 minutes
1. Download the latest `iDroid-*.apk` from the [Releases](https://github.com/tiann/iDroid/releases/latest).
2. Install the APK and open it.
3. Follow the in-app setup guide to check device compatibility and download the required iOS firmware.
4. Boot iOS, which should take under a minute after the initial setup.

## Watch out for
The project is still a work in progress, which means users may encounter rough edges and missing features. Compatibility is limited to specific arm64 devices, and users should refer to the [KNOWN-ISSUES.md](https://github.com/tiann/iDroid/KNOWN-ISSUES.md) for details on device and GPU support. Additionally, the project is independent and not affiliated with Apple, and it operates under the GNU General Public License, which may have implications for redistribution.
