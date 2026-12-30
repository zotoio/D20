---
generated: 2026-12-30 01:00
sourceChecksum: "1747805461"
cruxLevel: 40
beforeTokens: 652
afterTokens: 599
reducedBy: 8%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Godot 4 Scene Builders, Jolt Physics & Capture Guide

```crux
⟦CRUX:godot4-guide.md
Ρ{Godot 4 scene builders, Jolt physics, capture, safe save loader}

Λ.builder{
  build leaf scenes first, parent scenes after
  use load() (¬preload() on unbuilt scenes)
  extends SceneTree

  set_owner_recursive(node, root):
    ∀child: child.owner=root
    if child.scene_file_path.is_empty(): recurse

  count_nodes(node)→int:
    total=1; ∀child total += count_nodes(child); return total

  pack_and_save(root, path):
    set_owner_recursive(root, root)
    expected=count_nodes(root)
    packed=PackedScene.new()
    packed.pack(root) != OK → push_error("pack failed"); quit(1); return
    test=packed.instantiate(); got=count_nodes(test); test.free()
    got < expected →
      push_error("nodes dropped during pack: expected %d got %d" % [expected, got])
      quit(1); return
    ResourceSaver.save(packed, path); quit(0)

  builder nodes outside scene tree:
    set local Transform3D / Transform3D.looking_at()
    ¬global_position ¬look_at()
}

Γ.movie{
  prefer hardware Vulkan (or Metal on macOS)
  headless Linux wrap w/ xvfb-run:
    timeout 120 godot --headless --import
    xvfb-run -a -s '-screen 0 1920x1080x24' \
      timeout 180 godot --write-movie screenshots/result/frame.png \
      --fixed-fps 30 --quit-after 450 --script test/capture.gd
    ffmpeg -y -framerate 30 -pattern_type glob -i 'screenshots/result/frame*.png' \
      -c:v libx264 -pix_fmt yuv420p -movflags +faststart screenshots/result/video.mp4
  pre-position cameras in _initialize() (first frame renders before _process())
  drive scripted inputs ¬live keyboard state
  check stderr/stdout for SCRIPT ERROR
    (Godot exits 0 even after a runtime script error)
}

Λ.save{
  ⊛ no str_to_var / ConfigFile
  load_save_json(path)→Dictionary:
    ¬FileAccess.file_exists(path) → {}
    raw=FileAccess.get_file_as_string(path)
    parsed=JSON.parse_string(raw)
    typeof(parsed) != TYPE_DICTIONARY → {}
    data: Dictionary = parsed
    return {
      "version": int(data.get("version", 1)),
      "score": clampi(int(data.get("score", 0)), 0, 999_999_999),
      "level": clampi(int(data.get("level", 1)), 1, 100),
    }
}
⟧
```
