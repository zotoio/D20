#!/usr/bin/env python3
"""Thin CLI shim installed next to each upstream venv.

Delegates to upstream when present; otherwise emits actionable errors.
Weights load with safetensors / upstream flags only (no pickle checkpoints).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _emit_error(code: str, **meta: object) -> int:
    print(json.dumps({"ok": False, "error": code, **meta}), file=sys.stderr)
    return 1


def cmd_image_to_3d(ns: argparse.Namespace) -> int:
    tool = Path(__file__).resolve().parent.name
    upstream = Path.home() / ".local/share/ogs-local-gpu/src" / tool
    if not upstream.is_dir():
        return _emit_error("upstream_missing", tool=tool, path=str(upstream))
    # Upstream entrypoints differ by revision; this shim documents the batch runner contract.
    script = upstream / "run.py"
    if not script.is_file():
        script = upstream / "inference.py"
    if not script.is_file():
        return _emit_error(
            "upstream_entry_missing",
            hint="Pin upstream commit and set OGS_UPSTREAM_IMAGE_TO_3D_CMD in tool README",
        )
    import subprocess

    proc = subprocess.run(
        [
            sys.executable,
            str(script),
            "--image",
            ns.image,
            "--output",
            ns.output,
            "--seed",
            str(ns.seed),
        ],
        check=False,
    )
    return proc.returncode


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p3d = sub.add_parser("image-to-3d")
    p3d.add_argument("--image", required=True)
    p3d.add_argument("--output", required=True)
    p3d.add_argument("--seed", type=int, default=0)

    rig = sub.add_parser("rig")
    rig.add_argument("--input", required=True)
    rig.add_argument("--output", required=True)

    motion = sub.add_parser("motion")
    motion.add_argument("--input", required=True)
    motion.add_argument("--output", required=True)
    motion.add_argument("--prompt", default="walk")
    motion.add_argument("--seed", type=int, default=0)

    tts = sub.add_parser("tts")
    tts.add_argument("--text", required=True)
    tts.add_argument("--output", required=True)
    tts.add_argument("--seed", type=int, default=0)

    sfx = sub.add_parser("sfx")
    sfx.add_argument("--prompt", required=True)
    sfx.add_argument("--output", required=True)
    sfx.add_argument("--seed", type=int, default=0)
    sfx.add_argument("--duration", type=float, default=2.0)

    ns = parser.parse_args()
    if ns.cmd == "image-to-3d":
        return cmd_image_to_3d(ns)
    return _emit_error("not_implemented", cmd=ns.cmd)


if __name__ == "__main__":
    raise SystemExit(main())