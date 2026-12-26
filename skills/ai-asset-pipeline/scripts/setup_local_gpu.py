#!/usr/bin/env python3
"""Install pinned local-GPU toolchain + models (dry-run capable)."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

DEFAULT_TOOLS = [
    "comfyui",
    "trellis2",
    "skintokens",
    "kimodo",
    "qwen3_tts",
    "stable_audio_3",
]

TOOL_REPOS: dict[str, str] = {
    "comfyui": "https://github.com/Comfy-Org/ComfyUI.git",
    "trellis2": "https://github.com/microsoft/TRELLIS.2.git",
    "hunyuan3d_21": "https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1.git",
    "skintokens": "https://github.com/VAST-AI-Research/SkinTokens.git",
    "kimodo": "https://github.com/nv-tlabs/kimodo.git",
    "qwen3_tts": "https://github.com/QwenLM/Qwen3-TTS.git",
    "stable_audio_3": "https://github.com/Stability-AI/stable-audio-3.git",
}


def skill_dir() -> Path:
    return Path(__file__).resolve().parents[1]


def d20_root() -> Path:
    return skill_dir().parents[1]


def load_pins() -> dict[str, Any]:
    return json.loads((skill_dir() / "references/upstream-pins.json").read_text(encoding="utf-8"))


def install_root() -> Path:
    raw = os.environ.get("OGS_LOCAL_GPU_ROOT") or "~/.local/share/ogs-local-gpu"
    return Path(os.path.expanduser(raw)).resolve()


def run(cmd: list[str], **kwargs: Any) -> None:
    subprocess.run(cmd, check=True, **kwargs)


def clone_pin(repo: str, dest: Path, commit: str, *, recursive: bool = False) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        args = ["git", "clone", "--depth", "1"]
        if recursive:
            args.append("--recursive")
        args.extend([repo, str(dest)])
        run(args)
    run(["git", "-C", str(dest), "fetch", "--depth", "1", "origin", commit])
    run(["git", "-C", str(dest), "checkout", commit])


def ensure_venv(tool: str, root: Path) -> Path:
    venv = root / "venvs" / tool
    if not venv.exists():
        run([sys.executable, "-m", "venv", str(venv)])
    return venv / "bin" / "python"


def pip_install(py: Path, *args: str) -> None:
    run([str(py), "-m", "pip", "install", "-U", "pip", "wheel"])
    run([str(py), "-m", "pip", "install", *args])


def install_nvidia_deps(py: Path, pins: dict[str, Any]) -> None:
    deps = pins.get("nvidia_deps") or {}
    for name in ("nvdiffrast", "nvdiffrec"):
        meta = deps.get(name) or {}
        repo = meta.get("repo")
        commit = meta.get("commit")
        if repo and commit:
            pip_install(py, f"{repo}@{commit}")


def hf_download(repo_id: str, dest: Path, revision: str | None = None) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, "-m", "huggingface_hub", "cli", "download", repo_id, "--local-dir", str(dest)]
    if revision:
        cmd.extend(["--revision", revision])
    run(cmd)


def install_tool(tool: str, pins: dict[str, Any], root: Path) -> None:
    repo = TOOL_REPOS[tool]
    commit = (pins.get("repos") or {}).get(tool, {}).get("commit", "HEAD")
    dest = root / "src" / tool
    clone_pin(repo, dest, commit, recursive=(tool == "trellis2"))
    py = ensure_venv(tool, root)
    models = pins.get("models") or {}

    if tool == "comfyui":
        pip_install(py, "-r", str(dest / "requirements.txt"))
        ckpt_dir = dest / "models" / "checkpoints"
        ckpt_dir.mkdir(parents=True, exist_ok=True)
    elif tool == "trellis2":
        if (dest / "setup.py").is_file() or (dest / "pyproject.toml").is_file():
            pip_install(py, "-e", str(dest))
        install_nvidia_deps(py, pins)
        m = models.get("trellis2", {})
        if m.get("hf_repo"):
            hf_download(m["hf_repo"], root / "models" / "trellis2", m.get("revision"))
    elif tool == "skintokens":
        pip_install(py, "-r", str(dest / "requirements.txt"))
        run([str(py), str(dest / "download.py"), "--model"], cwd=str(dest))
    elif tool == "kimodo":
        pip_install(py, "-e", str(dest))
    elif tool == "qwen3_tts":
        pip_install(py, "-e", str(dest), "qwen-tts", "soundfile")
        m = models.get("qwen3_tts", {})
        if m.get("hf_repo"):
            hf_download(m["hf_repo"], root / "models" / "qwen3_tts")
    elif tool == "stable_audio_3":
        pip_install(py, "-e", str(dest))
    elif tool == "hunyuan3d_21":
        pip_install(py, "-r", str(dest / "requirements.txt"))
        m = models.get("hunyuan3d_21", {})
        if m.get("hf_repo"):
            hf_download(m["hf_repo"], root / "models" / "hunyuan3d_21")

    entry_dir = root / "tools" / tool
    entry_dir.mkdir(parents=True, exist_ok=True)
    stub = skill_dir() / "install" / "ogs_tool_entry.py"
    (entry_dir / "ogs_entry.py").write_bytes(stub.read_bytes())


def plan_steps(tools: list[str], pins: dict[str, Any], root: Path) -> list[dict[str, Any]]:
    steps = []
    for tool in tools:
        steps.append({"tool": tool, "action": "install", "dest": str(root / "src" / tool)})
        if tool == "trellis2":
            steps.append({"action": "nvidia_deps", "packages": list((pins.get("nvidia_deps") or {}).keys())})
        if tool in pins.get("models", {}):
            steps.append({"tool": tool, "action": "download_models", "models": pins["models"][tool]})
    return steps


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--install", nargs="*", default=DEFAULT_TOOLS)
    parser.add_argument("--with-hunyuan", action="store_true")
    args = parser.parse_args()

    pins = load_pins()
    root = install_root()
    tools = list(args.install)
    if args.with_hunyuan and os.environ.get("OGS_ALLOW_HUNYUAN3D") == "1":
        tools.append("hunyuan3d_21")

    os.environ["OGS_D20_ROOT"] = str(d20_root())
    report = {"install_root": str(root), "tools": tools, "steps": plan_steps(tools, pins, root)}
    if args.dry_run:
        print(json.dumps(report, indent=2))
        return 0

    for tool in tools:
        if tool == "hunyuan3d_21" and os.environ.get("OGS_ALLOW_HUNYUAN3D") != "1":
            continue
        install_tool(tool, pins, root)
    print(json.dumps({"ok": True, "install_root": str(root)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())