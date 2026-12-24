# Open Game Studio — Vendor-Neutral Agent Plugin

A single, security-hardened **[Agent Plugin (v1.1.0)](https://agent-plugins.org/specification)** that unifies 20 reviewed open-source game-making tools, engines, and workflows — **not tied to Claude** and ready for **Cursor, Codex, GitHub Copilot, VS Code, Google Antigravity, Kiro, Claude Code, Grok Build, Gemini CLI, OpenHands**, and any other Agent Plugins or Agent Skills client.

Read **[`SECURITY-REVIEW.md`](./SECURITY-REVIEW.md)** for the full commit-pinned security audit of all 20 upstream repositories and every mitigation built into this plugin.

---

## What It Combines (All 20 Repositories → 12 Cohesive Skills)

| Skill (`skills/<name>/`) | Upstream Repos Unified | Capabilities |
| --- | --- | --- |
| `game-director` | `Claude-Code-Game-Studios`, `threejs-game-skills`, `godogen` | **Entrypoint.** One-round genre-aware brief, 7-stage production gates, rigor scaling, stack routing, safe credential probe, QA evidence verification |
| `engine-2d-phaser` | `phaser` (4.3+), `tiled` (1.12+), `Pixelorama` (1.2+) | Phaser 4 rules & v3→v4 migration traps, headless Tiled JSON map export, headless Pixelorama spritesheet export |
| `engine-3d-threejs` | `three.js` (0.188+), `ez-tree` (1.1+), `threejs-game-skills` | Hardened Vite 8.4+ / TS 7 / Three.js starter scaffold, procedural trees & LODs, PBR lighting, 10-category visual scorecard |
| `engine-native-godot-bevy` | `godogen`, `Claude-Code-Game-Studios`, `JoltPhysics` | Godot 4 (GDScript & C#/.NET + Jolt Physics) `SceneTree` builders, deterministic movie capture, Bevy offscreen capture |
| `physics-and-destruction` | `rapier` (0.21+), `JoltPhysics` (1.1+), `threejs-game-skills` | Rapier 2D/3D WASM & Jolt Physics WASM/C++/Godot, fixed timesteps, CCD, sensor events, proxy colliders, destructible debris |
| `vfx-and-particles` | `three.quarks` (0.18+), `threejs-game-skills` | WebGL & WebGPU `BatchedRenderer` fire/smoke/explosions/trails, `QuarksCompositor`, anticipation→impact→aftermath timing |
| `characters-and-animation` | `Mesh2Motion`, `three-vrm` (3.7+), `godogen` | 170+ CC0 animations & rigging via Mesh2Motion, VRM 0.x/1.0 anime avatars with spring bones/expressions, `SkeletonUtils.clone()` |
| `game-ai-yuka` | `yuka` (0.7.8), `Claude-Code-Game-Studios` | Autonomous enemy steering, `Vision` sightlines, `MemorySystem`, `NavMesh` pathfinding, FSMs, TypeScript declaration shim |
| `audio-and-music` | `Tone.js` (15+), `ACE-Step-1.5`, `godogen` | Procedural Web Audio synths & adaptive soundtracks, hardened env-var ACE-Step 1.5 client, seamless equal-power loop cutter |
| `ai-asset-pipeline` | `godogen`, `threejs-game-skills` | Local GPU / headless Blender `bpy` / paid API art & 3D workflow, cost confirmation, safe `grid_slice.py` & `find_loop_frame.py` |
| `multiplayer-colyseus` | `colyseus` (0.18+), `Claude-Code-Game-Studios` | Authoritative rooms, `@colyseus/schema` v5, `@colyseus/sdk`, Zod input validation, fail-closed `JWT_SECRET` & monitor hardening |
| `package-and-ship` | `tauri` (2.13+), `capacitor` (9.2+), `butler`, `threejs-game-skills` | Playwright canvas QA inspector, Tauri 2 (strict CSP), Capacitor 9 (`CVE-2026-103922`-safe), itch.io `butler` dry-run release gate |

---

## Portable Security Hooks (`hooks.json` — Agent Plugins v1.1.0)

Pure Node.js (`node` built-ins only — no bash/PowerShell/jq dependencies, zero outbound network calls, zero file writes):

1. **`SessionStart` (`hooks/session-context.mjs`)** — Read-only workspace detection of game engines, libraries, and active brief/evidence artifacts.
2. **`PreToolUse` (`hooks/security-guard.mjs`)** — Uses portable `tool_profile` (`shell`, `file.read`, `file.modify`, `web.fetch`) to block:
   - Reading/modifying `.env*` secrets, `butler_creds`, `.pem`/`.p12`/`.keystore`/`.jks`, and legacy ACE-Step plaintext `config.json`
   - Destructive commands (`rm -rf /`, `git push --force`, `git reset --hard`, `git clean -f`, `chmod 777`, `curl | sh`, `irm | iex`)
   - `--api-key` passed on CLI argv
   - Network-exposed `vite --host 0.0.0.0` (`GHSA-p4f5-76q4-ffq7`) and unauthenticated `0.0.0.0` ACE-Step binds
   - Live `butler push`, `npm/pnpm publish`, and `gh release create` without `--dry-run` (or explicit `ALLOW_LIVE_PUBLISH=1` after user confirmation)
3. **`PostToolUse` (`hooks/post-edit-check.mjs`)** — Flags vulnerable `vite` (`GHSA-p4f5-76q4-ffq7`), vulnerable `@capacitor/android|ios` (`CVE-2026-103922`), `capacitor.config.*` with `server.url`, `tauri.conf.json` with `"csp": null`, `@colyseus/auth` fail-open reminder, and Godot `str_to_var()` / `get_var(true)` RCE patterns right after edits.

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
- `pnpm run validate` — validates `plugin.json`, `hooks.json`, `assets/`, path containment, all 12 `skills/*/SKILL.md` frontmatter and local links, and verifies zero Claude-only lock-in or hidden Unicode characters.
- `pnpm run test:hooks` — tests all 3 portable hooks (`SessionStart`, `PreToolUse`, `PostToolUse`) against Agent Plugins v1.1.0 event inputs and outputs.
- `pnpm run test:scripts` — unit-tests `acestep_client.py`, `grid_slice.py`, `check_evidence.py`, and `probe_credentials.mjs`.
