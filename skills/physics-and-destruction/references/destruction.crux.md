---
generated: 2026-12-30 01:00
sourceChecksum: "477891565"
cruxLevel: 40
beforeTokens: 210
afterTokens: 236
reducedBy: -12%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Destructible Props & Crash Pattern

```crux
⟦CRUX:destruction.md
Ρ{Destructible props+crash; props/vehicles/structures break, fracture, throw debris}

Γ.crash{
 1. intact prop=single rigid body + simple box/convex collider + damage threshold (or impact impulse threshold impulse > breakImpulse)
 2. on break: remove intact body/mesh; spawn 4–12 pre-authored chunk meshes with lightweight box/convex dynamic bodies inheriting parent velocity + radial outward impulse + angular spin; emit typed impact event for vfx-and-particles (three.quarks dust/fire/sparks) and audio-and-music (Tone.js crash synth)
 3. cap active debris bodies (ring buffer/pool of 30–60 max); fade/remove sleeping chunks after 3–6 seconds so physics cost stays flat
}
⟧
```
