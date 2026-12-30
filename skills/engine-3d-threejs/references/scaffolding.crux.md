---
generated: 2026-12-30 01:00
sourceChecksum: "2094344782"
cruxLevel: 40
beforeTokens: 500
afterTokens: 483
reducedBy: 3%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Scaffolding a Three.js Project

```crux
⟦CRUX:scaffolding.md
Ρ{Scaffolding a Three.js project; new 3D browser game|world, or a library needs older Three.js}

Φ.stack{three@^0.188.0, @types/three@^0.188.0, vite@^8.4.5, TypeScript, @dgreenheck/ez-tree (@^1.1.0); always pnpm; bind dev server to 127.0.0.1}

Λ.scaffold{
  node <this-skill-dir>/scripts/scaffold_game.mjs <target-dir> [--greybox] [--three <0.minor>] [--force]
  node <this-skill-dir>/scripts/scaffold_game.mjs --help
 --help usage line goes to stderr w/ exit code 2
 exit: 0 scaffolded; 1 template missing|target not empty; 2 bad usage

  node <this-skill-dir>/scripts/scaffold_game.mjs ./my-3d-game
  cd my-3d-game
  pnpm install
  pnpm run dev
}

Φ.options{
 --greybox overlays a structural technical reference harness (rules, settings, visuals in separate files, bots, test hooks). Use for new browser games; immediately replace placeholder rules in src/game/sim.ts w/ the user's own quick-win core loop (one verb, one goal, one feedback moment) — never pitch|ship the bundled placeholder as a starter game idea (see greybox-and-feel)
 --three 0.187 picks an older three.js. Some libraries do not accept 0.188 yet: postprocessing, weedsjs and procedural-terrains. game-director/scripts/check_stack.mjs prints the right version for your picks
 --force overwrites matching files in a non-empty target directory
}

Π.includes{vite@^8.4.5 (patched against GHSA-p4f5-76q4-ffq7); binds 127.0.0.1; clamped fixed-timestep loop; seeded PRNG; clean GPU disposal; resize handling; deterministic window.__GAME_TEST_HOOKS__ for package-and-ship/scripts/inspect_canvas.mjs; adaptive quality by default (src/quality/, mirroring @demos/quality, wired through createAdaptiveQuality)}
⟧
```
