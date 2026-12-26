# Open Game Studio — Vendor-Neutral Agent Plugin

A single, security-hardened **[Agent Plugin (v1.1.0)](https://agent-plugins.org/specification)** that unifies 32 reviewed open-source game-making tools, engines, and workflows — **not tied to Claude** and ready for **Cursor, Codex, GitHub Copilot, VS Code, Google Antigravity, Kiro, Claude Code, Grok Build, Gemini CLI, OpenHands**, and any other Agent Plugins or Agent Skills client.

Read **[`SECURITY-REVIEW.md`](./SECURITY-REVIEW.md)** for the full commit-pinned security audit of all 32 upstream repositories and every mitigation built into this plugin.

---

## Fun Before Polish: Eight Stages

New games start as flat grey boxes. Art, effects and downloads wait until the game is worth them.

| Stage | Result | You decide |
| --- | --- | --- |
| 1. Pitch | One sentence | |
| 2. Grey box | A playable game in plain shapes, checked by bots over 40 random levels | **Does it work?** |
| 3. Fun check | You play three rounds | **Did you want a fourth?** |
| 4. Game feel | Controls, hits, sound and camera respond well | **Does it feel right?** |
| 5. Lighting and reflections | Sun, sky and colour, still on boxes | **Is this the mood?** |
| 6. World and biomes | Real shapes, characters and enemies | |
| 7. VFX and audio | Every important event can be seen and heard | |
| 8. Playtest | At least three rounds, fixing the worst problem each time | |

The agent also checks your computer before suggesting tools, so it will not download a 17 GB model for a laptop that cannot run it:

```bash
node skills/game-director/scripts/probe_hardware.mjs
node skills/game-director/scripts/check_stack.mjs kimodo postprocessing weedsjs --commercial
```

The full catalog, with licences for code and model weights, hardware needs and security notes, is in [`library-catalog.json`](./skills/game-director/references/library-catalog.json).

---

## What It Combines (All 32 Repositories → 16 Cohesive Skills)

| Skill (`skills/<name>/`) | Upstream Repos Unified | Capabilities |
| --- | --- | --- |
| `game-director` | `Claude-Code-Game-Studios`, `threejs-game-skills`, `godogen` | **Entrypoint.** One-round genre-aware brief, eight stages with user checkpoints, hardware and library checks, studio roles, rigor scaling, stack routing, safe credential probe, QA evidence verification |
| `greybox-and-feel` | `Claude-Code-Game-Studios`; ideas from `seeconever/game-studio` | Grey-box rules, balance bots over many seeds, the fun check, starting numbers for jumps, hits and camera |
| `engine-2d-phaser` | `phaser` (4.3+), `tiled` (1.12+), `Pixelorama` (1.2+) | Phaser 4 rules & v3→v4 migration traps, headless Tiled JSON map export, headless Pixelorama spritesheet export |
| `engine-3d-threejs` | `three.js` (0.188+), `ez-tree` (1.1+), `threejs-game-skills` | Hardened Vite 8.4+ / TS 7 / Three.js starter scaffold, grey-box starter, procedural trees & LODs, PBR lighting, 10-category visual scorecard |
| `worlds-and-atmosphere` | `three-geospatial`, `postprocessing` (6.39+), `Ultra-Water`, `WeedsJS`, `ProceduralTerrains` (2.1+) | Lighting on boxes, realistic sky and haze, bloom, reflections, sea, grass, terrain, and which of these work together |
| `procedural-levels` | `WaveFunctionCollapse` | Bundled tile solver that rejects levels with cut-off areas, plus layouts learned from a picture |
| `gesture-controls` | `mediapipe` (tasks-vision 1.5+) | Webcam steering and pinch, keyboard fallback, self-hosted models, blocked usage reports |
| `engine-native-godot-bevy` | `godogen`, `Claude-Code-Game-Studios`, `JoltPhysics` | Godot 4 (GDScript & C#/.NET + Jolt Physics) `SceneTree` builders, deterministic movie capture, Bevy offscreen capture |
| `physics-and-destruction` | `rapier` (0.21+), `JoltPhysics` (1.1+), `threejs-game-skills` | Rapier 2D/3D WASM & Jolt Physics WASM/C++/Godot, fixed timesteps, CCD, sensor events, proxy colliders, destructible debris |
| `vfx-and-particles` | `three.quarks` (0.18+), `pixelfx`, `threejs-game-skills` | WebGL & WebGPU `BatchedRenderer` fire/smoke/explosions/trails, `QuarksCompositor`, anticipation→impact→aftermath timing, 244 ready pixel-art effects |
| `characters-and-animation` | `Mesh2Motion`, `three-vrm` (3.7+), `UniRig`, `kimodo`, `godogen` | 170+ CC0 animations & rigging via Mesh2Motion, VRM 0.x/1.0 anime avatars with spring bones/expressions, `SkeletonUtils.clone()`, automatic rigging and motion from text on NVIDIA GPUs |
| `game-ai-yuka` | `yuka` (0.7.8), `Claude-Code-Game-Studios` | Autonomous enemy steering, `Vision` sightlines, `MemorySystem`, `NavMesh` pathfinding, FSMs, TypeScript declaration shim |
| `audio-and-music` | `Tone.js` (15+), `ACE-Step-1.5`, `godogen` | Procedural Web Audio synths & adaptive soundtracks, hardened env-var ACE-Step 1.5 client, seamless equal-power loop cutter |
| `ai-asset-pipeline` | `godogen`, `threejs-game-skills`, `mcp-for-blender`, `img2threejs` | Local GPU / headless Blender `bpy` / paid API art & 3D workflow, cost confirmation, safe `grid_slice.py` & `find_loop_frame.py` |
| `multiplayer-colyseus` | `colyseus` (0.18+), `Claude-Code-Game-Studios` | Authoritative rooms, `@colyseus/schema` v5, `@colyseus/sdk`, Zod input validation, fail-closed `JWT_SECRET` & monitor hardening |
| `package-and-ship` | `tauri` (2.13+), `capacitor` (9.2+), `butler`, `threejs-game-skills` | Playwright canvas QA inspector, four-round playtest script, Tauri 2 (strict CSP), Capacitor 9 (`CVE-2026-103922`-safe), itch.io `butler` dry-run release gate |

---

## Portable Security Hooks (`hooks.json` — Agent Plugins v1.1.0)

Pure Node.js (`node` built-ins only — no bash/PowerShell/jq dependencies, zero outbound network calls, zero file writes):

1. **`SessionStart` (`hooks/session-context.mjs`)** — Read-only workspace detection of game engines, libraries, and active brief/evidence artifacts.
2. **`PreToolUse` (`hooks/security-guard.mjs`)** — Uses portable `tool_profile` (`shell`, `file.read`, `file.modify`, `web.fetch`) to block:
   - Reading/modifying `.env*` secrets, `butler_creds`, `.pem`/`.p12`/`.keystore`/`.jks`, and legacy ACE-Step plaintext `config.json`
   - Destructive commands (`rm -rf /`, `git push --force`, `git reset --hard`, `git clean -f`, `chmod 777`, `curl | sh`, `irm | iex`)
   - `--api-key` passed on CLI argv
   - Network-exposed `vite --host 0.0.0.0` (`GHSA-p4f5-76q4-ffq7`) and unauthenticated `0.0.0.0` ACE-Step binds
   - Kimodo servers without a loopback address, UniRig scripts with file names that could run commands, and `weedsjs`/`pixelfx` installed by name
   - Live `butler push`, `npm/pnpm/yarn/bun publish` without `--dry-run`, and `gh release create` (or explicit `ALLOW_LIVE_PUBLISH=1` after user confirmation)

   Each command in a chain is judged on its own, including those inside `;`, `&&`, `||`, `|`, `&`, line breaks, subshells, `$( )`, `bash -c "..."` and here-documents. `--dry-run` and `ALLOW_LIVE_PUBLISH=1` therefore cover only the command they are written on (or later ones after `export ALLOW_LIVE_PUBLISH=1`). This is a safety net against mistakes, not a sandbox: it cannot see what a script file does.
3. **`PostToolUse` (`hooks/post-edit-check.mjs`)** — Flags vulnerable `vite` (`GHSA-p4f5-76q4-ffq7`), vulnerable `@capacitor/android|ios` (`CVE-2026-103922`), `capacitor.config.*` with `server.url`, `tauri.conf.json` with `"csp": null`, `@colyseus/auth` fail-open reminder, and Godot `str_to_var()` / `get_var(true)` RCE patterns, and `three` versions that a listed library does not accept, right after edits.

---

## Installing Across Agent Clients

### 1. Native Agent Plugins v1.1.0 Clients
Clients with native Agent Plugins v1.1.0 support (**Cursor, ChatGPT/Codex, GitHub Copilot, VS Code, Google Antigravity, Kiro, Grok Build, Hermes, OpenClaw, OpenHands, Devin, Command Code**) can load this directory directly via root `plugin.json`, `hooks.json`, and `skills/`.

### 2. Via the `plugins` CLI (Translates & Installs Plugins + Hooks)
```bash
# Auto-detect installed clients, or pass --target (cursor, claude-code, vscode, github-copilot, grok, kimi, codex)
pnpm dlx plugins add /path/to/this-repo --target cursor
pnpm dlx plugins add /path/to/this-repo --target claude-code
pnpm dlx plugins add /path/to/this-repo --target vscode
```

### 3. Via the `skills` CLI (Any Agent Skills Client)
Works across **Codex, Antigravity, Gemini CLI, Cursor, Claude Code, Copilot, OpenCode, Windsurf, Cline, Roo Code**, and more:
```bash
pnpm dlx skills add /path/to/this-repo
```

---

## Usage

Open any compatible agent in a new or existing game project and describe your game idea, e.g.:
- *"Make a 3D forest survival arena with Three.js, EZ-Tree foliage, Rapier physics, Yuka enemies that patrol and chase me, three.quarks fireballs, and Tone.js sound effects."*
- *"Build a 2D pixel-art dungeon crawler in Phaser 4 using Tiled maps and Pixelorama spritesheets, packaged for iOS/Android with Capacitor."*
- *"Add Colyseus 0.18 online co-op, package for PC/Mac with Tauri 2, and prepare an itch.io butler dry-run."*

The agent loads **`game-director`** first, asks at most one short round of design questions when needed, and pulls in only the specialist skills required for each phase.

---

## Local Validation & Testing

Requires Node.js >= 20 and Python 3.10+ (`pnpm` recommended; zero npm dependencies needed to validate the plugin itself):

```bash
pnpm test
```

This runs:
- `pnpm run validate` — validates `plugin.json`, `hooks.json`, `assets/`, path containment, all 16 `skills/*/SKILL.md` frontmatter and local links, all 32 catalog entries against their schema, notices, security review and skills, and verifies zero Claude-only lock-in or hidden Unicode characters.
- `pnpm run test:hooks` — tests all 3 portable hooks (`SessionStart`, `PreToolUse`, `PostToolUse`) against Agent Plugins v1.1.0 event inputs and outputs.
- `pnpm run test:scripts` — unit-tests the bundled Python and Node scripts: assets, music, evidence, credentials, hardware, library checks, level solver, bots, scaffold and playtest options.

---

## Credits

The eight stages, grey-box rules, feel numbers and "two to four libraries" rule are adapted from [seeconever/game-studio](https://github.com/seeconever/game-studio) (MIT). See [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md) for this notice and every upstream licence.
