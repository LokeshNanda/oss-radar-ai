---
title: anomalyco/bloodshot
source: https://github.com/anomalyco/bloodshot
stars: 5327
category: Other
---

# anomalyco/bloodshot

- **URL**: https://github.com/anomalyco/bloodshot
- **Stars**: 5327
- **Language**: C
- **Category**: Other
- **Topics**: None

## What it does
Bloodshot is a code-first film studio that allows users to create films by writing code in the Blood programming language. It integrates various film production processes, including 3D modeling, path tracing, simulation, and sound mixing, into a single codebase.

## Why it's interesting
Bloodshot stands out by enabling filmmakers to write their films in code rather than using traditional GUI-based applications. This approach allows for deterministic rendering and fast iteration, making it suitable for developers and technical artists who prefer a programmatic method of film creation.

## How it works
Bloodshot compiles films into a single native binary and supports features like hardware-accelerated path tracing, 3D modeling, and sound synthesis. It uses a unique architecture that allows each frame to render independently, ensuring consistent output across different machines. The README mentions that it targets Blood version `0.0.23`, but does not provide detailed architectural diagrams or a comprehensive overview of its internal workings.

## Get started in 5 minutes
To quickly try Bloodshot, you can install it using Homebrew on macOS or Linux with the command: `brew install anomalyco/tap/bloodshot`. Alternatively, you can run the install script provided in the README: `curl -fsSL https://anoma.ly/release/bloodshot/cli/stable/install | sh`. After installation, follow the example commands to build and render a sample film.

## Watch out for
Bloodshot is in an early development stage (`0.1.0`), which means it may undergo significant changes without backward compatibility before reaching version `1.0`. Users should be cautious about potential instability and the lack of extensive documentation, as the README does not cover all features or provide exhaustive examples.
