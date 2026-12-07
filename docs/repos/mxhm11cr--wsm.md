---
title: mxhm11cr/WSM
source: https://github.com/mxhm11cr/WSM
stars: 4911
category: Developer Tools
---

# mxhm11cr/WSM

- **URL**: https://github.com/mxhm11cr/WSM
- **Stars**: 4911
- **Language**: C++
- **Category**: Developer Tools
- **Topics**: None

## What it does
WSM (Windows Subsystem for macOS) allows users to run macOS applications on Windows desktops by managing a virtualized macOS runtime. It integrates macOS apps into the Windows environment, providing features like shared clipboard and desktop shortcuts.

## Why it's interesting
Unlike traditional virtual machines, WSM aims to seamlessly integrate macOS applications into the Windows workflow, allowing them to appear alongside native Windows applications with their own taskbar icons. This integration is designed to enhance user experience by maintaining native-style window management and interaction.

## How it works
WSM operates by utilizing a virtualized macOS environment with hardware acceleration. It manages the macOS runtime in the background, forwarding window contents and input to Windows. The architecture includes a host service for runtime management, a compositor for window integration, and guest services for application management. However, compatibility with all macOS applications is uncertain and varies based on architecture and requirements.

## Get started in 5 minutes
1. Download the installer from [here](https://github.com/mxhm11cr/WSM/releases/download/v0.2.6/WSM-Setup-0.2.6.exe).
2. Run the installer and follow the setup wizard to prepare the macOS runtime.
3. Add a supported app or choose a built-in app from the library to launch it.

## Watch out for
WSM is still in development, with the latest version (0.2.6) noted as not fully stable. Performance may vary based on hardware, and initial setup can take 40-60 minutes on an SSD. There are limitations in application compatibility, particularly with AMD and ARM64 hardware, and the project is not affiliated with Apple or Microsoft, which may raise concerns regarding support and updates.
