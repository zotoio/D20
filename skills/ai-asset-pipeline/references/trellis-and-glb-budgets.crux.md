---
generated: 2026-12-30 01:00
sourceChecksum: "281951326"
cruxLevel: 40
beforeTokens: 480
afterTokens: 440
reducedBy: 8%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# TRELLIS, TRELLIS.2 and GLB Budgets

```crux
⟦CRUX:trellis-and-glb-budgets.md
Ρ{TRELLIS/TRELLIS.2 image-to-3D + GLB triangle budgets}
Κ{use=3D GLBs from images on local NVIDIA GPU | check GLB vs triangle budget}

R.read{trellis-and-material-maker.crux.md before installing (Installer strategies from zoto)}

E{microsoft/TRELLIS: 16 GB NVIDIA VRAM, Linux → high-craft 3D GLB
  microsoft/TRELLIS.2: 24 GB NVIDIA VRAM (ideal on zoto RTX 4090) → native PBR O-Voxel meshes}

P.licence{core code+weights MIT; check sub-dependency licences first
  nvdiffrast, JeffreyXiang nvdiffrec_render, diffoctreerast, FlexiCubes: non-commercial research terms
  TRELLIS.2 loads BiRefNet with trust_remote_code=True; references Meta gated DINOv3
  show these to the user before installing}

R.install{scripts/setup_local_gpu.py → ~/.local/share/ogs-local-gpu
  resume partial installs in place; never delete venvs
  CUDA extensions: --no-build-isolation + build deps
  companion decoder under microsoft/TRELLIS-image-large/ckpts/ for local loads
  one GPU job at a time; Gradio on 127.0.0.1}

Φ.budgets{characters/heroes: <= 30,000 tris, 1024x1024 textures
  props: <= 5,000 tris
  hero asset build + Jev asset gate: < 25,000 tris (default 24500, hard cap 24999)
  uhd_production desktop LOD0: can be much higher; LODs for web/mobile (quality-presets.json)}

Λ{stdlib triangle-budget check; no network or GPU}
    python3 <this-skill-dir>/scripts/check_glb_budget.py --max-tris 30000 public/assets/models/hero.glb
  --help for exit codes; fail → decimate and re-bake in Blender
⟧
```
