# Open Game Studio — Agent Instructions

This repository is a vendor-neutral **Agent Plugin (v1.1.0)** combining security-reviewed workflows and integration skills for 20 open-source game-making tools and engines. It works across any Agent Plugins or Agent Skills compatible client (Cursor, Codex, GitHub Copilot, VS Code, Google Antigravity, Kiro, Claude Code, Grok Build, Gemini CLI, OpenHands, and others).

## Entrypoint

For any request to design, build, upgrade, polish, or ship a game, start with **`skills/game-director/SKILL.md`**. It runs a short genre-aware brief when needed and loads specialist skills phase-by-phase instead of pulling every reference into context at once:

| Domain | Skill | Stack covered |
| --- | --- | --- |
| Direction & lifecycle | `skills/game-director/SKILL.md` | Briefs, genre defaults, stage gates, QA evidence |
| 2D games & pixel maps | `skills/engine-2d-phaser/SKILL.md` | Phaser 4, Tiled, Pixelorama |
| 3D browser worlds & lookdev | `skills/engine-3d-threejs/SKILL.md` | Three.js, EZ-Tree, PBR/shaders, visual scorecard |
| Native desktop engines | `skills/engine-native-godot-bevy/SKILL.md` | Godot 4 (GDScript/C# + Jolt), Bevy (Rust) |
| Physics & destruction | `skills/physics-and-destruction/SKILL.md` | Rapier 2D/3D, Jolt Physics |
| Particles & impact VFX | `skills/vfx-and-particles/SKILL.md` | three.quarks (WebGL & WebGPU), optical impact |
| Characters & animation | `skills/characters-and-animation/SKILL.md` | Mesh2Motion, three-vrm, rigging & root motion |
| Autonomous enemies & AI | `skills/game-ai-yuka/SKILL.md` | Yuka steering, vision, memory, NavMesh, FSM |
| Music & procedural audio | `skills/audio-and-music/SKILL.md` | Tone.js, ACE-Step 1.5, seamless audio looping |
| AI art, 3D & voice assets | `skills/ai-asset-pipeline/SKILL.md` | Local GPU batch / Blender / paid API asset pipelines |
| UHD orchestration & MCP | `skills/d20-orchestrator/SKILL.md` | Handoff contract, skill compose, local D20 MCP GPU control |
| Online multiplayer | `skills/multiplayer-colyseus/SKILL.md` | Colyseus 0.18 authoritative rooms & schema |
| QA, packaging & release | `skills/package-and-ship/SKILL.md` | Canvas QA, Tauri 2, Capacitor 9, itch.io butler |

## Non-Negotiable Security Defaults

These rules come directly from `SECURITY-REVIEW.md` and are enforced by portable hooks in `hooks.json`:

1. **Secrets stay in environment variables**, never in CLI flags (`--api-key`), plaintext `config.json`, or committed files.
2. **Loopback by default**: bind Vite (`127.0.0.1`), ACE-Step (`127.0.0.1:8001`), and debug endpoints locally; require `vite >= 8.3.7` (fixes `GHSA-p4f5-76q4-ffq7`) and `ACESTEP_API_KEY` before any non-loopback bind.
3. **Patched runtimes**: require `@capacitor/android` & `@capacitor/ios >= 8.5.1` (or `9.x`, fixing `CVE-2026-103922`) and Tauri `>= 2.11.1` (fixing `CVE-2026-42184`) with an explicit strict CSP (never `"csp": null`).
4. **No unsafe deserialization**: never pass untrusted game saves or `.pxo`/`.kra` inputs to Godot's `str_to_var()`, `ConfigFile`, or `get_var(true)`; use JSON + schema validation.
5. **Confirm spend and publishing**: ask the user before the first paid asset API call and before live publishing (`butler push`, store uploads, public releases).
6. **Use `pnpm`** for JavaScript dependencies and prefer current stable package versions.
