---
name: game-director
description: Entrypoint and orchestrator for designing, building, upgrading, polishing, and shipping 2D or 3D games across any agent client. Runs a short genre-aware brief, checks the computer's hardware, picks two to four fitting libraries from a security-reviewed catalog of 32 open-source repositories, and takes the game through eight stages that prove it is fun in grey boxes before any art, with user checkpoints, security defaults and test evidence. Use for any broad request to make, improve, or ship a game.
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.1.0"
  repos: Donchitos/Claude-Code-Game-Studios, majidmanzarpour/threejs-game-skills, seeconever/game-studio (workflow ideas)
---

# Game Director

Own the end-to-end game outcome: a playable core loop first, then the visual, audio, AI, physics, and packaging depth the user's request actually calls for, backed by verifiable runtime evidence.

This skill works identically across any Agent Plugins or Agent Skills client. Use whatever file, shell, question, and delegation tools the active host provides; never assume client-specific slash commands or hook names.

## 1. Read Scope Before Planning

The user's own words set the bar:
- **"Make a quick prototype / small arcade game"** → Minimal rigor: one short brief, a grey-box slice that is fun and feels right, basic pixel/smoke verification, and stop.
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

## 3. Choose the Stack

### Check the computer, then pick two to four libraries

```bash
node <this-skill-dir>/scripts/probe_hardware.mjs          # system, GPU memory, Blender, Node, pnpm
node <this-skill-dir>/scripts/check_stack.mjs --list      # every library, with licence and hardware needs
node <this-skill-dir>/scripts/check_stack.mjs rapier three.quarks weedsjs --commercial
```

- **Pick by the game:** one for the core action, one for the world, one for hits or light, and at most one unusual extra. The engine does not count. Ask first whether a few lines of your own code would do.
- **Tell the user what you left out** and why, in one line.
- `check_stack` prints **STOP** (cannot run here, or the picks clash), **ASK** (needs the user's yes: paid service, model licence, or running outside code) and **WARN**, plus the `three` version to use. Do not download anything while a STOP or an unanswered ASK remains.
- Pass `--commercial` if the game might ever earn money. Some models have their own licence, separate from the code.
- The probe cannot see the player's device. Set phone budgets from the brief.

### Find the skill

Match the brief to the right specialist skills — **load them phase-by-phase as each phase begins**, not all upfront:

| Need | Skill | Primary Tools / Libraries |
| --- | --- | --- |
| Grey-box prototype, balance bots, controls and hit feel | `greybox-and-feel` | Bundled starter and bots |
| 2D browser or mobile game, tilemaps, pixel art | `engine-2d-phaser` | Phaser 4, Tiled, Pixelorama |
| 3D browser world, foliage, PBR lookdev, shaders | `engine-3d-threejs` | Three.js, EZ-Tree, Vite + TypeScript |
| Desktop native 2D/3D (editor or Rust ECS) | `engine-native-godot-bevy` | Godot 4 (GDScript/C# + Jolt), Bevy |
| Sky, light, reflections, water, grass, terrain | `worlds-and-atmosphere` | three-geospatial, postprocessing, Ultra Water, WeedsJS, procedural-terrains |
| Random dungeons, mazes and maps that can be finished | `procedural-levels` | Bundled tile solver, WaveFunctionCollapse |
| Hand, face or body control by webcam | `gesture-controls` | MediaPipe |
| Rigid bodies, vehicles, ragdolls, destruction, CCD | `physics-and-destruction` | Rapier 2D/3D, Jolt Physics |
| Fire, smoke, explosions, trails, optical impact | `vfx-and-particles` | three.quarks (WebGL & WebGPU), pixelfx |
| 3D heroes, anime avatars, rigging, 170+ animations | `characters-and-animation` | Mesh2Motion, three-vrm, UniRig, Kimodo |
| Autonomous enemies (vision, memory, chase, NavMesh) | `game-ai-yuka` | Yuka |
| Procedural synths, adaptive soundtrack, AI music | `audio-and-music` | Tone.js, ACE-Step 1.5 |
| Generated 2D sprites, 3D GLBs, voice lines, Blender | `ai-asset-pipeline` | Local GPU / Blender / paid APIs, Blender MCP, img2threejs |
| Authoritative online multiplayer & rooms | `multiplayer-colyseus` | Colyseus 0.18 |
| QA captures, profiling, PC/Mac/iOS/Android/itch.io | `package-and-ship` | Canvas inspector, Tauri 2, Capacitor 9, butler |

**Engine selection rule of thumb:**
- Remote/shareable browser 2D → `engine-2d-phaser` (Phaser 4 + Tiled + Pixelorama)
- Remote/shareable browser 3D → `engine-3d-threejs` (Three.js + Rapier/Jolt + three.quarks + Tone.js)
- Desktop native or deterministic video/cutscene rendering → `engine-native-godot-bevy` (Godot 4 with Jolt Physics, or Bevy for Rust ECS)

## 4. The Eight Stages

Prove the game is fun with plain boxes before paying for art. Scale the depth to the rigor tier in `references/production-gates.md`.

| Stage | Done when | Skill |
| --- | --- | --- |
| 1. Pitch | One sentence: "You [verb] a [thing] through [place], and [what goes wrong]" | this skill |
| 2. Grey box | Playable start to finish in flat boxes, and the bot gates pass. **Stop: show the user** | `greybox-and-feel` |
| 3. Fun check | The user played three rounds and wanted a fourth | `greybox-and-feel` |
| 4. Game feel | Controls respond at once and hits land. **Stop: show the user** | `greybox-and-feel` |
| 5. Lighting and reflections | One sun, one sky and one colour plan, still on boxes. **Stop: show the user** | `worlds-and-atmosphere` |
| 6. World and biomes | Real shapes, characters and enemies in place of the boxes | `worlds-and-atmosphere`, `characters-and-animation`, `game-ai-yuka`, `procedural-levels` |
| 7. VFX and audio | The main action, hit, reward and loss can each be seen and heard | `vfx-and-particles`, `audio-and-music` |
| 8. Playtest | At least three rounds, each fixing the worst problem found; the last one is clean | `package-and-ship` |

**How the stops work**
- At a stop, give the user the link or build, the controls, and one question. End the turn and wait. Record the answer in `artifacts/game-progress.md`.
- Only the user can pass the fun check. Bots prove a game is fair, not fun.
- If the user asked you to finish without stopping, or nobody can answer, carry on. Mark each skipped stop as **not confirmed** in the progress file and in the final report.
- Do not start paid or slow asset jobs before the fun check passes. The work may be thrown away.
- Skip stages that do not apply. A narrow edit to an existing game needs none of them; a card game has little to light. Say what you skipped.
- Commit after each working step, so a bad idea is easy to undo.

Packaging (Tauri, Capacitor) and publishing (`butler --dry-run` first) come after stage 8, and only when requested.

For larger jobs, `references/studio-roles.md` says who owns what when work is split between agents.

## 5. Credentials, Cost, and Security Contract

- **Probe credentials safely** without reading secret values or sourcing untrusted shell rc files:
  ```bash
  node <this-skill-dir>/scripts/probe_credentials.mjs
  ```
  It inspects `process.env` only and prints `KEY=SET` or `KEY=MISSING`.
- **Confirm before spending:** Always state an estimated cost and get explicit user approval before the first paid image/3D/audio API call.
- **Confirm before publishing:** Never run live `butler push`, store uploads, or public releases without a passing dry-run/preview and explicit user approval.
- **Confirm before a model licence:** Model weights can have different terms from their code. Show the user the terms before downloading.
- **Keep local servers on loopback:** Bind Vite (`127.0.0.1`), ACE-Step (`127.0.0.1:8001`), Kimodo (`SERVER_NAME=127.0.0.1`), and debug servers to localhost.
- **Package manager:** Use `pnpm` for JavaScript dependencies and install current patched stable versions (`vite >= 8.3.7`, `@capacitor/android|ios >= 8.5.1` or `9.x`, Tauri `>= 2.11.1`).

## 6. Evidence Verification

Before claiming a browser game is complete, declare the expected viewport/state captures in `artifacts/evidence.json` (see `references/evidence-manifest.md`), capture them with `package-and-ship/scripts/inspect_canvas.mjs`, and verify coverage:

```bash
python3 <this-skill-dir>/scripts/check_evidence.py ./my-game --manifest artifacts/evidence.json
```

Report what actually ran, observed metrics, controls, local URL or build artifact, and any remaining limitations. Never substitute a completion claim for missing evidence.
