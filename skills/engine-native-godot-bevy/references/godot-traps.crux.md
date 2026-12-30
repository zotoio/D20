---
generated: 2026-12-30 01:00
sourceChecksum: "511801224"
cruxLevel: 40
beforeTokens: 550
afterTokens: 536
reducedBy: 3%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Godot 4 Serialization, Physics and Security Traps

```crux
⟦CRUX:godot-traps.md
Ρ{Godot 4 serialization, physics, security traps}

R.physics{
  1. enable Jolt Physics for 3D:
     physics/3d/physics_engine="Jolt Physics"
     + fixed physics_ticks_per_second in project.godot
  2. collisions on imported GLBs: measure MeshInstance3D AABB
     attach primitive BoxShape3D/SphereShape3D/CapsuleShape3D
     ⊛ never create_trimesh_shape() on high-poly imported meshes
}

R.scene{
  generate .tscn via extends SceneTree builders, never hand-edited text
    (template in [godot4-guide.crux.md](godot4-guide.crux.md))
  set owner = root recursively on generated nodes
    ⊛ never recurse into nodes w/ non-empty scene_file_path
      (recursing into instantiated GLB bloats .tscn to 100 MB+)
  validate pack: count nodes before pack(root)
    instantiate PackedScene, compare counts
    fail before ResourceSaver.save() if any node dropped
  attach scripts (set_script()) before setting @export props in GDScript
    C#: SetScript() disposes the wrapper → attach scripts last + re-fetch via parent
}

P.silent{
  SurfaceTool.generate_normals() on procedural meshes or shadows vanish silently
  wrap godot CLI in timeout
    (macOS fatal error can hang headless Godot in undismissable NSAlert)
  only screenshots/ should contain .gdignore, never assets/
  frame-rate-independent damping: exp(-rate * delta), never (1 - drag) per tick
}

⊛P.deser{
  CRITICAL str_to_var / ConfigFile RCE
  never call str_to_var(), ConfigFile.load()/parse(),
    FileAccess.get_var(true) / bytes_to_var_with_objects()
    on untrusted save files, mods, or network strings
  Godot 4 deserializes Object(GDScript, ...) and executes _init() immediately
    during parsing
  always serialize saves + user content w/ JSON.stringify() / JSON.parse_string()
    + explicitly validate every field type and range
  safe loader in [godot4-guide.crux.md](godot4-guide.crux.md)
}
⟧
```
