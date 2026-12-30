---
generated: 2026-12-30 01:00
sourceChecksum: "331322184"
cruxLevel: 40
beforeTokens: 423
afterTokens: 411
reducedBy: 3%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Phaser 4 Project Setup & Adaptive Quality Wiring

```crux
⟦CRUX:phaser-setup.md
Ρ{Phaser 4 project setup + adaptive quality wiring}

Π.stack{
  Phaser 4 (phaser@^4.3.0) + Vite (vite@^8.4.5) + TypeScript
  2D browser + mobile; Tiled for maps; Pixelorama for animated pixel-art spritesheets
}

Λ.setup{
  pnpm create vite my-2d-game --template vanilla-ts
  cd my-2d-game
  pnpm add phaser
  pnpm add -D vite@^8.4.5
  bind Vite to 127.0.0.1 (vite --host 127.0.0.1) ¬0.0.0.0
  phaser v4.3+ ships version-pinned skills in node_modules/phaser/skills/
    (phaser4-core, tilemaps, tweens, physics, World3D)
  uncertain API → check node_modules/phaser/skills/
    | node_modules/phaser/types/phaser.d.ts
}

⊛R.quality{
  every web game incl. Phaser 4 ships adaptive quality by default
  full contract: ../game-director/references/adaptive-quality.crux.md
  1. copy engine-3d-threejs/assets/threejs-vite-starter/src/quality/ → src/quality/
     (or import @demos/quality in D20-games workspace)
     keep that API incl. targetFps + fpsPolicy (quality-first default on mobile)
  2. mobile + low-power: lower fps target first (60 → 40 → 30 on refresh divisors,
     steady pacing); degrade visual quality only as last resort
     desktop keeps Ultra 60
  3. drive game.scale / resolution, filters, particles, camera bounds
     from DEFAULT_BUDGETS + QualityGovernor
  4. offer Auto / Mobile / Low / Medium / High / Ultra; manual override always wins
}
⟧
```
