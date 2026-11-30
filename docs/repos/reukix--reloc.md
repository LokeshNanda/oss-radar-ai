---
title: Reukix/Reloc
source: https://github.com/Reukix/Reloc
stars: 3949
category: Developer Tools
---

# Reukix/Reloc

- **URL**: https://github.com/Reukix/Reloc
- **Stars**: 3949
- **Language**: Swift
- **Category**: Developer Tools
- **Topics**: None

## What it does
Reloc is an iOS application that simulates GPS location for iPhone and iPad devices by creating a virtual accessory connection using the iAP2 protocol. It allows users to inject location data without needing physical devices or additional software, supporting various coordinate formats and providing features like route simulation and virtual joystick control.

## Why it's interesting
Unlike typical location spoofing tools that rely on network manipulation or developer APIs, Reloc operates at the accessory level, making it more robust against system checks. It also supports a wide range of languages and offers detailed features for both casual users and developers, such as GPX import/export and real-time location updates.

## How it works
Reloc utilizes the CoreAccessories framework to create a virtual accessory that communicates with iOS's location services. It sends NMEA-0183 messages to simulate GPS data, allowing the system to recognize the device as a standard GPS accessory. The README indicates that it requires valid MFi-v3 credentials for operation and mentions that the project has been discontinued, meaning no further updates or support will be provided.

## Get started in 5 minutes
To try Reloc, download the precompiled IPA from the GitHub Releases page, install it on your device (ensuring you have the necessary MFi credentials if building from source), and follow the instructions in the README to start simulating locations via the app's interface.

## Watch out for
The project is marked as discontinued, which means it will not receive updates or support, potentially leading to compatibility issues with future iOS versions. Additionally, users must ensure compliance with local laws regarding location spoofing, as misuse could lead to legal consequences. The application is licensed under AGPL-3.0, requiring any derivative works to also be open-sourced under the same license.
