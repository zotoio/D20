---
id: "a15e0q1"
title: "D20 v1.5.0 adaptive quality template default and production gate"
description: "Browser performance is adaptive based on capability. Templates vendor the @demos/quality API; shipping requires the adaptive-quality gate, QA matrix (mobile 6x / laptop 4x / Ultra 60), and a manual override that always wins."
type: "core"
strength: 2
created: 2026-12-29
modified: 2026-12-29
source: "d20-v1.5.0-adaptive-quality"
tags: [adaptive-quality, demos-quality, quality-gate, v1-5-0, ultra-60fps, mobile]
---

## Template default

- Every web/3D scaffold ships adaptive quality by default. Three.js starter vendors `src/quality/`, mirroring **`@demos/quality`** in `zotoio/D20-games` (`packages/quality`, PR #67).
- Auto preset uses GPU tier (WebGL/WebGPU), cores, `deviceMemory`, screen × DPR, touch, and battery/power-saving where available.
- Runtime governor with hysteresis steps resolution scale, DPR, post-FX, particles, shadows, draw distance, and LOD without visible popping.
- Persist the settled Auto level per device. Manual override **Auto / Mobile / Low / Medium / High / Ultra** always wins.
- First-person hands and held objects stay at LOD0.

## Production gate

- Block shipping unless adaptive quality is wired in, the QA matrix is recorded (`390x844` DPR 3 6× throttle; 1080p 4× throttle; Ultra 60 fps locked), target fps is held with no visible popping, and the manual override works.
- Keep the existing Ultra 60 fps bar and mobile/touch requirements.
- Contract: `skills/game-director/references/adaptive-quality.md`.
