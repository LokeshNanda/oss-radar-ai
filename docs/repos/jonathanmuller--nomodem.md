---
title: jonathanmuller/NoModem
source: https://github.com/jonathanmuller/NoModem
stars: 10309
category: Other
---

# jonathanmuller/NoModem

- **URL**: https://github.com/jonathanmuller/NoModem
- **Stars**: 10309
- **Language**: C
- **Category**: Other
- **Topics**: None

## What it does
NoModem allows an ESP32-S3 microcontroller to function as a 4G LTE phone without a modem chip or SIM card, using its Wi-Fi radio as a software-defined radio (SDR). It supports real IP, UDP, and TCP sockets, and includes a receive-only cell scanner.

## Why it's interesting
This project is notable for enabling LTE connectivity on a low-cost microcontroller, leveraging software-defined radio techniques instead of traditional hardware modems. It provides a unique approach to mobile networking by using a SoftSIM, which is a file-based SIM profile, thus eliminating the need for physical SIM cards.

## How it works
The ESP32-S3 processes LTE signal protocols using software, with components from existing open-source projects like esp-sdr and srsRAN. It captures raw I/Q samples from the Wi-Fi radio and processes them to communicate over LTE. The project includes a cell scanner that can receive LTE signals, but transmitting is restricted to controlled lab environments due to regulatory concerns. The README does not specify the exact limitations of the current implementation, such as the maximum number of concurrent connections or specific performance metrics under load.

## Get started in 5 minutes
To try it, connect an ESP32-S3 to your computer, flash the cell scanner firmware using the provided commands, and run the `scan` command to detect LTE cells. You can do this without a SoftSIM initially, just to test the scanner functionality.

## Watch out for
The project is still in development, with several features marked as not yet implemented, such as support for 20 MHz cells, IPv6, and SMS. Additionally, transmitting on LTE frequencies is illegal without proper authorization, and users must ensure they operate within legal constraints. The project is licensed under AGPL-3.0, which may impose restrictions on commercial use.
