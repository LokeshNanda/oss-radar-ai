---
title: fursonek/smooth
source: https://github.com/fursonek/smooth
stars: 10107
category: Other
---

# fursonek/smooth

- **URL**: https://github.com/fursonek/smooth
- **Stars**: 10107
- **Language**: Rust
- **Category**: Other
- **Topics**: None

## What it does
Smooth is a replacement for the Windows 11 taskbar, Start menu, Alt+Tab, and quick settings, providing a customizable floating bar that displays various information and controls. It allows users to manage applications, notifications, and system settings through a visually appealing interface that adapts to the user's wallpaper.

## Why it's interesting
Unlike traditional taskbars, Smooth is built entirely in Rust and utilizes the Windows compositor for rendering, avoiding the need for a browser engine or background services. Its unique features include live previews of windows, a customizable pill for notifications and controls, and a focus on user privacy with no telemetry or accounts required.

## How it works
Smooth operates as a native application on Windows 11, using a small guard process to ensure the taskbar is restored if Smooth crashes or is closed. It is structured into multiple crates for different functionalities, such as motion handling, UI shapes, and core logic. The README notes that some features, like touch screen support and certain hardware interactions, have not been fully tested, indicating areas of uncertainty.

## Get started in 5 minutes
To try Smooth, download `smooth.exe` from the [latest release](https://github.com/fursonek/smooth/releases/latest) and run it with the command `smooth.exe --try` to test it alongside the existing taskbar without making changes. For a full installation, use `smooth.exe --install`.

## Watch out for
Smooth is currently in an early state (version 0.6), which may lead to rough edges in functionality. It has not been tested on all hardware configurations, and certain features like virtual desktops and exclusive full-screen games may not work as expected. Additionally, the application is not signed, which may trigger security warnings from Windows.
