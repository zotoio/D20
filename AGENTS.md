# Open Game Studio — Agent Instructions

This repository is a vendor-neutral **Agent Plugin (v1.1.0)** combining security-reviewed workflows and integration skills for 32 open-source game-making tools and engines. It works across any Agent Plugins or Agent Skills compatible client (Cursor, Codex, GitHub Copilot, VS Code, Google Antigravity, Kiro, Claude Code, Grok Build, Gemini CLI, OpenHands, and others).

## Entrypoint

For any request to design, build, upgrade, polish, or ship a game, start with **`skills/game-director/SKILL.md`**. It runs a short genre-aware brief when needed and loads specialist skills phase-by-phase instead of pulling every reference into context at once.

**Fun before polish.** New games start as flat grey boxes and move through eight stages. Stop and show the user after the grey box, after game feel, and after lighting. Before adding libraries, run `probe_hardware.mjs` and `check_stack.mjs` from `skills/game-director/scripts/`, and pick two to four.


| Domain | Skill | Stack covered |
| --- | --- | --- |
| Direction & lifecycle | `skills/game-director/SKILL.md` | Briefs, genre defaults, stage gates, QA evidence |
| Grey box, fairness & game feel | `skills/greybox-and-feel/SKILL.md` | Bundled starter, balance bots, feel numbers |
| 2D games & pixel maps | `skills/engine-2d-phaser/SKILL.md` | Phaser 4, Tiled, Pixelorama |
| 3D browser worlds & lookdev | `skills/engine-3d-threejs/SKILL.md` | Three.js, EZ-Tree, PBR/shaders, visual scorecard |
| Light, sky, water, grass & terrain | `skills/worlds-and-atmosphere/SKILL.md` | three-geospatial, postprocessing, Ultra Water, WeedsJS, procedural-terrains |
| Generated levels | `skills/procedural-levels/SKILL.md` | Bundled tile solver, WaveFunctionCollapse |
| Webcam control | `skills/gesture-controls/SKILL.md` | MediaPipe Tasks Vision |
| Native desktop engines | `skills/engine-native-godot-bevy/SKILL.md` | Godot 4 (GDScript/C# + Jolt), Bevy (Rust) |
| Physics & destruction | `skills/physics-and-destruction/SKILL.md` | Rapier 2D/3D, Jolt Physics |
| Particles & impact VFX | `skills/vfx-and-particles/SKILL.md` | three.quarks (WebGL & WebGPU), pixelfx, optical impact |
| Characters & animation | `skills/characters-and-animation/SKILL.md` | Mesh2Motion, three-vrm, UniRig, Kimodo, rigging & root motion |
| Autonomous enemies & AI | `skills/game-ai-yuka/SKILL.md` | Yuka steering, vision, memory, NavMesh, FSM |
| Music & procedural audio | `skills/audio-and-music/SKILL.md` | Tone.js, ACE-Step 1.5, seamless audio looping |
| AI art, 3D & voice assets | `skills/ai-asset-pipeline/SKILL.md` | Local GPU / Blender / paid API asset pipelines, Blender MCP, img2threejs |
| Online multiplayer | `skills/multiplayer-colyseus/SKILL.md` | Colyseus 0.18 authoritative rooms & schema |
| QA, packaging & release | `skills/package-and-ship/SKILL.md` | Canvas QA, playtest rounds, Tauri 2, Capacitor 9, itch.io butler |

## Non-Negotiable Security Defaults

These rules come directly from `SECURITY-REVIEW.md` and are enforced by portable hooks in `hooks.json`:

1. **Secrets stay in environment variables**, never in CLI flags (`--api-key`), plaintext `config.json`, or committed files.
2. **Loopback by default**: bind Vite (`127.0.0.1`), ACE-Step (`127.0.0.1:8001`), Kimodo (`SERVER_NAME=127.0.0.1`), and debug endpoints locally; require `vite >= 8.3.7` (fixes `GHSA-p4f5-76q4-ffq7`) and `ACESTEP_API_KEY` before any non-loopback bind.
3. **Patched runtimes**: require `@capacitor/android` & `@capacitor/ios >= 8.5.1` (or `9.x`, fixing `CVE-2026-103922`) and Tauri `>= 2.11.1` (fixing `CVE-2026-42184`) with an explicit strict CSP (never `"csp": null`).
4. **No unsafe deserialization**: never pass untrusted game saves or `.pxo`/`.kra` inputs to Godot's `str_to_var()`, `ConfigFile`, or `get_var(true)`; use JSON + schema validation.
5. **Confirm spend and publishing**: ask the user before the first paid asset API call and before live publishing (`butler push`, store uploads, public releases).
6. **Check model licences separately from code**: model weights can have stricter terms. Show them to the user before downloading, and never use research-only weights in a commercial game.
7. **Never install `weedsjs` or `pixelfx` by name**: neither is on npm, so the names could be claimed by anyone. Use the pinned commit addresses in the skills.
8. **Ask before connecting to Blender or installing outside skills**: Blender MCP can run any Python on the user's computer.
9. **Use `pnpm`** for JavaScript dependencies and prefer current stable package versions.
