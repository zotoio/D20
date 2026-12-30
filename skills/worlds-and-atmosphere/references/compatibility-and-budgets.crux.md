---
generated: 2026-12-30 01:00
sourceChecksum: "3773278057"
cruxLevel: 40
beforeTokens: 833
afterTokens: 869
reducedBy: -4%
confidence: 96%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Compatibility Matrix and Frame Budgets

```crux
⟦CRUX:compatibility-and-budgets.md
Ρ{Compatibility matrix + frame budgets; pick world libraries, three.js version or renderer, desktop and phone frame budgets}

R.add{replace boxes with real shapes, keeping the collision sizes from the rules; then add one of water, grass or terrain, whichever the game is about; add a second only if the frame time allows it}

R.matrix{
 postprocessing 6.39→bloom, anti-aliasing, tone mapping; skip when using WebGPU; three.js 0.168 to 0.187; WebGL
 @takram/three-atmosphere 0.19→realistic sky, haze, time of day; skip when the look is stylised; three.js 0.170 or later; WebGL
 weedsjs 0.24→dense grass, crops, plants; skip when grass would hide danger; three.js 0.185 to 0.187; both
 procedural-terrains 2.1→huge or endless land, small planets; skip when the arena is flat; three.js 0.185 only; WebGL
 Ultra Water→a sea the game is about; skip when you need a pond; three.js 0.186 or later; WebGL
 @dgreenheck/ez-tree 1.1→trees (see engine-3d-threejs); skip when one tree must be a hero model; three.js 0.167 or later; WebGL
}

R.three{⊛the current three.js release (0.188) is too new for postprocessing, weedsjs and procedural-terrains; check the set you picked, then scaffold with the version it prints}

R.nocombine{
 Ultra Water with postprocessing, three-atmosphere or procedural-terrains; each brings its own final image step, so colours are corrected twice
 Ultra Water with procedural-terrains: no three.js version suits both
 procedural-terrains with scene lights on its ground: it uses its own sun and ignores yours; match your sun to it
}

R.verified{recipes in the sky and water/grass/terrain references were type-checked; sky, post, reflection and grass ones were also run in a browser}

R.budgets{aim for the first column; treat the second as the point where you must cut something
 draw calls: desktop 120 / 300; phone 60 / 120
 triangles on screen: desktop 300k / 1.5M; phone 100k / 300k
 shadow map: desktop 2048; phone 1024
 pixel ratio: desktop 2; phone 1.5
 full-screen effects: desktop 3; phone 1
 download: desktop 15 MB; phone 8 MB
}

R.gpu{volumetric clouds, dense grass and Ultra Water need a real GPU; measure on the user's hardware with package-and-ship/scripts/playtest_rounds.mjs; frame times from a software renderer mean nothing
 on an RTX 4090 at 1920×1080, small test scenes drew about 2,700 frames per second with grass, 600 with clouds, and 360 to 400 with procedural-terrains; use these to compare costs; a full game on an ordinary computer will be far slower
}

R.adaptive{if too slow on mobile or low-power hardware, let the adaptive-quality governor lower the fps target first (60 → 40 → 30 on refresh divisors) and cut pixel ratio, shadow size, grass distance, or effects only as a last resort; desktop and capable hardware keep Ultra 60; never cut what the player needs to see; first-person hands and held objects stay at LOD0; see game-director/references/adaptive-quality.crux.md}

Λ.script{
  node <game-director-dir>/scripts/check_stack.mjs weedsjs postprocessing
  node <engine-3d-threejs-dir>/scripts/scaffold_game.mjs ./my-game --greybox --three 0.187
}

R.list{node <game-director-dir>/scripts/check_stack.mjs --list shows the library ids}
⟧
```
