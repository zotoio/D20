---
generated: 2026-12-30 01:00
sourceChecksum: "2808508483"
cruxLevel: 40
beforeTokens: 285
afterTokens: 329
reducedBy: -15%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# D20 MCP deterministic batches

```crux
⟦CRUX:d20-mcp-batches.md
Ρ{D20 MCP deterministic batches; GPU, hero asset, WebGL capture, visual QA
  after approved production handoff}

Γ.batch{
  d20_handoff_compile → d20_batch_start → d20_batch_await
    (single blocking MCP call)
}

Λ.one-cmd{
  d20_hero_asset_build (d20-hero-asset):
    ComfyUI (+ .safetensors LoRA) → TRELLIS.2
    → Blender 5.2.1 visible <25k-tri GLB → turntable contact sheet
    → optional Jev visual-QA
  d20_capture_webgl (d20-capture-webgl):
    deterministic 1080p60 Playwright real-GPU WebGL capture
    → ffmpeg MP4 (+ tilt-shift/subtitles/audio hooks)
    → 4 canonical keyframes → optional Jev visual-QA
  d20_visual_qa (d20-visual-qa):
    cheap TypeSafe Jev vision gate (--mode asset and --mode gameplay)
    returns structured pass, score, findings, fix_instructions
    before escalating to frontier review or human checkpoints
}

R.escalate{
  escalate to AI agent only for creative direction
    or failures listed in escalate (or Jev visual-QA fix_instructions)
}

P.setup{
  stdio MCP wiring: references/mcp-local-setup.crux.md
}
⟧
```
