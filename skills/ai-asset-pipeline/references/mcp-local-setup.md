# D20 Local MCP (stdio)

The **D20 MCP server** exposes a small tool surface that reuses the same Python batch core as `scripts/ogs_asset_batch.py`. Bindings stay **stdio** (default) so credentials and GPU services remain on loopback.

## Agent Plugins v1.1.0 discovery

Clients discover MCP servers from the plugin root **`mcp.json`** (spec §6). This repo ships:

- **`mcp.json`** — `${PLUGIN_ROOT}` paths so the server runs correctly when the client loads the plugin from a **separate game/demo repo**
- **`cwd`**: `${PLUGIN_ROOT}` with **`OGS_LOCAL_GPU_ROOT`**: `${PLUGIN_DATA}/ogs-local-gpu` for per-install model caches

Agent Plugins resolves `${PLUGIN_ROOT}` and `${PLUGIN_DATA}` at launch; do not duplicate those keys inside the MCP `env` object.

## Manual MCP config (non–plugin clients)

```json
{
  "mcpServers": {
    "d20-open-game-studio": {
      "command": "python3",
      "args": ["/absolute/path/to/D20/skills/ai-asset-pipeline/mcp/d20_mcp_server.py"],
      "cwd": "/absolute/path/to/D20",
      "env": {
        "OGS_LOCAL_GPU_ROOT": "~/.local/share/ogs-local-gpu",
        "COMFYUI_HOST": "127.0.0.1",
        "COMFYUI_PORT": "8188"
      }
    }
  }
}
```

Use the **game demo monorepo** as `project_root` in tool calls, not the D20 plugin root.

## Tool flow (token-efficient)

1. **Design / scaffold (AI):** `game-director` + engine skills. No GPU.
2. **User approves** brief → write `design/production-handoff.json` (see `schemas/production-handoff.schema.json`).
3. `d20_handoff_validate` → `d20_handoff_compile` (writes batch manifest).
4. `d20_batch_start` → `d20_batch_await` (one blocking call; server polls internally).
5. Optional: `d20_workflow_compose` with `phase=uhd_production` for skill order without loading bodies.

## Quality presets

See `references/quality-presets.json`. **~30k triangles** is the **prototype / web** default, not a cap on `uhd_production` desktop LOD0. The batch runner passes `texture_max_px` and character/prop triangle budgets into TRELLIS.2 (`--texture-size`, `--decimation`) via `OGS_TEXTURE_MAX_PX` / `OGS_TRELLIS2_DECIMATION`.

## Local GPU install + diagnose

```bash
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --dry-run
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py          # studio host with NVIDIA GPU
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --diagnose
```

## Security

- MCP tools refuse paths outside `project_root`.
- External skills must pass `d20_external_skill_check` against `skills/d20-orchestrator/references/external-skill-admissions.json`.
- D20 `hooks/security-guard.mjs` still applies to the parent agent; MCP does not disable hooks.