---
generated: 2026-12-30 01:00
sourceChecksum: "1915732873"
cruxLevel: 40
beforeTokens: 889
afterTokens: 809
reducedBy: 9%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Blender MCP and img2threejs

```crux
⟦CRUX:blender-mcp-and-img2threejs.md
Ρ{Blender MCP live window + img2threejs picture-to-Three.js}
Κ{Blender MCP tested with Blender 5.2.1
  img2threejs: only dry run + free local start tested; nothing sent to a paid service}

    game-director/scripts/check_stack.mjs mcp-for-blender img2threejs

P.wait{neither tool worth set-up time while game still grey boxes; wait for fun check}

E.mcp{ahujasid/mcp-for-blender https://github.com/ahujasid/mcp-for-blender @ ed60f22a, version 2.7.0
  needs Blender 3.0+, Python 3.10+, uv}

⊛ Get the user's yes first. Agent can run any Python inside Blender with all of the user's permissions.

Γ.install{1 install uv from the system's package manager
    ¬upstream one-line installers that pipe a download into a shell
  2 uvx mcp-for-blender@2.7.0 install-addon
  3 add the server to your own client's MCP settings
    ¬upstream setup command (edits every agent client it finds)}

Φ.mcp{
  "mcpServers": {
    "blender": {
      "command": "uvx",
      "args": ["mcp-for-blender@2.7.0"],
      "env": { "DISABLE_TELEMETRY": "true", "BLENDER_MCP_SAFE_MODE": "1" }
    }
  }
}

P.mcp{usage reporting on by default; DISABLE_TELEMETRY=true turns it off
  leave add-on sharing option off (sends prompts, code, screenshots)
  needs an open Blender window; add-on refuses blender --background
    automatic jobs without a window → blender --background --python
  safe mode partial: blocked import os in test, but any program can reach Blender on port 9876 without a password
    close connection when finished; never forward the port
  save first, in a copy of the file; no undo across a long script
  some model generators cost money → ask before each first use; check licence of every downloaded model
  Licence: GPL-3.0-or-later since 2.4.0; does not affect models you make
    ¬copy its code into the game or this plugin}

E.i2t{img2threejs/img2threejs https://github.com/img2threejs/img2threejs @ d4a67955 (Apache-2.0)
  rebuilds a pictured object as Three.js shapes; macOS and Linux only
  <your-agent> must be hermes | claude | codex | opencode, already installed
  Cursor is not on the list → clone pinned commit; ask agent to read its SKILL.md
  good: hard-edged props, vehicles, buildings
  poor: faces, cloth, anything that must bend}

    pnpm dlx img2threejs@0.3.0 install --host <your-agent> --ref d4a67955a83f4b8c9a2a4da02fe9443f13c560e4 --dry-run

R.i2t{read dry run » repeat without --dry-run once user agrees
  full commit after --ref keeps the reviewed version
  files in ~/.img2threejs/releases with a link from the agent's skill folder
  normal route spends Tripo credits; free route: --profile procedural-generic
    otherwise state the cost and get a yes first
  leave --decider jev off (optional, costs money, sends pictures to an outside service)
  use pictures the user may use; copying a product or character can break rights even when the code is new
  budget: merge fixed parts; prop under about 5,000 triangles; simple collision box}
⟧
```
