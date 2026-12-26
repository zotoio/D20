"""Headless GLB cleanup: apply scale, decimate toward budget, export Y-up GLB."""

import sys
from pathlib import Path

import bpy


def main() -> None:
    argv = sys.argv
    args = argv[argv.index("--") + 1 :]
    src, dst, scale_s, max_tris_s = args[0], args[1], float(args[2]), int(args[3])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=src)
    for obj in bpy.data.objects:
        if obj.type == "MESH":
            obj.scale = (scale_s, scale_s, scale_s)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    total_faces = sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH" and o.data)
    if total_faces * 2 > max_tris_s and total_faces > 0:
        ratio = max(0.05, min(1.0, (max_tris_s / 2) / total_faces))
        for obj in bpy.data.objects:
            if obj.type != "MESH" or not obj.data:
                continue
            mod = obj.modifiers.new(name="OGS_Decimate", type="DECIMATE")
            mod.ratio = ratio

    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=dst,
        export_format="GLB",
        export_apply=True,
        export_yup=True,
    )


if __name__ == "__main__":
    main()