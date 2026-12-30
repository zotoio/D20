---
generated: 2026-12-30 01:00
sourceChecksum: "1490520195"
cruxLevel: 40
beforeTokens: 274
afterTokens: 287
reducedBy: -5%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# UHD AAA production handoff

```crux
⟦CRUX:production-handoff.md
Ρ{UHD AAA production handoff; prototype scaffolds → UHD AAA}

⊛R.gate{
  no local GPU work until user approves
    design/game-brief.md AND production-handoff.json
  skill order per phase: references/uhd-aaa-compose.json
    (uhd_production is creative direction only;
     turns deterministic after the handoff)
}

Π.presets{
  prototype | jams, mechanics spikes | ~30k default | web/mobile=same
  standard | polished demos | 60k + LODs | capped via LOD2
  uhd_production | showcase / AAA target | up to ~180k LOD0
    | ship LOD1/2 in browser builds
}

R.art{
  consistent art-direction LoRAs, stacked style + turntable before TRELLIS.2,
  .safetensors-only provenance in production-handoff.json
    (art_direction.lora_preset, art_direction.loras):
    ../ai-asset-pipeline/references/lora-pipeline.crux.md
}

Γ.next{
  compile + run handoff: references/d20-mcp-batches.crux.md
}
⟧
```
