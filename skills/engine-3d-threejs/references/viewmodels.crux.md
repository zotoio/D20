---
generated: 2026-12-30 01:00
sourceChecksum: "4091250121"
cruxLevel: 40
beforeTokens: 359
afterTokens: 377
reducedBy: -5%
confidence: 96
---

> [!IMPORTANT]
> Generated file - do not edit!

# Hero-Quality First-Person Viewmodels

```crux
⟦CRUX:viewmodels.md
Ρ{Hero-quality first-person viewmodels; hands, tools, weapons, or any held object}
P.gate{mandatory; shared pass criteria+evidence: ../game-director/references/production-gates.crux.md}
P.quality{all hands|objects held by users must be super high quality}

R.viewmodel{
 Sculpted hands & hero PBR: articulated fingers/palms/wrists (never box/capsule mitts); calibrated albedo (SRGBColorSpace), normal, roughness, metallic, AO maps (NoColorSpace); lit by environment map + ACESFilmicToneMapping
 Separate viewmodel layer: own scene/layer/pass; dedicated near plane (e.g. 0.01–0.05 independent from world camera near plane) and dedicated FOV; clear depth buffer before viewmodel pass (or isolate depth) so hands/weapons never clip into world walls|Z-fight
 Polished idle / move / action animations: layered breathing idle, walk/sprint bob, look-sway lag, equip, recoil/use, reload/interact, crisp follow-through (characters-and-animation)
 Aspect-aware placement on mobile: adjust viewmodel FOV, horizontal/vertical anchor offset, and scale for portrait (390x844) and narrow viewports so held objects never clip awkwardly|obstruct center sightlines/touch HUD
 LOD: first-person hands and held objects stay at LOD0 on every quality preset
}
⟧
```
