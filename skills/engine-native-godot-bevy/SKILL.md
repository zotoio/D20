---
name: engine-native-godot-bevy
description: Build desktop and native 2D/3D games or deterministic engine-rendered videos with Godot 4 (GDScript or C#/.NET using built-in Jolt Physics) and Bevy (Rust ECS). Covers build-time SceneTree scene generation, silent Godot serialization and physics traps, deterministic movie/offscreen capture, Bevy offscreen RenderTarget::Image capture, and Godot deserialization security rules (banning str_to_var and ConfigFile on untrusted data). Use for native Godot 4 or Bevy games and engine-rendered trailers.
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.0.0"
  repos: htdt/godogen, Donchitos/Claude-Code-Game-Studios, jrouwe/JoltPhysics
---

# Native Engines: Godot 4 (+ Jolt Physics) & Bevy

Pick **Godot 4** when you want a mature 2D/3D desktop engine with built-in **Jolt Physics** and deterministic `--write-movie` capture, or **Bevy** when you want a pure-Rust ECS codebase with compile-time guarantees and high entity counts.

## Choosing

| Stack | Choose When | Build Gate |
| --- | --- | --- |
| **Godot 4 (GDScript)** | User will also edit in Godot editor; fastest iteration; broadest export targets | `godot --headless --import` → `godot --headless --check-only --script <f>.gd` → `godot --headless --quit` (grep logs for `SCRIPT ERROR`) |
| **Godot 4 (C# / .NET)** | Long unattended builds where `dotnet build` catches type errors early | `dotnet build` → `godot --headless --import` → `godot --headless --quit` |
| **Bevy (Rust ECS)** | Pure-code Rust game, thousands of entities, strict type safety | `cargo fmt` → `cargo check` → `cargo build` |

Always check installed versions first (`godot --version`, `dotnet --version`, `cargo --version`) and match `project.godot` `config_version`, `.csproj` `Godot.NET.Sdk`, or `Cargo.toml` `bevy` minor version to the installed toolchain rather than guessing from memory.

## Godot 4 High-Impact Rules

Read `references/godot4-guide.md` for full scene-builder templates and headless movie capture.

1. **Enable Jolt Physics for 3D:** Set `physics/3d/physics_engine="Jolt Physics"` and a fixed `physics_ticks_per_second` in `project.godot`.
2. **Generate `.tscn` scenes via `extends SceneTree` builders**, never hand-edited text:
   - Set `owner = root` recursively on generated nodes, **never recursing into nodes with a non-empty `scene_file_path`** (recursing into an instantiated GLB bloats `.tscn` to 100 MB+!).
   - Validate pack integrity: count nodes before `pack(root)`, instantiate the `PackedScene`, compare counts, and fail before `ResourceSaver.save()` if any node dropped.
   - Attach scripts (`set_script()`) before setting `@export` properties in GDScript; in C#, `SetScript()` disposes the wrapper so attach scripts last and re-fetch via parent.
3. **Collisions on imported GLBs:** Measure `MeshInstance3D` AABB and attach primitive `BoxShape3D`/`SphereShape3D`/`CapsuleShape3D` colliders — never `create_trimesh_shape()` on high-poly imported meshes.
4. **Silent-failure traps:**
   - Call `SurfaceTool.generate_normals()` on procedural meshes or shadows vanish silently.
   - Wrap `godot` CLI invocations in `timeout` (on macOS a fatal error can hang headless Godot in an undismissable `NSAlert`).
   - Only `screenshots/` should contain `.gdignore`, never `assets/`.
   - Frame-rate-independent damping uses `exp(-rate * delta)`, never `(1 - drag)` per tick.
5. **Security (CRITICAL — Godot 4 `str_to_var` / `ConfigFile` RCE):**
   - Never call `str_to_var()`, `ConfigFile.load()`/`parse()`, or `FileAccess.get_var(true)` / `bytes_to_var_with_objects()` on untrusted save files, mods, or network strings — Godot 4 deserializes `Object(GDScript, ...)` and executes `_init()` immediately during parsing!
   - Always serialize saves and user content with `JSON.stringify()` / `JSON.parse_string()` and explicitly validate every field type and range.

## Bevy High-Impact Rules

Read `references/bevy-guide.md` for manifest profiles and the offscreen capture binary (`src/bin/capture.rs`).

1. Keep every `bevy_*` crate pinned to the exact same Bevy minor version.
2. Add `[profile.dev] opt-level = 1` and `[profile.dev.package."*"] opt-level = 3` so dev builds stay playable.
3. Verify current API shapes in `~/.cargo/registry/src/.../bevy-*` rather than guessing from older releases.
4. Enable `features = ["jpeg"]` on `bevy` if glTF textures use `.jpg` (otherwise textures silently load white).
5. Capture headless Linux builds with a dedicated offscreen binary using `RenderTarget::Image` and `TimeUpdateStrategy::ManualDuration` — never the windowed binary under virtual X.
