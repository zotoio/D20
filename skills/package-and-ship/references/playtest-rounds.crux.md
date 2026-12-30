---
generated: 2026-12-30 01:00
sourceChecksum: "2501275510"
cruxLevel: 40
beforeTokens: 486
afterTokens: 448
reducedBy: 8%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Playtest Rounds and Ultra 60 fps Fallbacks

```crux
⟦CRUX:playtest-rounds.md
Ρ{Playtest rounds+Ultra 60 fps fallbacks; stress-play, restarts, leaks, frame times (Rung 7, legacy Stage 8b)}
Κ{script paths relative to package-and-ship; run cmds from game project+prefix that folder}

Ω.perf{default Ultra 60 fps on capable GPUs; adaptive quality (@demos/quality|starter src/quality/)
 capability-based Auto preset; targetFps/fpsPolicy (quality-first on mobile+low-power: lock 60/40/30 before visual cuts); hysteresis governor; persisted settled level; manual Auto/Mobile/Low/Medium/High/Ultra override
 keep WebGL2 fallback when WebGPU absent; keep ?grey toggle
 full contract: ../../game-director/references/adaptive-quality.crux.md
}

Γ.rounds{scripts/playtest_rounds.mjs plays bot, idle player, random key mashing, phone-sized screen
 checks errors, restart time, memory growth over ten restarts; measures frame time; writes report.json + contact sheet
 needs window.__GAME_TEST_HOOKS__ that --greybox sets up
}

Γ.loop{
 1. look at contact sheet; a run can pass every check and still look wrong
 2. fix worst problem, then run again; ≥3 rounds
 3. add a round played by the user; scripts cannot judge fun
 frame time not measured → browser had no real GPU; measure on real hardware
}

Λ.playtest{
  node scripts/playtest_rounds.mjs --url http://127.0.0.1:5188 --out artifacts/playtest [--seconds 12]
 no --help flag; usage line above + file header list every option
 local URLs only; needs playwright in current project
 exit: 0 all measured checks passed; 1 a check failed; 2 bad usage
}
⟧
```
