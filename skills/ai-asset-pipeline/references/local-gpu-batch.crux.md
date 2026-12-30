---
generated: 2026-12-30 01:00
sourceChecksum: "224141262"
cruxLevel: 40
beforeTokens: 551
afterTokens: 540
reducedBy: 2%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Local GPU Batch and Hero Asset Build

```crux
⟦CRUX:local-gpu-batch.md
Ρ{local GPU batch + one-command hero asset}
Κ{use=approved handoff E2E on local GPU | one hero asset | install local tools}

R.read{local-gpu-pipeline.crux.md (install, resume, symptom table, model pins)
  local-gpu-security.crux.md (OSV notes, smoke commands)
  mcp-local-setup.crux.md (D20 MCP)
  quality-presets.json, upstream-pins.json}

R.install{scripts/setup_local_gpu.py (dry-run first) at pins in upstream-pins.json
  into shared ~/.local/share/ogs-local-gpu
  resume partial installs in place; never delete venvs}

Γ.batch{after user-approved production-handoff.json, run one manifest E2E}
    python3 skills/ai-asset-pipeline/scripts/ogs_asset_batch.py --project . --manifest .ogs-cache/batch.json --mock
  D20 MCP (mcp/d20_mcp_server.py): d20_handoff_compile → d20_batch_await
  budgets ← quality-presets.json: prototype/web ≈30k tris
    uhd_production desktop LOD0 can be much higher; LODs for web/mobile
  ACE-Step 1.5 music via batch music stage (loopback client in audio-and-music)
  one GPU job at a time; ComfyUI 127.0.0.1:8188 only; Gradio 127.0.0.1

Γ.hero{scripts/hero_asset_build.py (d20-hero-asset, MCP d20_hero_asset_build)
  ComfyUI (+ optional .safetensors LoRA) → TRELLIS.2
  → Blender 5.2.1 visible postprocess (<25k-tri GLB; no-splash, no-Cycles-enumeration, Wayland quit SIGSEGV salvage)
  → multi-angle turntable contact sheet (<id>_turntable_sheet.png)
  → optional Jev asset visual-QA gate
  full flags: visual-qa-and-workflows.crux.md}
    python3 <this-skill-dir>/scripts/hero_asset_build.py \
      --project . --id hero_unit --prompt "stylized hero turnaround" \
      --max-tris 24500 --style-ref design/org1.jpg --run-qa

Λ.help{python3 <this-skill-dir>/scripts/ogs_asset_batch.py --help
  python3 <this-skill-dir>/scripts/hero_asset_build.py --help
  python3 <this-skill-dir>/scripts/setup_local_gpu.py --help
  --dry-run | --mock for zero-GPU CI}
⟧
```
