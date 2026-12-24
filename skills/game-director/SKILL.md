---
name: game-director
description: Entrypoint and orchestrator for designing, building, upgrading, polishing, and shipping 2D or 3D games across any agent client. Runs a short genre-aware brief, picks the right engine and libraries from the 20-repo open-source stack, enforces stage gates and security defaults, and coordinates specialist skills phase-by-phase with browser or headless verification evidence. Use for any broad request to make, improve, or ship a game.
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.0.0"
---

# Game Director

Own the end-to-end game outcome: a playable core loop first, then the visual, audio, AI, physics, and packaging depth the user's request actually calls for, backed by verifiable runtime evidence.

This skill works identically across any Agent Plugins or Agent Skills client. Use whatever file, shell, question, and delegation tools the active host provides; never assume client-specific slash commands or hook names.

## 1. Read Scope Before Planning

The user's own words set the bar:
- **"Make a quick prototype / small arcade game"** → Minimal rigor: one short brief, a playable first slice, basic pixel/smoke verification, and stop.
- **"Polished / premium / AAA / showcase / release-ready / less basic"** → Standard or Full rigor: authored silhouettes and materials, event-driven audio, target-viewport captures, visual scorecard (`>= 2.3` average, no category below `2`), and bot or scripted playtest evidence.
- **Narrow edit to an existing game** → Preserve unrelated systems; load only the affected specialist skill(s) and verify the changed path.

## 2. One-Round Brief (Skip Only When Already Clear)

When starting a new game from an open-ended prompt ("make me a game", "a survivors-like", "a 3D racer"):

1. Read `references/genre-catalog.md` to match the genre(s) and pull sensible defaults (camera, core loop, feel variants, enemy variety floor, and mashup lead rules).
2. Ask **at most one round** of concise questions covering only what the user's prompt left open (defaults marked `(usual)`):
   - Core hook / feel variant (or 2–3 one-line pitches if the prompt had no hook yet)
   - Engine / target surface (browser 2D, browser 3D, desktop native Godot/Bevy, mobile, or multiplayer)
   - Visual direction (camera, mood, art pipeline: procedural, pixel art, or AI-generated assets — and budget/local-only preference)
   - Win/loss rhythm and whether they want a playable slice or a single-mechanic spike
3. Record the result concisely in `design/game-brief.md` with:
   - **Player promise** (1 sentence)
   - **Core loop contract**: `Player does [verb] to achieve [objective] while [pressure] creates risk; success gives [reward], failure causes [cost/retry].`
   - **Level / encounter plan** (camera view, first 30s decision, escalation, recovery beats)
   - **Art & audio direction** (palette roles, silhouettes, signature detail, audio mood)
   - **Non-goals / Avoid list** (explicit removals always win over genre defaults)

For substantial builds, maintain `artifacts/game-progress.md` (intent, decisions, completed systems, pending asset jobs, open defects, next step) so work survives compaction or multi-session handoffs.

## 3. Choose the Stack (20-Repo Open-Source Matrix)

Match the brief to the right specialist skills — **load them phase-by-phase as each phase begins**, not all upfront:

| Need | Skill | Primary Tools / Libraries |
| --- | --- | --- |
| 2D browser or mobile game, tilemaps, pixel art | `engine-2d-phaser` | Phaser 4, Tiled, Pixelorama |
| 3D browser world, foliage, PBR lookdev, shaders | `engine-3d-threejs` | Three.js, EZ-Tree, Vite + TypeScript |
| Desktop native 2D/3D (editor or Rust ECS) | `engine-native-godot-bevy` | Godot 4 (GDScript/C# + Jolt), Bevy |
| Rigid bodies, vehicles, ragdolls, destruction, CCD | `physics-and-destruction` | Rapier 2D/3D, Jolt Physics |
| Fire, smoke, explosions, trails, optical impact | `vfx-and-particles` | three.quarks (WebGL & WebGPU) |
| 3D heroes, anime avatars, rigging, 170+ animations | `characters-and-animation` | Mesh2Motion, three-vrm |
| Autonomous enemies (vision, memory, chase, NavMesh) | `game-ai-yuka` | Yuka |
| Procedural synths, adaptive soundtrack, AI music | `audio-and-music` | Tone.js, ACE-Step 1.5 |
| Generated 2D sprites, 3D GLBs, voice lines, Blender | `ai-asset-pipeline` | Local GPU / Blender / paid APIs |
| Authoritative online multiplayer & rooms | `multiplayer-colyseus` | Colyseus 0.18 |
| QA captures, profiling, PC/Mac/iOS/Android/itch.io | `package-and-ship` | Canvas inspector, Tauri 2, Capacitor 9, butler |

**Engine selection rule of thumb:**
- Remote/shareable browser 2D → `engine-2d-phaser` (Phaser 4 + Tiled + Pixelorama)
- Remote/shareable browser 3D → `engine-3d-threejs` (Three.js + Rapier/Jolt + three.quarks + Tone.js)
- Desktop native or deterministic video/cutscene rendering → `engine-native-godot-bevy` (Godot 4 with Jolt Physics, or Bevy for Rust ECS)

## 4. Phase-Gated Execution

Follow `references/production-gates.md` scaled to rigor (`minimal`, `standard`, `full`):

1. **Phase 1 — Playable Core Loop:** Scaffold the project, wire real input, deterministic fixed timestep, seeded RNG, win/lose/retry flow, and one representative encounter at final camera scale. A static scene is never "done".
2. **Phase 2 — World, Physics, AI & Characters:** Add tilemaps/foliage, real physics (proxy colliders, never raw hi-poly trimeshes), Yuka perception/steering, and rigged characters/VRM avatars. Kick off slow asset generation jobs in parallel if external/local AI assets are in scope.
3. **Phase 3 — Lookdev, VFX & Audio:** Upgrade lighting, materials, `three.quarks` particle bursts, hitstop/camera shake, HUD hierarchy, and Tone.js or ACE-Step 1.5 music/SFX.
4. **Phase 4 — Verification & Shipping:** Run production build + typecheck, capture target viewports and active gameplay states, verify evidence, then package (Tauri / Capacitor) or preview publish (`butler --dry-run`) only when requested.

## 5. Credentials, Cost, and Security Contract

- **Probe credentials safely** without reading secret values or sourcing untrusted shell rc files:
  ```bash
  node <this-skill-dir>/scripts/probe_credentials.mjs
  ```
  It inspects `process.env` only and prints `KEY=SET` or `KEY=MISSING`.
- **Confirm before spending:** Always state an estimated cost and get explicit user approval before the first paid image/3D/audio API call.
- **Confirm before publishing:** Never run live `butler push`, store uploads, or public releases without a passing dry-run/preview and explicit user approval.
- **Keep local servers on loopback:** Bind Vite (`127.0.0.1`), ACE-Step (`127.0.0.1:8001`), and debug servers to localhost.
- **Package manager:** Use `pnpm` for JavaScript dependencies and install current patched stable versions (`vite >= 8.3.7`, `@capacitor/android|ios >= 8.5.1` or `9.x`, Tauri `>= 2.11.1`).

## 6. Evidence Verification

Before claiming a browser game is complete, declare the expected viewport/state captures in `artifacts/evidence.json` (see `references/evidence-manifest.md`), capture them with `package-and-ship/scripts/inspect_canvas.mjs`, and verify coverage:

```bash
python3 <this-skill-dir>/scripts/check_evidence.py ./my-game --manifest artifacts/evidence.json
```

Report what actually ran, observed metrics, controls, local URL or build artifact, and any remaining limitations. Never substitute a completion claim for missing evidence.
