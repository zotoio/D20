# Changelog

## 1.5.0

- **Adaptive quality template default:** Every web/3D scaffold now ships capability-based adaptive quality mirroring **`@demos/quality`** (`zotoio/D20-games` `packages/quality`, PR #67). The Three.js starter vendors `src/quality/` (`probeQualityPreset`, `ResolutionGovernor`, `QualityGovernor`, `DEFAULT_BUDGETS`, Auto/Mobile/Low/Medium/High/Ultra). Auto uses GPU tier from WebGL/WebGPU renderer info, cores, `deviceMemory`, screen × DPR, touch, and battery/power-saving where available. A hysteresis governor steps resolution scale, DPR, post-FX, particles, shadows, draw distance, and LOD without visible popping. The settled Auto level is persisted per device; the manual override always wins; first-person hands and held objects stay at LOD0.
- **Adaptive quality production gate:** Added a shared release gate in `production-gates.md`, `game-director`, `package-and-ship`, `engine-3d-threejs`, `engine-2d-phaser`, `AGENTS.md`, and `README.md`. Shipping is blocked unless adaptive quality is wired in, the QA matrix is recorded (low-end mobile `390x844` DPR 3 **6× throttle**, mid-range laptop `1080p` **4× throttle**, high-end **Ultra 60 fps locked**), target fps is held on each tier with no visible popping, and the manual override works. Existing Ultra 60 fps and mobile/touch requirements remain.
- **Docs & validation:** Added `skills/game-director/references/adaptive-quality.md`, inception checkpoint `adaptive-quality-gate`, `SHARED_RELEASE_GATES` entry `adaptive_quality`, `scripts/test-quality.mjs`, and `validateV150Directives()` in `scripts/validate-plugin.mjs`.

## 1.4.0

- **Build modes with Fast Track:** Added **`Fast Track`** (`0–4 / 18`, single agent straight to polished playable build), **`Staged`** (`5–10 / 18`, quick win + guided refinement ladder w/ checkpoints), and **`Full Studio`** (`11–18 / 18`, multi-agent parallel lanes for art, audio, systems, and QA) across `game-director`, `d20-inception`, `commands/D20-inception.md`, `d20-orchestrator`, `skill-chain-orchestrator`, `studio-roles.md`, `production-gates.md`, `AGENTS.md`, and `README.md`. Every mode passes the exact same release gates (Fast Track skips stages, not quality).
- **Complexity classifier & mode-switch logging:** Added `scripts/classify-build-mode.mjs` (scoring scope, mechanic count & novelty, asset needs, audio needs, multiplayer, campaign length, and platform targets) with explicit scoring table, `formatModeNote()` visibility banner, `recordModeSwitch()` escalation/de-escalation logging, and unit tests in `scripts/test-build-mode.mjs`.
- **Spec-system inception template wiring:** Added `build_mode`, `mode_reason`, and `mode_switch_history` fields, mode-selection interview prompt (recommended mode first, others, + free-text `other`), and verification checkpoints (`build-mode-gate`, `onboarding-help-gate`, `viewmodel-quality-gate`) to `skills/d20-inception/templates/d20-game-inception.template.yml` (schema-valid against `inception-template.schema.json`).
- **Mechanic onboarding & always-available Help Codex:** Required in `game-director`, `greybox-and-feel`, `production-gates.md`, and `package-and-ship` — every mechanic (environment management, guns/weapons, tools, movement, later unlocks) gets an interactive show-how (advances on real input, skippable, re-offers on struggle) plus a persistent Help Codex reachable on desktop, touch, and gamepad, referencing `@demos/guidance` in `zotoio/D20-games` (`packages/guidance`).
- **Hero-quality first-person viewmodels:** Added rule and production gate in `ai-asset-pipeline`, `characters-and-animation`, `engine-3d-threejs`, `visual-scorecard.md`, `production-gates.md`, and `package-and-ship` requiring sculpted articulated hands, hero PBR materials, a separate viewmodel layer with its own near plane and FOV, polished idle/move/action animations, and aspect-aware mobile placement.
- **Validation & tests:** Extended `scripts/validate-plugin.mjs` with `validateV140Directives()` (verifying all three modes are documented consistently, inception template defines `build_mode` / `mode_reason` / `mode_switch_history`, onboarding/help and viewmodel gates exist in production gates, and `validateNoCannedStarterIdeas` remains green). Updated `package.json` with `test:build-mode` and regression tests in `scripts/test-tools.mjs`.

## 1.3.0

- **User-first elicitation (no canned example games):** Updated `game-director`, `d20-inception`, `commands/D20-inception.md`, `AGENTS.md`, `README.md`, and `novelty-and-tropes.md` so D20 never proposes or defaults to canned starter concepts or fixed genre/idea option lists. When the user has no idea yet, the agent helps discover one from their own interests, feelings, references, or constraints using multi-select multiple-choice questions plus optional free-text `other`, with options generated strictly from what the user already said.
- **Quick win first:** Defined the smallest playable core loop (**one verb, one goal, one feedback moment**) and fast browser vertical slice with a clear **"try it now"** moment before expanding scope.
- **Guided refinement ladder:** Re-sequenced the workflow into iterative rungs (`Core Loop Feel`, `Objectives & Clarity`, `Content & Levels`, `Art Direction & Audio`, `UX, Onboarding & Mobile`, `Polish & Perf`, `Intro Video, Security & Release`), keeping the game playable after every step with playtest checkpoints, multi-select refinement questions (+ free-text `other`), and clear done definitions.
- **Sequenced quality bars:** Retained Ultra 60 fps default with graceful fallbacks, adaptive soundtrack (`MusicSeed`), `zoto` GPU intro video, security scanning, and **no Docker Hub publish** rules — sequenced along the refinement ladder rather than front-loaded.
- **Reference case studies clearly labelled:** Marked `genre-catalog.md`, the `--greybox` overlay (`src/game/sim.ts`), `procedural-levels` notes, `audio-and-music` / `visual-qa-and-workflows` CLI snippets, and `dimensions.json` as internal reference case studies / technical fixtures only — never offered as starting game ideas.
- **Validation & tests:** Added `validateNoCannedStarterIdeas()` to `scripts/validate-plugin.mjs` and negative regression cases to `scripts/test-tools.mjs`.

## 1.2.0

- Public `zotoio/D20` repository; documented release flow (`RELEASE.md`, `pnpm run release`).
- Agent Plugins v1.1.0 MCP discovery via root `mcp.json` and the D20 local GPU MCP server.
- Skills `d20-inception`, `d20-orchestrator`, and `skill-chain-orchestrator`; bundled `scripts/skill-chains/` toolchain and `/D20-inception` spec-backed planning flow.
- Local GPU pipeline under `skills/ai-asset-pipeline/local_gpu/` (TRELLIS.2, Stable Audio 3, MCP handoff), with local NVIDIA/Linux hardware documented as optional.
- CRUX Compress v2.11.8 repository memories scaffolding under `.crux/` and `memories/`.
- Marketplace distribution: Cursor sync copy in zoto-agents; Claude Code and Codex install pinned releases from this repo.

## 1.1.0

- Initial vendor-neutral Open Game Studio Agent Plugin: 18 skills, portable security hooks, 44 upstream repositories reviewed in `SECURITY-REVIEW.md`.