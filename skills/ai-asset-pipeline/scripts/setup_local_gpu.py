#!/usr/bin/env python3
"""Dry-run-capable installer for zoto / RTX 4090 local-GPU toolchain.

Never curls to shell. Clones pinned commits into isolated venvs under
~/.local/share/ogs-local-gpu (override with OGS_LOCAL_GPU_ROOT).

  python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --dry-run
  python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --install comfyui trellis2
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


TOOL_REPOS: dict[str, str] = {
    "comfyui": "https://github.com/Comfy-Org/ComfyUI.git",
    "trellis2": "https://github.com/microsoft/TRELLIS.2.git",
    "hunyuan3d_21": "https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1.git",
    "skintokens": "https://github.com/VAST-AI-Research/SkinTokens.git",
    "kimodo": "https://github.com/nv-tlabs/kimodo.git",
    "qwen3_tts": "https://github.com/QwenLM/Qwen3-TTS.git",
    "stable_audio_3": "https://github.com/Stability-AI/stable-audio-3.git",
}


def load_pins(skill_dir: Path) -> dict[str, Any]:
    return json.loads((skill_dir / "references/upstream-pins.json").read_text(encoding="utf-8"))


def install_root() -> Path:
    raw = os.environ.get("OGS_LOCAL_GPU_ROOT") or "~/.local/share/ogs-local-gpu"
    return Path(os.path.expanduser(raw)).resolve()


def plan_steps(tools: list[str], pins: dict[str, Any], root: Path) -> list[dict[str, Any]]:
    steps: list[dict[str, Any]] = []
    for tool in tools:
        repo = TOOL_REPOS.get(tool)
        if not repo:
            steps.append({"tool": tool, "action": "skip", "reason": "unknown_tool"})
            continue
        commit = (pins.get("repos") or {}).get(tool, {}).get("commit", "HEAD")
        dest = root / "src" / tool
        venv = root / "venvs" / tool
        steps.append(
            {
                "tool": tool,
                "action": "git_clone_pin",
                "repo": repo,
                "commit": commit,
                "dest": str(dest),
                "venv": str(venv),
                "loopback_note": "ComfyUI must bind 127.0.0.1 only",
            }
        )
        if tool == "hunyuan3d_21":
            steps[-1]["requires_opt_in"] = True
        steps.append(
            {
                "tool": tool,
                "action": "install_ogs_entry_wrapper",
                "entry": str(root / "tools" / tool / "ogs_entry.py"),
            }
        )
    return steps


def run_install(step: dict[str, Any]) -> None:
    if step["action"] == "git_clone_pin":
        dest = Path(step["dest"])
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            subprocess.run(["git", "clone", step["repo"], str(dest)], check=True)
        subprocess.run(["git", "-C", str(dest), "fetch", "--depth", "1", "origin", step["commit"]], check=False)
        subprocess.run(["git", "-C", str(dest), "checkout", step["commit"]], check=True)
        venv = Path(step["venv"])
        if not venv.exists():
            subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True)
        req = dest / "requirements.txt"
        if req.is_file():
            py = venv / "bin" / "python"
            subprocess.run([str(py), "-m", "pip", "install", "-U", "pip", "wheel"], check=True)
            subprocess.run([str(py), "-m", "pip", "install", "-r", str(req)], check=True)
    elif step["action"] == "install_ogs_entry_wrapper":
        entry = Path(step["entry"])
        entry.parent.mkdir(parents=True, exist_ok=True)
        stub = Path(__file__).resolve().parents[1] / "install" / "ogs_tool_entry.py"
        entry.write_bytes(stub.read_bytes())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--install", nargs="*", default=list(TOOL_REPOS.keys()))
    args = parser.parse_args()

    skill_dir = Path(__file__).resolve().parents[1]
    pins = load_pins(skill_dir)
    root = install_root()
    steps = plan_steps(args.install, pins, root)
    report = {"install_root": str(root), "pins_review_date": pins.get("review_date"), "steps": steps}

    if args.dry_run:
        print(json.dumps(report, indent=2))
        return 0

    for step in steps:
        if step.get("requires_opt_in") and os.environ.get("OGS_ALLOW_HUNYUAN3D") != "1":
            continue
        run_install(step)
    print(json.dumps({"ok": True, "install_root": str(root)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())