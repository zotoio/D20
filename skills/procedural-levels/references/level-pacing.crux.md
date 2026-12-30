---
generated: 2026-12-30 01:00
sourceChecksum: "2154543146"
cruxLevel: 40
beforeTokens: 171
afterTokens: 195
reducedBy: -14%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Make It a Level, Not Noise

```crux
⟦CRUX:level-pacing.md
Ρ{level pacing; place enemies, rewards, keys, doors in generated layout}

R{
  generation → layout; own rules → pacing
    place enemies + rewards by distance from start
    safe area first; rest after each hard part
  reaching the exit is not enough:
    keys reachable before their doors
    every jump must fit the player
    check both w/ same flood fill
      (walkDistances in assets/tile-solver.mjs)
  test many seeds: run greybox-and-feel bots over ≥40 seeds
  hand-make the first level — it teaches the game
}
⟧
```
