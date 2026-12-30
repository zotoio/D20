---
generated: 2026-12-30 01:00
sourceChecksum: "950545472"
cruxLevel: 40
beforeTokens: 281
afterTokens: 311
reducedBy: -11%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Physics Engine Selection

```crux
⟦CRUX:engine-selection.md
Ρ{Physics engine selection; custom arcade math | Rapier | Jolt, or installing one}

Γ.ladder{
 1. Custom arcade math — lane dodgers, deterministic rails, simple pickup overlaps where authored feel ≻ simulation
 2. Rapier (default for browser 2D & 3D) — @dimforge/rapier3d-compat (@^0.21.0, Apache-2.0) | @dimforge/rapier2d-compat (@^0.21.0); zero Vite WASM-plugin friction because -compat inlines WASM binary; best for platformers, character controllers, puzzles, mini golf, rigid-body stacks, sensors, CCD projectiles, destructible props
 3. Jolt Physics (large worlds, vehicles, ragdolls, Godot 4) — jolt-physics (@^1.1.2, MIT) in browser WASM (jolt-physics/wasm-compat for zero-config bundling, jolt-physics/wasm with ?url locateFile for smaller initial JS, or jolt-physics/wasm-compat-multithread when serving COOP/COEP headers), C++ native, or built into Godot 4 (physics/3d/physics_engine="Jolt Physics")
}

R.install{install with pnpm; package commands in skill SKILL.md}
⟧
```
