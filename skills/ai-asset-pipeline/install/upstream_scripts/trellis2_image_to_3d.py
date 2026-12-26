#!/usr/bin/env python3
"""TRELLIS.2 image→GLB (microsoft/TRELLIS.2 example.py contract). Run inside trellis2 venv."""

from __future__ import annotations

import argparse
import os

os.environ.setdefault("OPENCV_IO_ENABLE_OPENEXR", "1")
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import cv2  # noqa: E402
import torch  # noqa: E402
from PIL import Image  # noqa: E402
from trellis2.pipelines import Trellis2ImageTo3DPipeline  # noqa: E402
import o_voxel  # noqa: E402


def _resolve_model(arg: str | None) -> str:
    if arg and arg not in ("microsoft/TRELLIS.2-4B", "auto"):
        p = os.path.expanduser(arg)
        if os.path.isdir(p):
            return p
    env = os.environ.get("OGS_TRELLIS2_MODEL")
    if env and os.path.isdir(os.path.expanduser(env)):
        return os.path.expanduser(env)
    root = os.environ.get("OGS_LOCAL_GPU_ROOT")
    if root:
        local = os.path.join(root, "models", "trellis2", "TRELLIS.2-4B")
        if os.path.isdir(local):
            return local
    return env or "microsoft/TRELLIS.2-4B"


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--image", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--model", default="auto")
    p.add_argument("--texture-size", type=int, default=int(os.environ.get("OGS_TEXTURE_MAX_PX", "1024")))
    p.add_argument("--decimation", type=int, default=int(os.environ.get("OGS_TRELLIS2_DECIMATION", "100000")))
    args = p.parse_args()

    torch.manual_seed(args.seed)
    model_id = _resolve_model(args.model)
    pipeline = Trellis2ImageTo3DPipeline.from_pretrained(model_id)
    pipeline.cuda()
    image = Image.open(args.image).convert("RGB")
    mesh = pipeline.run(image)[0]
    mesh.simplify(16777216)

    glb = o_voxel.postprocess.to_glb(
        vertices=mesh.vertices,
        faces=mesh.faces,
        attr_volume=mesh.attrs,
        coords=mesh.coords,
        attr_layout=mesh.layout,
        voxel_size=mesh.voxel_size,
        aabb=[[-0.5, -0.5, -0.5], [0.5, 0.5, 0.5]],
        decimation_target=args.decimation,
        texture_size=args.texture_size,
        remesh=True,
        remesh_band=1,
        remesh_project=0,
        verbose=True,
    )
    glb.export(args.output, extension_webp=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())