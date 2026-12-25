# Third-Party Notices & Upstream Licensing

`open-game-studio` is a vendor-neutral Agent Plugin that integrates workflows, recipes, and hardened helper tooling for 32 upstream open-source repositories reviewed at pinned commits on 2026-12-23 (20) and 2026-12-25 (12). No third-party runtime binaries or compiled libraries are vendored inside this plugin; games you build install upstream packages directly from their official registries or releases under their respective licenses.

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
| `ahujasid/mcp-for-blender` | `ed60f22a` | GPL-3.0-or-later since 2.4.0 (2.3.4 and earlier: MIT) | Separate tool that lets an agent control Blender. No code is copied here. The licence does not cover models you make with it. |
| `IanCadle/Ultra-Water` | `30ea65ec` | MIT, with parts from three.js, Dave Hoskins and Epic Games / Sébastien Hillaire (all MIT) | Copy both `LICENSE` and `THIRD_PARTY_NOTICES.md` into any game that uses its source. |
| `maxliebscher/WeedsJS` | `228c3809` | MIT | Grass and plants. Not on npm; install from the pinned commit. |
| `nv-tlabs/kimodo` | `e1c219c9` | Code: Apache-2.0. Weights: NVIDIA Open Model License. `Kimodo-SMPLX-RP-v1` weights: non-commercial research only. Text model: Meta Llama 3 licence | Motion from text. Read all the terms before downloading. |
| `VAST-AI-Research/UniRig` | `6793c664` | Code: MIT, but includes GPL-3.0 Michelangelo code. Weights: MIT. Training data: CC-BY-4.0 | Automatic rigging. Use as a separate tool; do not copy its code into a game. |
| `img2threejs/img2threejs` | `d4a67955` | Apache-2.0 | Agent skill that rebuilds a picture as Three.js shapes. |
| `ZyFou/ProceduralTerrains` | `c3c3920f` | MIT (npm package); GPL-3.0-or-later (separate Blender plugin) | Terrain (`procedural-terrains`). |
| `patch-gg/pixelfx` | `5294518c` | MIT, with a notice file. The Patch Pixel font is not open source | Pixel-art effects. Not on npm; install from the pinned commit. Do not ship the font. |
| `google-ai-edge/mediapipe` | `e41c6b62` | Apache-2.0 | Hand, face and body tracking (`@mediapipe/tasks-vision`). |
| `mxgmn/WaveFunctionCollapse` | `de7d22e7` | MIT (code). Many sample pictures belong to others | Layouts from an example picture. Draw your own samples. The bundled tile solver is original code. |
| `takram-design-engineering/three-geospatial` | `b012ad06` | MIT | Sky, haze and clouds (`@takram/three-atmosphere`, `@takram/three-clouds`, `@takram/three-geospatial`). |
| `pmndrs/postprocessing` | `a1f10355` | Zlib. Demo textures: CC-BY-4.0. Demo colour lookup files: no licence | Bloom, anti-aliasing and tone mapping (`postprocessing`). Do not copy the demo files. |

## Adapted Workflow Ideas

The eight-stage workflow, the grey-box rules, the starting numbers for game feel, and the rule of picking two to four libraries are adapted and rewritten from [`seeconever/game-studio`](https://github.com/seeconever/game-studio) at commit `05f0294`. It is a source of ideas and a curated list, not one of the 32 repositories above. Its licence:

```text
MIT License

Copyright (c) 2026 seeconever

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
