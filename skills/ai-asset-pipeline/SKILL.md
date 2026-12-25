---
name: ai-asset-pipeline
description: Source, generate, slice, and validate 2D sprites, PBR textures, 3D GLB models, Blender headless meshes, and voice/SFX assets using local-first GPU tools, Blender bpy scripts, or paid APIs (OpenAI GPT-Image, Gemini Image/TTS/Lyria, Tripo 3D, ElevenLabs) with strict cost-confirmation and secret-handling rules. Also covers driving a live Blender through Blender MCP and turning a picture into Three.js code with img2threejs. Includes grid_slice.py for sprite kits and find_loop_frame.py for seamless sprite animation loops. Use whenever a game needs generated art, textures, 3D props, or voice assets.
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.1.0"
  repos: htdt/godogen, majidmanzarpour/threejs-game-skills, ahujasid/mcp-for-blender, img2threejs/img2threejs
---

# AI & Procedural Asset Pipeline

Pick the asset source from the user's constraints (**"free / local only"**, a **budget**, or **"best quality"**):

1. **Check available keys first** (without exposing values): run `game-director/scripts/probe_credentials.mjs`.
2. **Confirm before any paid call:** State the per-asset and total estimated cost before triggering the first paid API request. If the user asked for free/local or keys are missing, use local tools, Blender `bpy`, or procedural Canvas/Three.js kits.
3. **Track every asset in the project's `README.md`** with real-world scene scale (`Size` column — generated 3D GLBs default to `1.0` tall with no real scale):

| Name | Description | Scene Size | Path | Source / Cost |
| --- | --- | --- | --- | --- |
| `hero` | stylized scout T-pose GLB | `1.8m tall` | `public/assets/models/hero.glb` | local / Blender |
| `icons` | 2x2 HUD item kit sliced | `128x128 px` | `public/assets/ui/sword.png` | GPT-Image / 2.2¢ |

## 1. Local & Zero-Cost Asset Paths

- **Blender headless (`blender -b -P make_prop.py`):** Best for mechanical/articulated 3D assets (turrets, vehicles, snap-together level kits, clean collision proxies, decimating or re-pivoting generated GLBs), exported with `bpy.ops.export_scene.gltf(filepath=..., export_format='GLB')`.
- **Live Blender (Blender MCP) and picture-to-code (img2threejs):** read `references/blender-mcp-and-img2threejs.md`. Use a headless script when one will do; it can be repeated and gives the agent less control over the computer.
- **Procedural kits:** Repeated props, decals, skyboxes, foliage (`engine-3d-threejs` + `@dgreenheck/ez-tree`), particle textures (`vfx-and-particles`), and `Tone.js` SFX (`audio-and-music`).
- **Local GPU generators (`godogen_assets` / `ACE-Step 1.5`):** Run sequentially (one GPU job at a time), pass explicit `-o` paths inside the game repo, and budget game characters around `<= 30,000` triangles and `1024x1024` textures.

## 2. Sprite Kits & Animation Loops (Bundled Scripts)

- **Slice a generated 2x2 or 3x3 sprite kit into clean RGBA PNGs** (sanitized filenames, confined inside output dir):
  ```bash
  python3 <this-skill-dir>/scripts/grid_slice.py kit.png -o public/assets/ui/ --grid 2x2 --names "sword,shield,potion,helm"
  ```
- **Find the cleanest seamless loop frame in an exported frame sequence:**
  ```bash
  python3 <this-skill-dir>/scripts/find_loop_frame.py frames/ --skip 10 --min-gap 5
  ```
- **Small sprites & facing:** Generate bold readable silhouettes at `>= 128px` (or slice a kit), generate one horizontal facing and flip in-engine so left/right stay consistent, and trim transparent alpha haze (`alpha <= 16` → `0`) on transparent PNGs.

## 3. Paid API Workflows & Security Contract

Read `references/providers-and-blender.md` for provider model tables, batch pricing, Tripo 3D checkpointing, and headless Blender export templates.

**Mandatory security rules (from audit of upstream asset scripts):**
- **Env vars only — NEVER `--api-key` on CLI argv:** Passing secrets as command-line arguments leaks them in process lists (`ps`) and shell history.
- **HTTPS-only downloads & sanitized filenames:** Validate every provider-returned download URL uses `https://` and sanitize every server-returned `task_id` or key before building an output path (`path.resolve().relative_to(out_dir)`).
- **Never auto-source `~/.bashrc` / `~/.zshrc` inside agent scripts** in untrusted workspaces; rely on explicit environment variables injected by the user's shell or secrets manager.
- **Use checkpoints for multi-stage 3D jobs:** Record task IDs (never API keys or signed URLs!) and inspect the base GLB before spending credits on rigging/retargeting.
