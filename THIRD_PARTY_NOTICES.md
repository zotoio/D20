# Third-Party Notices & Upstream Licensing

`open-game-studio` is a vendor-neutral Agent Plugin that integrates workflows, recipes, and hardened helper tooling for 20 upstream open-source repositories reviewed at pinned commits on 2026-12-23. No third-party runtime binaries or compiled libraries are vendored inside this plugin; games you build install upstream packages directly from their official registries or releases under their respective licenses.

## Reviewed Repositories & Licenses

| Repository | Pinned Commit | License | Notes |
| --- | --- | --- | --- |
| `Donchitos/Claude-Code-Game-Studios` | `abc0de79` | MIT | Workflow concepts, genre defaults, and stage gates adapted without Claude-only hooks or phone-home checks. |
| `htdt/godogen` | `07eaa1d1` | MIT | Multi-engine silent-failure notes, capture patterns, and asset utility designs adapted with hardened input checks. |
| `majidmanzarpour/threejs-game-skills` | `def2d5b2` | MIT | Director routing, visual scorecard, evidence manifest, and canvas inspection concepts adapted for cross-agent use. |
| `mrdoob/three.js` | `c305cdfb` | MIT | 3D browser renderer (`three`). |
| `phaserjs/phaser` | `f23171b8` | MIT | 2D HTML5 game framework (`phaser` v4.x). |
| `mapeditor/tiled` | `16425af0` | GPL-2.0-or-later (`tiled` editor & plugins); BSD-2-Clause (`libtiled`, `tmxrasterizer`, `tmxviewer`); BSD-3-Clause (`qtpropertybrowser`) | Map data you author in Tiled is yours; do not link GPL editor code into proprietary binaries (`libtiled` is BSD-2-Clause). |
| `dgreenheck/ez-tree` | `dcf309bd` | MIT | Procedural 3D trees (`@dgreenheck/ez-tree`). |
| `dimforge/rapier` | `475caa3f` | Apache-2.0 | 2D/3D Rust/WASM physics (`@dimforge/rapier3d-compat`, `@dimforge/rapier2d-compat`). |
| `jrouwe/JoltPhysics` | `f1b2b0a1` | MIT | High-performance 3D physics (C++ / Godot 4 built-in / `jolt-physics` WASM). |
| `Alchemist0823/three.quarks` | `9d0445c5` | MIT | Batched WebGL/WebGPU VFX particle system (`three.quarks`). |
| `Mesh2Motion/mesh2motion-app` | `342da149` | MIT (code) / CC0-1.0 (3D models, rigs, animations) | Browser rigging and animation tool with 170+ CC0 animations. |
| `pixiv/three-vrm` | `d381848d` | MIT | VRM 0.x/1.0 avatar loader for Three.js (`@pixiv/three-vrm`). |
| `Mugen87/yuka` | `10591304` | MIT | Game AI library (`yuka`; unmaintained upstream since Jan 2023, zero runtime dependencies). |
| `Orama-Interactive/Pixelorama` | `9d7d2427` | MIT | Open-source pixel art and sprite animation editor. |
| `ACE-Step/ACE-Step-1.5` (alias `ACE-Music/ACE-Step-1.5`) | `2e59c9d0` | MIT | Open-source AI music generation model and FastAPI server. |
| `Tonejs/Tone.js` | `d5295693` | MIT | Web Audio synthesis and scheduling framework (`tone`). |
| `colyseus/colyseus` | `f165c5ef` | MIT | Authoritative Node.js multiplayer server (`colyseus`, `@colyseus/sdk`, `@colyseus/schema`). |
| `tauri-apps/tauri` | `3da58562` | Apache-2.0 OR MIT | Desktop (and mobile) WebView app bundler (`@tauri-apps/cli`, `@tauri-apps/api`). |
| `ionic-team/capacitor` | `3172354a` | MIT | Native iOS/Android bridge for web games (`@capacitor/core`, `@capacitor/cli`, `@capacitor/ios`, `@capacitor/android`). |
| `itchio/butler` | `92d7dd6b` | MIT | Incremental patch uploader for itch.io. |

## Local-GPU Pipeline Upstreams (Optional Install, 2026-12-26)

Not vendored in the plugin. Install via `skills/ai-asset-pipeline/scripts/setup_local_gpu.py` at pins in `skills/ai-asset-pipeline/references/upstream-pins.json`.

| Repository | Pinned Commit | License | Role |
| --- | --- | --- | --- |
| `Comfy-Org/ComfyUI` | `42fcf290e59d` | GPL-3.0 | ComfyUI host (loopback) |
| `Tongyi-MAI/Z-Image` | `26f23eda626f` | Apache-2.0 | Z-Image-Turbo |
| `black-forest-labs/flux2` | `50fe51627778` | Apache-2.0 | FLUX.2 klein 4B |
| `microsoft/TRELLIS.2` | `75fbf0183001` | MIT (+ NVIDIA deps) | Image→3D default |
| `Tencent-Hunyuan/Hunyuan3D-2.1` | `cb8965df64dd` | Tencent Hunyuan Community | Opt-in image→3D |
| `VAST-AI-Research/SkinTokens` | `273b691d3598` | Apache-2.0 | Rigging |
| `nv-tlabs/kimodo` | `e1c219c99b4b` | NVIDIA Source Code | Motion |
| `QwenLM/Qwen3-TTS` | `022e286b98fb` | Apache-2.0 | Voice |
| `Stability-AI/stable-audio-3` | `4007b6f2987b` | Stability Community | SFX |
| `donmccurdy/glTF-Transform` | npm `@gltf-transform/cli` | MIT | GLB compression/LOD |

### NVIDIA dependencies (default TRELLIS.2 install on studio hosts)

| Repository | Pinned Commit | License | Role |
| --- | --- | --- | --- |
| `NVlabs/nvdiffrast` | `253ac4fcea7d` | NVIDIA Source Code License | TRELLIS.2 rendering / export |
| `NVlabs/nvdiffrec` | `abf3a34b1eb6` | NVIDIA Source Code License | TRELLIS.2 PBR split-sum |
