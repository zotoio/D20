---
generated: 2026-12-30 01:00
sourceChecksum: "3302818338"
cruxLevel: 40
beforeTokens: 273
afterTokens: 326
reducedBy: -19%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Hero-Quality First-Person Viewmodel Rigging & Animation (Mandatory Gate)

```crux
⟦CRUX:viewmodel-rigging.md
Ρ{hero FP viewmodel rigging + anim; mandatory gate}
Κ{use when: rigging/animating FP hands, weapons, tools, any held object}

⊛R{All hands or objects held by users must be super high quality.}

R.gate{
  sculpted articulated rigs:
    full wrist, palm, thumb, individual finger bone chains
    ¬rigid mittens ¬fused slabs
    clean skin weighting at knuckle/wrist bends under close-up FOV
  hero PBR: keep vertex normals, tangents, UV seams clean through skinning + glTF export
    so normal/roughness/metallic maps read sharply inches from camera
  polished anim set — author + crossfade:
    idle (subtle breathing/sway)
    move (walk/sprint bob, inertia/lag, turn sway)
    action (equip/unequip, primary use/fire recoil, secondary action,
      reload/interact, follow-through)
    zero pops ¬floating grips
  exact contact sockets: anchor held weapons/tools to dedicated grip/hand bones
    validate grip alignment across desktop + narrow mobile aspect ratios
    (engine-3d-threejs)
}
⟧
```
