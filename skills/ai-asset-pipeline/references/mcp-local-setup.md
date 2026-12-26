# D20 Local MCP (stdio)

## Install root (shared across demo repos)

**Default:** `~/.local/share/ogs-local-gpu`

Used by the **manual installer**, **runtime adapters**, and **plugin MCP** (root `mcp.json` does **not** set `OGS_LOCAL_GPU_ROOT`, so all paths match).

Override only with `export OGS_LOCAL_GPU_ROOT=/custom/path`.

## Agent Plugins v1.1.0 discovery

Clients load **`mcp.json`** at the plugin root (spec §6). `${PLUGIN_ROOT}` points at the D20 plugin checkout; game/demo repos still pass their own `project_root` in tool calls.

## Local GPU install + diagnose

```bash
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --dry-run
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --diagnose   # exit 1 on failure
```

Optional: `OGS_VERIFY_HF_PATHS=1 pnpm run test:scripts` confirms every pinned `hf_hub_download` path exists on the Hub.

## Security

MCP tools refuse paths outside `project_root`. ComfyUI binds **127.0.0.1** only.