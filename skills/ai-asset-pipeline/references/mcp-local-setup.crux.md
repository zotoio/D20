---
generated: 2026-12-30 01:00
sourceChecksum: "3924655911"
cruxLevel: 40
beforeTokens: 649
afterTokens: 629
reducedBy: 3%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# D20 Local MCP (stdio)

```crux
⟦CRUX:mcp-local-setup.md
Ρ{D20 Local MCP (stdio); shared GPU install root}

Φ.root{default ~/.local/share/ogs-local-gpu
  used by manual installer, runtime adapters, plugin MCP
  root mcp.json does not set OGS_LOCAL_GPU_ROOT → all paths match
  override only: export OGS_LOCAL_GPU_ROOT=/custom/path}

R.discover{clients load mcp.json at plugin root (spec §6)
  ${PLUGIN_ROOT} = D20 plugin checkout
  game/demo repos still pass their own project_root in tool calls}

Λ.install{
    python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --dry-run
    python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py
    python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --install trellis2 skintokens kimodo qwen3_tts stable_audio_3
    python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --diagnose
  diagnose: exit 1 on hard failures; gated HF = warnings
  resume without wiping an existing tree (e.g. after a partial zoto install)}

R.strategies{CUDA extensions, companion decoder paths, venv reuse, failure isolation:
  local-gpu-pipeline.crux.md and trellis-and-material-maker.crux.md (Installer strategies)
  never delete venvs/ or re-download present models
  never accept gated HF licences for the user
  optional: OGS_VERIFY_HF_PATHS=1 pnpm run test:scripts
    confirms every pinned hf_hub_download path exists on the Hub}

P.sec{MCP tools refuse paths outside project_root
  ComfyUI binds 127.0.0.1 only
  d20_capture_webgl refuses non-loopback URLs
  d20_visual_qa reads JEV_API_KEY (or TYPESAFE_API_KEY) strictly from env
    never exposes or forwards secrets into children
    (Blender, ComfyUI, TRELLIS.2, Playwright, ffmpeg, or batch jobs)}

E.tools{d20-open-game-studio
  d20_handoff_validate / d20_handoff_compile / d20_batch_start / d20_batch_await — deterministic local-GPU batch
  d20_workflow_compose / d20_workflow_execute / d20_external_skill_check — phase skill composition & admission
  d20_visual_qa — cheap Jev vision gate (asset and gameplay; dry_run / mock)
  d20_hero_asset_build — ComfyUI (+ .safetensors LoRA) → TRELLIS.2 → Blender 5.2.1 visible <25k-tri GLB + turntable (+ optional Jev QA)
  d20_capture_webgl — 1080p60 Playwright real-GPU WebGL + ffmpeg MP4 (tilt-shift/subtitles/audio) + 4 canonical keyframes (+ optional Jev QA)}
⟧
```
