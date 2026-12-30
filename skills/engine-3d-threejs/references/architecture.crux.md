---
generated: 2026-12-30 01:00
sourceChecksum: "469962667"
cruxLevel: 40
beforeTokens: 210
afterTokens: 247
reducedBy: -18%
confidence: 96
---

> [!IMPORTANT]
> Generated file - do not edit!

# Game Architecture & Update Order

```crux
⟦CRUX:architecture.md
Ρ{Game architecture+update order; Three.js loop, add a system, reproducible captures/replays}
Π.dirs{src/core/, src/game/, src/entities/, src/systems/, src/utils/}

Γ.loop{
 1. Poll input intents (keyboard, pointer, touch)
 2. Advance fixed-timestep simulation (fixedDt = 1 / 60, clamped frame delta Math.min(dt, 0.1))
 3. Step physics (physics-and-destruction), AI (game-ai-yuka), and gameplay rules
 4. Sync render meshes, update animations (characters-and-animation), EZ-Tree wind, and three.quarks (vfx-and-particles)
 5. Update camera rig, HUD, and audio events (audio-and-music), then render
 6. Route all gameplay randomness through the seeded PRNG (src/utils/random.ts) so captures and replays stay reproducible
}
⟧
```
