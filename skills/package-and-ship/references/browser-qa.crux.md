---
generated: 2026-12-30 01:00
sourceChecksum: "4162367905"
cruxLevel: 40
beforeTokens: 1010
afterTokens: 785
reducedBy: 22%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Browser QA and Canvas Inspection

```crux
⟦CRUX:browser-qa.md
Ρ{Browser QA+canvas inspect; web build as real player sees it}
Κ{captures,errors,blank canvas,mobile layout,release gates}
Κ{script paths relative to package-and-ship; run cmds from game project+prefix that folder}

Γ.prod{
 1. pnpm run build
 2. pnpm run preview @127.0.0.1
 3. scripts/inspect_canvas.mjs (needs playwright in game project|environment)
 4. python3 ../game-director/scripts/check_evidence.py . --manifest artifacts/evidence.json
}
R.manifest{../../game-director/references/evidence-and-qa.crux.md}

Ω.web_ship{∀build_mode; full gates: ../../game-director/references/production-gates.crux.md
 base: "./" in vite.config.ts (itch.io subpaths, Tauri WebViews, Capacitor assets)
 debug overlays (lil-gui, stats, test hooks) gated behind dev|explicit query flag
 0 console errors; 0 page errors; 0 404 asset requests
 non-blank varied pixels
 HUD fits desktop 1280x720 & mobile 390x844
}

Ω.onboarding{required; @demos/guidance in zotoio/D20-games (packages/guidance)
 ∀mechanic (environment management, guns/weapons, tools, movement, later unlocks)→interactive show-how on first intro|unlock; advances on real input; skippable; re-offers on struggle
 Help Codex: desktop (H / ? / F1 / button), touch (>= 44×44px safe-area button), gamepad (Select)
 pauses gameplay; Replay tutorial; dismiss (tap outside, X, Esc, same key); 0 lingering input interception
 evidence: active show-how + open Help Codex on desktop and mobile
}

Ω.viewmodel{required when hands|held objects exist
 sculpted articulated hands (¬boxy|capsule mitts)+hero PBR
 separate viewmodel layer+own near plane & FOV; 0 clipping hugging walls
 polished idle/move/action anims
 aspect-aware placement mobile portrait
 LOD0 ∀quality preset
}

Ω.adaptive{required ∀web/3D; ../../game-director/references/adaptive-quality.crux.md
 @demos/quality: capability probe, targetFps/fpsPolicy, ResolutionGovernor/QualityGovernor, persisted override+settled level; mobile+low-power default quality-first
 QA matrix: low-end mobile (390x844, DPR 3, 6× throttle), mid-range laptop (1080p, 4× throttle), high-end Ultra 60 fps locked
 mobile: stable locked 30/40/60; p90 within 10% of locked target; no quality drop below starting tier
 desktop+capable: Ultra 60; no visible popping
 manual override works & survives reload
}

Ω.build_mode{Fast Track skips stages, not gates
 passed: visual QA (Jev gate where present), tests, locked 60 fps/Ultra default w/ fallbacks, adaptive quality, mobile/touch, zoto intro video, adaptive soundtrack, security scans
}

Λ.inspect{
  node scripts/inspect_canvas.mjs --url http://127.0.0.1:5188 --state active --out artifacts/captures
  node scripts/inspect_canvas.mjs --url http://127.0.0.1:5188 --manifest artifacts/evidence.json
  node scripts/inspect_canvas.mjs --help
  --mobile = single phone-sized capture
  exit 1 on blank canvas, console|page error, or failed request
}
⟧
```
