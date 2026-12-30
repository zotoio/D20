---
generated: 2026-12-30 01:00
sourceChecksum: "2930481898"
cruxLevel: 40
beforeTokens: 328
afterTokens: 339
reducedBy: -3%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Hero-Quality First-Person Viewmodels (Mandatory Gate)

```crux
⟦CRUX:hero-viewmodel-assets.md
Ρ{hero-quality FP viewmodels; mandatory gate}
Κ{use=FP hands, arms, tools, weapons, or held objects}

⊛ All hands or objects held by users must be super high quality.
  prioritize hero asset fidelity; ¬ship placeholder boxes, capsules, or low-craft flat-shaded mitts

R.hands{sculpted articulated palms, wrists, knuckles, individual fingers
  via high-craft Blender/TRELLIS.2 hero pipeline
  clean under LOD/triangle budgets; crisp silhouette bevels}

R.pbr{albedo SRGBColorSpace; normal, roughness, metallic, AO NoColorSpace
  authored in Material Maker, Blender or TRELLIS.2
  close-up texel density for first-person inspection}

R.qa{turntable contact-sheet: visual_qa_jev.py --mode asset (d20-visual-qa)
  inspect fingers, grips, seams, surface response, held-object contact points
  then wire viewmodel layer (engine-3d-threejs, characters-and-animation)}

R.full{viewmodel layer, near plane, FOV, animation, mobile placement, LOD0:
  ../../game-director/references/production-gates.crux.md}

    python3 <this-skill-dir>/scripts/visual_qa_jev.py --help
⟧
```
