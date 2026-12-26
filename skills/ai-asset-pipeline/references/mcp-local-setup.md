# D20 Local MCP (stdio)

## Install root (single canonical path)

Resolution order (same for **MCP**, **installer**, and **runtime**):

1. `OGS_LOCAL_GPU_ROOT` (explicit override)
2. `${PLUGIN_DATA}/ogs-local-gpu` when `PLUGIN_DATA` is set (plugin MCP sets this via root `mcp.json`)
3. `~/.local/share/ogs-local-gpu` for standalone CLI use

Plugin MCP (`mcp.json` at repo root):

```json
"env": { "OGS_LOCAL_GPU_ROOT": "${PLUGIN_DATA}/ogs-local-gpu" }
```

## Agent Plugins v1.1.0 discovery

Clients load **`mcp.json`** at the plugin root (spec §6). `${PLUGIN_ROOT}` points at the D20 plugin checkout; game/demo repos use `project_root` in tool calls separately.

## Local GPU install + diagnose

```bash
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --dry-run
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --diagnose   # exit 1 on failure
```

Downloads use **`huggingface_hub`** (`snapshot_download` / `hf_hub_download`) via the pinned bootstrap venv (`hf` CLI). Comfy weights land under `src/comfyui/models/{diffusion_models,text_encoders,vae}/`.

TRELLIS.2 uses a **re-runnable** installer (no `sudo`, extensions under `<install_root>/extensions/`, pinned git SHAs). Gated HF models (DINOv3, RMBG-2.0) are reported in `--diagnose` with exact acceptance URLs.

## zoto studio

`compile_batch_manifest` sets `studio.visible_blender: true` when `OGS_STUDIO_PROFILE=zoto` or `HOSTNAME` starts with `zoto`. Blender runs with a user startup script (`show_splash = False`).

## Security

MCP tools refuse paths outside `project_root`. Loopback-only ComfyUI (`127.0.0.1:8188`).