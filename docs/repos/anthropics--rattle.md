---
title: anthropics/rattle
source: https://github.com/anthropics/rattle
stars: 31030
category: Languages & Runtimes
---

# anthropics/rattle

- **URL**: https://github.com/anthropics/rattle
- **Stars**: 31030
- **Language**: Rust
- **Category**: Languages & Runtimes
- **Topics**: None

## What it does
Rattle is a Rust-like, dependently-typed programming language designed for end-to-end verification of general-purpose programs, ensuring memory safety and functional correctness. It includes a compiler, program logic, and a standard library, enabling the development of high-performance applications with strong correctness guarantees.

## Why it's interesting
Rattle differentiates itself by combining fast compilation and execution with formal verification capabilities, aiming for 10x faster debug builds than Rust. Its unique approach to contracts and proofs, alongside a verified backend, positions it as a tool for high-assurance software development, particularly in systems programming.

## How it works
Rattle functions are annotated with `requires` and `ensures` contracts, which are expressed in AnTT, a dependent type theory and proof assistant. The compiler translates Rattle source code into an intermediate representation (MIR) with fully defined formal semantics, which is then lowered to x86 executables via verified backends. However, the frontend's compilation of Rattle source to MIR is currently trusted, as the surface language lacks defined semantics. The repository also includes a formal model of x86 processors and Linux processes, but the proofs about Rattle's compiler do not strictly carry over to the `rattle` executable due to dependencies on unverified components.

## Get started in 5 minutes
To get started, build the Rattle compiler by following the instructions in the [building from source](https://github.com/anthropics/rattle/rattle/README.md#building-from-source) section of the README. Then, read the [guide](https://github.com/anthropics/rattle/rattle/docs/GUIDE.md) to learn how to write Rattle programs.

## Watch out for
Rattle is marked as a research preview, not maintained, and not accepting contributions. It is not security audited, making it unsuitable for deployment or verification of untrusted code. The README highlights known holes in both Rattle and AnTT, and emphasizes that proofs do not guarantee safety against hostile build files or memory corruption. Additionally, the toolchain relies on unverified components, and the current implementation only supports x86-64 Linux.
