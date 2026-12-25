---
name: package-and-ship
description: Run browser QA, canvas pixel inspection, performance profiling, desktop PC/Mac/Linux packaging with Tauri 2 (v2.13+), iOS and Android packaging with Capacitor 9 (v9.2+), and itch.io release uploads with butler. Enforces strict security defaults: explicit Tauri CSP (never null) and Tauri >= 2.11.1, Capacitor >= 8.5.1/9.x (fixing CVE-2026-103922) without production server.url, and mandatory butler dry-run/preview plus explicit user approval before live publish. Use for QA verification, debugging, packaging, or releasing any game.
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.1.0"
  repos: tauri-apps/tauri, ionic-team/capacitor, itchio/butler, majidmanzarpour/threejs-game-skills
---

# QA, Packaging & Shipping: Canvas Inspector + Tauri 2 + Capacitor 9 + `butler`

Verify the game as a real player sees it, then package safely for Web, PC/Mac/Linux (**Tauri 2**), iOS/Android (**Capacitor 9**), and **itch.io** (`butler`).

## 1. Browser QA & Canvas Inspection

Run the production build first (`pnpm run build`), serve it on `127.0.0.1` (`pnpm run preview`), and capture declared viewport/state evidence with `scripts/inspect_canvas.mjs` (requires `playwright` in the game project or environment):

```bash
# Single capture
node <this-skill-dir>/scripts/inspect_canvas.mjs \
  --url http://127.0.0.1:5188 --state active --out artifacts/captures

# Full manifest pass (desktop + mobile + multiple states)
node <this-skill-dir>/scripts/inspect_canvas.mjs \
  --url http://127.0.0.1:5188 --manifest artifacts/evidence.json

# Verify all artifacts, runIds, and error/blank gates
python3 ../game-director/scripts/check_evidence.py . --manifest artifacts/evidence.json
```

### Playtest Rounds (Stage 8)

```bash
node <this-skill-dir>/scripts/playtest_rounds.mjs --url http://127.0.0.1:5188 --out artifacts/playtest
```

It plays four rounds: a bot, a player who does nothing, random key mashing, and a phone-sized screen. It checks for errors, restart time and memory growth over ten restarts, measures frame time, and writes `report.json` with a contact sheet of pictures. It needs the test hooks that `--greybox` sets up.

- **Look at the contact sheet.** A run can pass every check and still look wrong.
- **Fix the worst problem, then run again.** Do at least three rounds. Add a round played by the user, because scripts cannot judge fun.
- If the report says frame time was **not measured**, the browser had no real GPU. Measure on real hardware.

**Before shipping web builds:**
- Set relative `base: "./"` in `vite.config.ts` so the game works on itch.io subpaths, Tauri WebViews, and Capacitor assets.
- Gate debug overlays (`lil-gui`, stats, test hooks) behind dev mode or an explicit query flag.
- Confirm zero console errors, zero page errors, zero 404 asset requests, non-blank varied pixels, and responsive HUD fit on desktop (`1280x720`) and mobile (`390x844`).

## 2. Desktop PC / Mac / Linux Packaging (`Tauri 2`)

```bash
pnpm add @tauri-apps/api
pnpm add -D @tauri-apps/cli
pnpm exec tauri init
```

**Mandatory Tauri 2 security checklist (from audit):**
- **Require `tauri >= 2.11.1` / `@tauri-apps/cli >= 2.13.x`** (fixes `CVE-2026-42184` origin confusion allowing remote pages to call local-only IPC commands).
- **Replace `"csp": null` with an explicit strict CSP** in `src-tauri/tauri.conf.json` (Tauri's default template leaves `"csp": null`!). Include `'wasm-unsafe-eval'` only if bundling Rapier/Jolt WASM.
- **Least-privilege capabilities:** Grant only the specific Tauri v2 capability permissions the game actually uses in `src-tauri/capabilities/default.json` (never broad filesystem wildcards).
- **Never prefix updater private keys with `VITE_`** (`CVE-2023-46115` class leak into client bundles).

## 3. iOS & Android Packaging (`Capacitor 9`)

```bash
pnpm add @capacitor/core @capacitor/ios @capacitor/android
pnpm add -D @capacitor/cli
pnpm exec cap init "My Game" "com.example.mygame" --web-dir dist
pnpm run build
pnpm exec cap add ios && pnpm exec cap add android
pnpm exec cap sync
```

**Mandatory Capacitor security checklist (from audit):**
- **Require `@capacitor/android` and `@capacitor/ios >= 8.5.1` (or `9.2.1+`)** — fixes **CRITICAL `CVE-2026-103922`** (remote content loaded at the app origin via internal proxy routes).
- **Strip `server.url` in production builds:** Only use `server.url` temporarily for local LAN live-reload; shipping with `server.url` hands full native bridge origin access to that host.
- **Mobile gameplay readiness:** Include `viewport-fit=cover`, CSS `env(safe-area-inset-*)` HUD padding, `touch-action: none`, and multi-touch controls.

## 4. Publishing to itch.io (`butler`)

Read `references/tauri-capacitor-butler.md` for full configs and multi-platform channel layouts.

**Mandatory `butler` release workflow (human approval required before live upload):**
1. Authenticate via `BUTLER_API_KEY` environment variable (never commit `butler_creds`, never enable `BUTLER_DEBUG_PORT` on non-localhost).
2. Validate the build folder first:
   ```bash
   butler validate dist/
   ```
3. Preview the upload without mutating itch.io:
   ```bash
   butler push --dry-run --if-changed --userversion 1.0.0 dist/ youruser/your-game:html5
   # Or inspect exact diff against the live channel:
   butler push-preview dist/ youruser/your-game:html5
   ```
4. Present the dry-run summary (target channel, version, file count/size) to the user and wait for explicit approval before executing a live `butler push`.
5. Never run `butler upgrade --force` unattended in CI; pin official `butler` release checksums instead.
