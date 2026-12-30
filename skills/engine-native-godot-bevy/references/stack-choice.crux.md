---
generated: 2026-12-30 01:00
sourceChecksum: "3571155849"
cruxLevel: 40
beforeTokens: 463
afterTokens: 451
reducedBy: 3%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Choosing a Native Stack

```crux
⟦CRUX:stack-choice.md
Ρ{choose native stack: Godot | Bevy | Unity | Unreal; build gates}

R.pick{
  Godot 4: mature OSS 2D/3D desktop + built-in Jolt Physics
    + deterministic --write-movie capture
  Bevy: pure-Rust ECS + compile-time guarantees
  Unity (CoplayDev/unity-mcp) | Unreal Engine 5 (ChiR24/Unreal_mcp EngineWire)
    via MCP when user is building in those engines
}

Π.gates{
  Godot 4 (GDScript):
    user will also edit in Godot editor; fastest iteration; broadest export
    godot --headless --import
      → godot --headless --check-only --script <f>.gd
      → godot --headless --quit
      (grep logs for SCRIPT ERROR)
  Godot 4 (C# / .NET):
    long unattended builds; dotnet build catches type errors early
    dotnet build → godot --headless --import → godot --headless --quit
  Bevy (Rust ECS):
    pure-code Rust, thousands of entities, strict type safety
    cargo fmt → cargo check → cargo build
  Unity Editor + Unity MCP:
    existing Unity project needing scene/prefab/script/test automation
    DISABLE_TELEMETRY=true uvx --from mcpforunityserver==10.3.0 mcp-for-unity --transport stdio
    (ask first!)
  Unreal Engine 5 + EngineWire MCP:
    existing UE5 project needing Blueprint/level/lighting/Sequencer automation
    pnpm dlx unreal-engine-mcp-server@0.6.0 on 127.0.0.1:3000
    (ask first!)
}

R.versions{
  always check installed first:
    godot --version, dotnet --version, cargo --version
  match project.godot config_version,
    .csproj Godot.NET.Sdk,
    Cargo.toml bevy minor
    to installed toolchain ¬guess from memory
}
⟧
```
