---
generated: 2026-12-30 01:00
sourceChecksum: "1539297875"
cruxLevel: 40
beforeTokens: 327
afterTokens: 366
reducedBy: -12%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Layered Impact VFX

```crux
⟦CRUX:impact-layering.md
Ρ{Layered impact VFX; combat hit, ability, explosion or destruction must feel strong and stay readable}

R.beats{a convincing impact or explosion is not a single-sprite puff; combine three beats driven by typed gameplay events (cast, impact, destroy)
 1. Anticipation (80–250 ms): telegraph ring, charging core shrink, pitch rise, bright rim outline so the player can react
 2. Impact (1–4 frames):
    bright additive core flash + shockwave ring mesh
    fast directional sparks (RenderMode.StretchedBillBoard)
    brief hitstop (30–60 ms freeze or time-dilation) + damped camera trauma shake
    transient PointLight flash (pooled, ⊛never new PointLight() per hit!)
 3. Aftermath (0.4–2.5 s): rising alpha-blended dark smoke (NormalBlending, depthWrite: false), glowing embers, scorch decal that fades cleanly
}

R.readability{
 keep player VFX calmer than enemy threats: player attacks should never blind the player to incoming enemy telegraphs
 guard HDR bloom against NaN: never pass zero-length vectors into normalize() or negative bases into pow() in custom particle shaders
 verify with an unpaused motion capture sequence (anticipation → impact → aftermath) rather than a single still screenshot
}
⟧
```
