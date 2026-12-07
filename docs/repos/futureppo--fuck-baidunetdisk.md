---
title: Futureppo/fuck_baidunetdisk
source: https://github.com/Futureppo/fuck_baidunetdisk
stars: 1370
category: Developer Tools
---

# Futureppo/fuck_baidunetdisk

- **URL**: https://github.com/Futureppo/fuck_baidunetdisk
- **Stars**: 1370
- **Language**: Go
- **Category**: Developer Tools
- **Topics**: baidu, baidu-api, baidu-netdisk, baidu-pan, baidunetdisk, baidupan

## What it does
This repository provides a tool for accelerating downloads from Baidu Netdisk, allowing users to bypass speed limits imposed by the service. It achieves this by modifying local proxy settings and installing a local CA certificate to intercept and manage download requests.

## Why it's interesting
Unlike standard download managers, this tool specifically targets Baidu Netdisk and offers a method to circumvent its speed restrictions. It is an unofficial solution that operates outside the constraints of Baidu's official client, which may appeal to users frustrated with the service's limitations.

## How it works
The tool operates by installing a local CA certificate and modifying system proxy settings to redirect traffic through a local server. It supports Windows, macOS, and Linux, with specific instructions for each platform. The README details the installation process, command-line options, and cleanup procedures, but it does not provide information on the underlying technical architecture or how the acceleration mechanism is implemented, leaving some uncertainty about its internal workings.

## Get started in 5 minutes
1. Download the appropriate executable for your platform from the Releases section.
2. For Windows, run the executable and follow prompts to install the local CA certificate and configure the Baidu Netdisk client. For macOS and Linux, use the terminal to run the executable with `sudo` and follow the instructions provided in the README.
3. Set the Baidu Netdisk client proxy to "No proxy" and start using the acceleration feature.

## Watch out for
The tool performs high-privilege operations, including modifying system files and installing certificates, which could pose security risks. It is explicitly stated that using this tool may violate Baidu's terms of service, potentially leading to account restrictions. Additionally, the project is licensed under the PolyForm Noncommercial License, prohibiting commercial use.
