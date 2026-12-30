---
generated: 2026-12-30 01:00
sourceChecksum: "3782791683"
cruxLevel: 40
beforeTokens: 1268
afterTokens: 984
reducedBy: 22%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# 2D Skeletal Animation (`Rigby2D`) & Text-to-Motion (`HY-Motion-1.0`)

```crux
⟦CRUX:rigby2d-and-hymotion.md
Ρ{2D skeletal Rigby2D + text-to-motion HY-Motion-1.0}
Κ{verified:
  jaisurya-dev-art/rigby2d @ bca60e9c
    MIT OR Apache-2.0 code; proprietary Demo Content License v1.0
  Tencent-Hunyuan/HY-Motion-1.0 @ c71ea6c6
    Tencent HY-Motion 1.0 Community License Agreement}

E.rigby2d{
  OSS 2D skeletal editor + native runtimes:
    Phaser 4, PixiJS 8, Godot 4, Unity, Defold, Cocos Creator, Ren'Py, vanilla JS, Rust
  mesh deform, IK, physics constraints, viseme audio lip-sync, sandboxed stdio MCP
}

Φ.mcp.rigby2d{
  mcpServers.rigby2d{command:"rigby2d-mcp",
    args:["--root","/abs/path/to/your-game/assets/rigs"]}
}

P.rigby2d.mcp{
  path containment: Workspace (src/mcp/tools.js) resolves fs.realpath
    confines ∀ read/write to explicit --root folder(s)
    ⊛ scope --root to game rig dir; ¬/ ¬$HOME
  sandboxed scripting: MCP run_script executes Python inside Pyodide (WebAssembly)
    ¬ host Python (src/mcp/scripting.js)
}

P.rigby2d.licence+sec{
  code + own rigs = MIT OR Apache-2.0
  ⊛ Demo Characters ¬ open source: branding/DEMO-LICENSE.md
    reserves ∀ product/commercial rights to NILA, Rigbytron, Mammoth, scene demo
    incl. banning ML voice training on NILA's voice
    ⊛ never ship demo characters, rigs, or voices in a game
  upgrade Vite before web:dev from source:
    upstream package.json pins "vite": "^8.3.4" (vuln GHSA-p4f5-76q4-ffq7)
    use official desktop (Tauri 2.12.3 >= 2.11.1, strict CSP, signed updates)
    | upgrade vite >= 8.3.7 + bind 127.0.0.1 if building from source
  Tauri: src-tauri/capabilities/default.json allows fs:scope: "**"
    open only trusted .rigby files
  GoatCounter (src/analytics.js) only on rigby2d.com / GitHub Pages
    never localhost or desktop builds
}

E.hymotion{
  Tencent-Hunyuan/HY-Motion-1.0
  https://github.com/Tencent-Hunyuan/HY-Motion-1.0
  text → SMPL-H / FBX 3D humanoid motion; Linux + NVIDIA GPU
  26 GB VRAM HY-Motion-1.0; 24 GB VRAM HY-Motion-1.0-Lite (fits zoto RTX 4090)
}

⊛P.hymotion.licence{
  NOT MIT/Apache — Tencent HY-Motion 1.0 Community License Agreement (License.txt)
  limits apply to BOTH the model AND its generated Outputs
  1. geo: EU, UK, South Korea EXCLUDED
     §§1(l),5(c) forbid using/distributing/displaying model OR Outputs outside Territory
     CANNOT ship game w/ HY-Motion anims to players in EU, UK, or South Korea
     w/o separate written Tencent license
  2. commercial MAU cap: §4 separate Tencent commercial license if >1 million MAU
  3. ¬AI training: §5(b) forbid training/improving other AI w/ Outputs
     §§3(d),5(a) ship Notice file + pass restrictions downstream
  4. ≻ Mesh2Motion (CC0) | Kimodo (Kimodo-SOMA-RP-v1.2, NVIDIA Open Model License)
     for any game targeting global/EU/UK/KR players
     HY-Motion-1.0 only after showing user these exact terms + explicit written approval
     (check_stack.mjs enforces model-license + commercial: check)
}

P.hymotion.sec{
  ⊛ pickle RCE: hymotion/pipeline/motion_diffusion.py:188
    torch.load(ckpt_name, map_location="cpu", weights_only=False)
    loaders.py / t2m_runtime.py use yaml.FullLoader
    smplh2woodfbx.py:556 uses np.load(..., allow_pickle=True)
    load ONLY official Tencent checkpoints in isolated Python venv
    never third-party .ckpt/.pt
  extra-index: requirements.txt:1 --extra-index-url https://gitlab.inria.fr/... for fbxsdkpy
    pins torch==2.5.1 / transformers==4.53.3 (51 OSV advisories)
    dedicated isolated venv; verify fbxsdkpy necessity before adding 3rd-party index
  loopback Gradio only:
    GRADIO_SERVER_NAME=127.0.0.1 python3 gradio_app.py
    never 0.0.0.0 or --share (enforced by hooks/security-guard.mjs)
}
⟧
```
