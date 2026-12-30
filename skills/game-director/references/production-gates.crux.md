---
generated: 2026-12-30 01:00
sourceChecksum: "4253365339"
cruxLevel: 40
beforeTokens: 2930
afterTokens: 2677
reducedBy: 9%
confidence: 94%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Production Stages & Rigor Tiers

```crux
⟦CRUX:production-gates.md
Ρ{scale ceremony to the user's request; never force enterprise documentation onto a weekend prototype; never skip verification on a release-ready build}

E.modes{classified via node <plugin-root>/scripts/classify-build-mode.mjs (see references/build-modes.crux.md)
 Fast Track (fast-track, 0–4 pts): single agent; idea straight to polished playable build (skips separate grey-box/early rungs); release gates Identical — Fast Track skips stages, not quality
 Staged (staged, 5–10 pts): single agent (optional split after Rung 4); quick-win slice → refinement ladder (Rungs 0–8) w/ checkpoints; Identical
 Full Studio (full-studio, 11–18 pts): multi-agent parallel lanes (art, audio, systems, QA); multi-stage pipeline w/ file ownership, typed event contracts, approved GPU handoff; Identical}

Ω.shared{mandatory in EVERY mode — Fast Track, Staged, and Full Studio:
 1 Visual QA: Jev visual-QA gate (d20-visual-qa / d20_visual_qa) pass where present + non-blank varied desktop & mobile captures
 2 Tests & build: clean production build, unit/bot tests passing, zero console/page/404 errors
 3 Locked 60 fps / Ultra default w/ fallbacks: WebGL2 fallback when WebGPU absent, capped mobile DPR, reduced particle/effect budgets, ?grey toggle; desktop+capable keep Ultra 60 fps; mobile+low-power governor may lock 30/40/60 to protect visual quality
 4 Mobile & touch: viewport-fit=cover, safe-area insets, touch-action: none, readable 390x844 layout, touch control parity
 5 Adaptive quality (capability-based browser performance): every web/3D game ships the @demos/quality contract by default (see gate below)
 6 zoto intro video & adaptive soundtrack: GPU-rendered intro video w/ real mixed adaptive audio (MusicSeed + musical action SFX), poster fallback in README.md (finished games)
 7 Security scan: secret scan, agent-surface scan, dependency audit, loopback defaults, strict CSP, .safetensors-only LoRAs, no Docker Hub publish
 8 Mechanic onboarding & always-available help (see gate below)
 9 Hero-quality first-person viewmodels (mandatory whenever first-person hands|held objects exist — see gate below)}

Ω.onboard{Required Gate: Mechanic Onboarding & Always-Available Help
 ∀mechanic (environment management, guns/weapons, tools, movement, and any mechanic unlocked later) must satisfy:
 Interactive show-how on introduction|unlock: triggers when mechanic first introduced|unlocked; advances on real player input/events (never auto-dismiss walls of text); skippable; re-offers gently on struggle (repeated failures|idle)
 Persistent help codex: always reachable across desktop (H / ? / F1 / button), touch (>= 44×44px safe-area-aware launcher), and gamepad (Select); lists unlocked mechanics w/ controls + Replay tutorial; dismisses cleanly via tap outside, X, Esc, or the same key; pauses gameplay while open; never intercepts input once closed
 Reference implementation: reuse|mirror @demos/guidance in zotoio/D20-games (packages/guidance): defineMechanic, GuidanceDirector (locked → unlocked → active → mastered + skipped, persisted under d20.guidance.<gameId>.v1), GuidanceCoachView, HelpCodex, InputDeviceDetector, createPictogram (zero innerHTML, strict CSP-safe, prefers-reduced-motion aware)
 Evidence: capture active show-how prompt, open Help Codex on desktop (1280x720) and mobile (390x844); confirm replay/skip/dismiss paths + keyboard/touch/gamepad parity}

Ω.aq{Required Gate: Adaptive Quality (Capability-Based Browser Performance)
 browser performance must adapt to the player's device; shipping blocked unless:
 adaptive quality is wired in using the @demos/quality API (packages/quality in zotoio/D20-games; starter copy in engine-3d-threejs/assets/threejs-vite-starter/src/quality/); see references/adaptive-quality.crux.md
 capability-based Auto preset: GPU tier from WebGL/WebGPU renderer info, cores, deviceMemory, screen × DPR, touch, and battery/power-saving where available
 runtime frame-time governor w/ hysteresis + targetFps / fpsPolicy API (quality-first default on mobile and low-power devices)
 mobile / low-power: lower the fps target first (60 → 40 → 30 on refresh divisors, steady frame pacing); degrade visual quality only as a last resort
 desktop / capable hardware: keep Ultra 60; visual trims (resolution scale, DPR, post-FX, particles, shadows, draw distance, LOD) stay available w/o visible popping
 per-device persisted settled level + manual override (Auto / Mobile / Low / Medium / High / Ultra) that always wins
 first-person hands and held objects stay at LOD0 on every preset
 QA matrix recorded: low-end mobile emulation (390x844, DPR 3, 6× throttle), mid-range laptop (1080p, 4× throttle), and high-end Ultra at 60 fps locked / Ultra 60 fps locked on capable GPUs
 mobile gate: pass at a stable locked 30 / 40 / 60 with p90 within 10% of the locked target and no quality drop below the starting tier
 target fps held on each tier w/ no visible popping, and the manual override works
 existing Ultra 60 fps (desktop/capable) and mobile/touch requirements still apply
 gate check: record matrix in artifacts/adaptive-quality-qa.json and run node <this-skill-dir>/scripts/check_adaptive_gate.mjs artifacts/adaptive-quality-qa.json (exit 0 = pass)}

Ω.vm{Required Gate: Hero-Quality First-Person Viewmodels
 whenever a game renders first-person hands, arms, tools, weapons, or any object held by the player:
 sculpted hands: articulated palms, wrists, and fingers w/ natural proportions — never boxy, capsule, or tube mitts
 hero PBR materials: dedicated albedo (SRGBColorSpace), normal, roughness, metallic, and AO maps (NoColorSpace), calibrated under ACESFilmicToneMapping + environment map
 separate viewmodel layer: rendered in its own layer/pass w/ a dedicated near plane and FOV (depth buffer cleared|isolated) so held hands/objects never clip through world walls|suffer Z-fighting
 polished animations: breathing idle, walk/sprint bob & sway, equip/unequip, recoil/use, reload/interact, and follow-through crossfaded cleanly
 aspect-aware placement on mobile: adjust FOV/offset/anchor across narrow portrait (390x844) and wide desktop (1280x720) so viewmodels never clip off-screen|block the crosshair/HUD
 evidence: inspect close-up viewmodel captures (hero_closeup + wall-hug clipping check) and mobile portrait framing via Jev visual-QA (d20-visual-qa)}

E.tiers{
 Minimal (default for quick wins): quick ideas, spikes, jams, prototypes; design/game-brief.md (1 page) + playable browser vertical slice; production build succeeds + non-blank active-play capture + zero console/page errors
 Standard: multi-level games, upgrades, "polished" builds; brief + artifacts/game-progress.md + asset manifest (README.md); desktop + mobile captures, real input loop (play → score/damage → fail → retry), Jev visual-QA gate (d20-visual-qa / d20_visual_qa) pass, visual scorecard check
 Full: "AAA / showcase / release-ready", multiplayer, store packaging; brief + architecture notes + asset manifest + artifacts/final-evidence.md; manifested multi-state captures, Ultra 60 fps default w/ fallbacks (d20-capture-webgl), adaptive-quality QA matrix (mobile 6× / laptop 4× / Ultra 60), Jev visual-QA gate (--mode asset + --mode gameplay) pass at every visual checkpoint, scripted playtest bot metrics, zoto intro video, security scanning & packaging checklist (no Docker Hub publish)}

R.ladder{refinement-ladder.crux.md lists Quick Win First → Guided Refinement Ladder (Rungs 0–8, mapped to legacy 8 stages); never front-load later rungs ahead of the user's first playable quick win
 Minimal: 0 (Elicitation) → 1 (Quick-Win Slice) → 2 (Core Loop Feel) → 3 (Objectives & Clarity); "Try it now" after Rung 1 + multi-select refinement questions after Rungs 2–3
 Standard: Rungs 0–7 (add Content, Art/Audio, UX/Mobile, Polish & Perf); checkpoint after each rung w/ multi-select questions (+ free-text other); game stays playable after every step
 Full: Rungs 0–8 (add Intro Video, Security & Release — no Docker Hub publish); same per-rung checkpoints + final look, intro video, security scan, release dry-run sign-off}

M.progress{artifacts/game-progress.md holds active build_mode, mode_reason, mode_switch_history, and answers from each refinement-ladder checkpoint so a later session does not repeat them}
    - **build_mode:** `staged` (available: `Fast Track` | `Staged` | `Full Studio`)
    - **mode_reason:** Complexity score 7/18 (5–10 → Staged; top drivers: assets=2/3, mechanics=1/3, campaign=1/2).
    - **mode_switch_history:** `[]`

    | Rung / Checkpoint | Result | Refinement Choices (multi-select / other) | User's words | Date |
    | --- | --- | --- | --- | --- |
    | 1. Quick-win slice ("try it now") | confirmed | crisp restart, earlier first cue | "controls feel immediate" | 2026-12-25 |
    | 3. Objectives & clarity (fun check) | not confirmed (no one to play) | - | - | - |

Γ.7stage{project view; eight stages above happen inside steps 1 to 6: pitch in Concept; grey box to lighting in Pre-Production; world, VFX and audio in Production; playtest in Polish
 1 Concept: one-page design/game-brief.md approved
 2 Systems Design: core loop, entities, economy/progression, and data contracts defined
 3 Technical Setup: engine, bundler, physics, audio, and headless verification harness wired and compiling cleanly
 4 Pre-Production (Vertical Slice): one complete representative encounter w/ real controls, real physics/AI and target camera; starts grey; finished art for the hero only after fun check, feel and lighting confirmed
 5 Production: content expansion (levels, enemies, audio tracks, multiplayer rooms) one feature at a time
 6 Polish: visual scorecard pass, three.quarks VFX timing, Tone.js/ACE-Step audio mix, frame-time profiling, responsive HUD/touch polish
 7 Release: security checklist, strict CSP/capabilities, debug UI stripped/gated, desktop/mobile packaging, dry-run publish preview, human sign-off}

R.collab{vendor-neutral
 make routine technical decisions directly; ask the user when a choice changes player-visible design, spending money, or publishing externally
 when delegating independent modules (e.g. UI overlay + audio engine while lead wires core gameplay)→give each worker explicit file ownership, typed event contracts, and acceptance checks; consolidate into one final verification pass
 treat user corrections as updates to pending work — preserve already verified assets and passing systems rather than discarding good work}
⟧
```
