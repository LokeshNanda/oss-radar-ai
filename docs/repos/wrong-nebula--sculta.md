---
title: wrong-nebula/sculta
source: https://github.com/wrong-nebula/sculta
stars: 12445
category: Developer Tools
---

# wrong-nebula/sculta

- **URL**: https://github.com/wrong-nebula/sculta
- **Stars**: 12445
- **Language**: Rust
- **Category**: Developer Tools
- **Topics**: 3d, 3mf, ai-agents, cad, gltf, mcp, rust, step

## What it does
Sculta is a pure-Rust 3D polyhedral modeling engine designed for AI agents, offering a command-line interface (CLI), WebAssembly (WASM) support, and an MCP server. It replaces the headless Blender workflow with a lightweight binary, enabling efficient 3D modeling and rendering tasks.

## Why it's interesting
Sculta significantly reduces the installation footprint and runtime performance compared to traditional headless Blender, boasting a binary size of approximately 1.7 MB versus Blender's 953 MB. It also features a declarative scripting language (`Sculta-Pipe`) that simplifies the modeling process, making it more accessible for AI integration.

## How it works
Sculta operates using a fast, watertight pure-Rust kernel that handles 3D modeling tasks through a series of chained operations defined in the `Sculta-Pipe` language. It supports various import/export formats and includes a built-in renderer, all while maintaining a low memory footprint. The README does not specify the exact architecture or internal components beyond the Rust kernel and the declarative language, leaving some uncertainty about the underlying implementation details.

## Get started in 5 minutes
To quickly try Sculta, you can run the following command using npm for a zero-install experience:
```bash
npx -y sculta-3d eval --strict --out flange.glb --render flange.png --draw flange.svg <<'EOF'
flange = box(4, 2, 0.4)
  | mat("brushed_steel", color=(0.55, 0.68, 0.85), metallic=0.9, roughness=0.25)
  | cut(cyl(0.5, 1))
  | cut(cyl(0.25, 1), at=[(-1.4,-0.5,0), (-1.4,0.5,0), (1.4,-0.5,0), (1.4,0.5,0)])
section(flange, 0.0)
EOF
```

## Watch out for
Sculta is relatively new, having been created in December 2026, which may imply limited community support and documentation maturity. Additionally, while it claims significant performance improvements over Blender, users should verify these claims through independent testing. Licensing details are not mentioned in the README, which could be a concern for commercial use.
