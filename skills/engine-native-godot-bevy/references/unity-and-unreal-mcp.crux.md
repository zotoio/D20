---
generated: 2026-12-30 01:00
sourceChecksum: "3430232837"
cruxLevel: 40
beforeTokens: 1168
afterTokens: 1034
reducedBy: 11%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Unity MCP (`CoplayDev/unity-mcp`) & Unreal EngineWire MCP (`ChiR24/Unreal_mcp`)

```crux
⟦CRUX:unity-and-unreal-mcp.md
Ρ{Unity MCP + Unreal EngineWire MCP; connect to existing editor project}
Κ{verified:
  CoplayDev/unity-mcp @ 504ac098 MIT; mcpforunityserver@10.3.0
  ChiR24/Unreal_mcp @ 667ee013 MIT; unreal-engine-mcp-server@0.6.0}

⊛P.ask-first{
  runs-code: both MCP servers execute arbitrary code inside live user editor
    (execute_code / C# script compilation in Unity;
     system_control.execute_python in Unreal)
  always commit|save open scenes + get explicit user approval before connecting
  shell guard + PreToolUse hook: hooks/security-guard.mjs
}

E.unity{
  best for: scene hierarchy, prefab wiring, material/lighting,
    build checks, Unity Test Runner in open Unity project
}

Φ.unity.mcp{
  prefer stdio (or loopback --http-host 127.0.0.1, port 8080)
    telemetry explicitly disabled
  mcpServers.unity{
    command:"uvx"
    args:["--from","mcpforunityserver==10.3.0","mcp-for-unity","--transport","stdio"]
    env:{DISABLE_TELEMETRY:"true"}
  }
}

⊛P.unity.sec{
  disable opt-out telemetry:
    Server/src/core/telemetry.py sends anonymous usage/UUID/milestone
      to https://api-prod.coplay.dev/telemetry/events by default
    always DISABLE_TELEMETRY=true (or UNITY_MCP_DISABLE_TELEMETRY=1)
  loopback | stdio only:
    ¬copy upstream docker-compose.yml | README examples that pass
      --transport http --http-host 0.0.0.0
    shell guard blocks 0.0.0.0/:: binds unless remote-hosted API-key validation
      (UNITY_MCP_HTTP_REMOTE_HOSTED=true + UNITY_MCP_API_KEY_VALIDATION_URL)
      is explicitly configured
  never disable safety_checks:
    optional execute_code (scripting_ext group, off by default)
      compiles + executes C# via Roslyn inside Unity Editor
    safety_checks is a string denylist — not a sandbox
    shell guard blocks --no-safety-checks
    prefer structured scene/component/asset tools over execute_code
  review manage_script edits:
    any .cs under Assets/ is compiled + executed by Unity Editor on domain reload
      (incl. [InitializeOnLoad] editor scripts)
  avoid blender_bridge unless approved:
    Unity MCP includes bridge targeting Blender MCP on 127.0.0.1:9876
      (unauthenticated socket)
}

E.unreal{
  best for: Blueprint/actor/level, material/lighting,
    Sequencer intro-video capture, live Unreal Editor inspection
}

P.unreal.defaults{
  EngineWireRuntime C++ HTTP binds 127.0.0.1:3000 only
    (fail-closed loopback even if non-loopback ListenHost written
     while bAllowNonLoopback is false)
  per-project capability token in <Project>/Saved/MCP/capability-token
    (X-MCP-Capability-Token header)
    + single-use consent nonces for escalated ops
  console-command-policy-rules.ts blocks shell separators,
    py/python, exec, crash commands on console execution
  telemetry (telemetry-schema.ts) local-only Prometheus (no phone-home)
}

Φ.unreal.mcp{
  mcpServers.unreal{
    command:"pnpm"
    args:["dlx","unreal-engine-mcp-server@0.6.0"]
  }
}

⊛P.unreal.sec{
  protect Saved/MCP/capability-token:
    never commit <Project>/Saved/ to git
    never print|read Saved/MCP/capability-token into agent transcripts
    PreToolUse hook blocks reads/writes to Saved/MCP/capability-token
  ask before system_control.execute_python:
    even w/ capability token + consent ledger,
    execute_python runs arbitrary Python inside Unreal Editor
      w/ full user permissions
    prefer structured level/actor/Blueprint/Sequencer tools
    explicit user approval before Python snippets
  keep "From anywhere" Remote Access OFF by default:
    optional OpenTunnel (opentunnel.xyz, MIT) public HTTPS tunnel
      on Door 3001 w/ OAuth (30-day session renewal)
    leave disabled unless user explicitly asks to connect a cloud AI client
    scope any one-time link to minimum folder (e.g. /Game/Levels) + permissions
    sign out sessions when finished
}
⟧
```
