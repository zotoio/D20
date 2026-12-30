---
generated: 2026-12-30 01:00
sourceChecksum: "714703880"
cruxLevel: 40
beforeTokens: 520
afterTokens: 444
reducedBy: 15%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Asset Sourcing and Tracking

```crux
⟦CRUX:asset-sourcing-and-tracking.md
Ρ{asset source, zero-cost paths, README tracking}
Κ{use=choose source | zero-cost route | record added assets}

R.pick{←user: "free / local only" | budget | "best quality"
  1 keys first ¬expose: ../game-director/scripts/probe_credentials.mjs
  2 ⊛confirm paid first → paid-asset-apis.crux.md
    free/local|missing keys → local tools | Blender bpy | procedural Canvas/Three.js kits
  3 track ∀asset in project README.md}

R.local{
  blender -b -P make_prop.py → mechanical/articulated 3D
    (turrets, vehicles, snap-together level kits, clean collision proxies, decimate/re-pivot GLBs)
    bpy.ops.export_scene.gltf(filepath=..., export_format='GLB')
    template+Blender 5.2.1 quirks: providers-and-blender.crux.md
  live Blender MCP + img2threejs: blender-mcp-and-img2threejs.crux.md
    headless script ≻ when enough (repeatable; less host control)
  procedural kits: props/decals/skyboxes/foliage (engine-3d-threejs + @dgreenheck/ez-tree)
    particles (vfx-and-particles); Tone.js SFX (audio-and-music)
  local GPU: microsoft/TRELLIS, microsoft/TRELLIS.2, godogen_assets → trellis-and-glb-budgets.crux.md}

R.track{∀asset in README.md + real-world scene scale
  Size ! : generated 3D GLBs default 1.0 tall, no real scale
  | Name | Description | Scene Size | Path | Source / Cost |
  | `hero` | stylized scout T-pose GLB | `1.8m tall` | `public/assets/models/hero.glb` | local / Blender |
  | `icons` | 2x2 HUD item kit sliced | `128x128 px` | `public/assets/ui/sword.png` | GPT-Image / 2.2¢ |}
⟧
```
