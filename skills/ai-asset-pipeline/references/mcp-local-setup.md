# D20 Local MCP (stdio)

The **D20 MCP server** exposes a small tool surface that reuses the same Python batch core as `scripts/ogs_asset_batch.py`. Bindings stay **stdio** (default) so credentials and GPU services remain on loopback.

## Cursor / Claude Desktop config snippet

The plugin manifest registers the server under `plugin.json` → `extensions.dev.opengamestudio.d20.mcpServers` (Agent Plugins v1.1.0). Clients that read plugin extensions can launch it without duplicating config.

You can also add to your user MCP config (paths assume the D20 plugin repo is cloned at `~/D20`):

```json
{
  "mcpServers": {
    "d20-open-game-studio": {
      "command": "python3",
      "args": ["/absolute/path/to/D20/skills/ai-asset-pipeline/mcp/d20_mcp_server.py"],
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

See `references/quality-presets.json`. **~30k triangles** is the **prototype / web** default, not a cap on `uhd_production` desktop LOD0.

## Security

- MCP tools refuse paths outside `project_root`.
- External skills must pass `d20_external_skill_check` against `skills/d20-orchestrator/references/external-skill-admissions.json`.
- D20 `hooks/security-guard.mjs` still applies to the parent agent; MCP does not disable hooks.