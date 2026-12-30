---
generated: 2026-12-30 01:00
sourceChecksum: "2311861670"
cruxLevel: 40
beforeTokens: 269
afterTokens: 284
reducedBy: -6%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Sprite Kits and Animation Loops

```crux
⟦CRUX:sprite-kits-and-slicing.md
Ρ{sprite kits, slicing, seamless loops}
Κ{use=slice sprite/icon sheet | find seamless loop frame | small sprites read well}

R{bold readable silhouettes at >= 128px (or slice a kit)
  one horizontal facing; flip in-engine so left/right stay consistent
  trim transparent alpha haze (alpha <= 16 → 0) on transparent PNGs
  pixel_art_crisp LoRA: slice with grid_slice.py » nearest-neighbor downscale to native sprite size}

Λ.slice{2x2|3x3 kit → clean RGBA PNGs; sanitized filenames; confined in output dir; needs Pillow}
    python3 <this-skill-dir>/scripts/grid_slice.py kit.png -o public/assets/ui/ --grid 2x2 --names "sword,shield,potion,helm"

Λ.loop{cleanest seamless loop frame in exported sequence; needs numpy and Pillow}
    python3 <this-skill-dir>/scripts/find_loop_frame.py frames/ --skip 10 --min-gap 5

R.help{either script --help for all options}
⟧
```
