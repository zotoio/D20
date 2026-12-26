from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

TOOL_KEYS = (
    "comfyui",
    "trellis2",
    "skintokens",
    "kimodo",
    "qwen3_tts",
    "stable_audio_3",
    "hunyuan3d_21",
)


def _run(cmd: list[str], *, cwd: Path | None = None, env: dict[str, str] | None = None) -> None:
    subprocess.run(cmd, check=True, cwd=str(cwd) if cwd else None, env=env)


def _which_python(version: str) -> str:
    minor = version.strip()
    candidates = [f"python{minor}"]
    if "." in minor:
        candidates.append(f"python{minor.replace('.', '')}")
    candidates.append("python3")
    for candidate in candidates:
        path = shutil.which(candidate)
        if path:
            return path
    raise RuntimeError(f"No Python {version} interpreter found on PATH")


def clone_pin(repo_url: str, dest: Path, commit: str, *, recursive: bool = False) -> str:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        args = ["git", "clone", "--filter=blob:none", "--no-checkout"]
        if recursive:
            args.append("--recursive")
        args.extend([repo_url, str(dest)])
        _run(args)
    _run(["git", "-C", str(dest), "fetch", "origin", commit, "--depth", "1"])
    _run(["git", "-C", str(dest), "checkout", commit])
    if recursive:
        _run(["git", "-C", str(dest), "submodule", "update", "--init", "--recursive", "--depth", "1"])
    full = subprocess.check_output(["git", "-C", str(dest), "rev-parse", "HEAD"], text=True).strip()
    return full


def ensure_venv(tool: str, root: Path, pins: dict[str, Any]) -> Path:
    runtime = (pins.get("runtime_python") or {}).get(tool, "3.11")
    py_bin = _which_python(str(runtime))
    venv = root / "venvs" / tool
    if not venv.exists():
        _run([py_bin, "-m", "venv", str(venv)])
    return venv / "bin" / "python"


def pip(py: Path, *args: str) -> None:
    _run([str(py), "-m", "pip", "install", "-U", "pip", "wheel"])
    if args:
        _run([str(py), "-m", "pip", "install", *args])


def pip_git(py: Path, repo: str, commit: str) -> None:
    url = repo.rstrip(".git")
    pip(py, f"git+{url}@{commit}")


def ensure_hf_bootstrap(root: Path) -> Path:
    venv = root / "venvs" / "_bootstrap"
    py_bin = _which_python("3.11")
    if not venv.exists():
        _run([py_bin, "-m", "venv", str(venv)])
    py = venv / "bin" / "python"
    pip(py, "huggingface_hub[cli]>=0.27.0")
    return py


def _hf_cli(py: Path) -> list[str]:
    cli = py.parent / "huggingface-cli"
    if cli.is_file():
        return [str(cli)]
    return [str(py), "-m", "huggingface_hub.cli.huggingface_cli"]


def hf_download(py: Path, repo_id: str, dest: Path, *, revision: str | None = None) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    cmd = [*_hf_cli(py), "download", repo_id, "--local-dir", str(dest)]
    if revision and revision != "main":
        cmd.extend(["--revision", revision])
    _run(cmd)


def hf_download_file(
    py: Path, repo_id: str, filename: str, dest_file: Path, *, revision: str | None = None
) -> None:
    dest_file.parent.mkdir(parents=True, exist_ok=True)
    cmd = [*_hf_cli(py), "download", repo_id, filename, "--local-dir", str(dest_file.parent)]
    if revision and revision != "main":
        cmd.extend(["--revision", revision])
    _run(cmd)


def trellis_setup_sh(dest: Path, venv_bin: Path, *, skip_cuda_build: bool) -> None:
    if skip_cuda_build:
        return
    activate = f"source {shlex_quote(str(venv_bin / 'activate'))}"
    script = (
        f"set -euo pipefail\n"
        f"{activate}\n"
        f"cd {shlex_quote(str(dest))}\n"
        f"source ./setup.sh --basic --nvdiffrast --nvdiffrec --cumesh --o-voxel --flexgemm\n"
    )
    env = os.environ.copy()
    env["PATH"] = f"{venv_bin.parent}:{env.get('PATH', '')}"
    _run(["bash", "-lc", script], cwd=dest, env=env)


def shlex_quote(s: str) -> str:
    import shlex

    return shlex.quote(s)


def install_comfyui(dest: Path, py: Path, root: Path, pins: dict[str, Any], hf_py: Path) -> None:
    pip(py, "-r", str(dest / "requirements.txt"))
    for key in ("z_image_turbo", "flux2_klein"):
        m = (pins.get("models") or {}).get(key) or {}
        if m.get("hf_repo") and m.get("hf_file"):
            comfy_dest = dest / "models" / "checkpoints" / Path(m["hf_file"]).name
            hf_download_file(hf_py, m["hf_repo"], m["hf_file"], comfy_dest, revision=m.get("revision"))


def install_trellis2(dest: Path, py: Path, root: Path, pins: dict[str, Any], hf_py: Path) -> None:
    skip_cuda = os.environ.get("OGS_INSTALL_SKIP_CUDA_BUILD") == "1"
    if not skip_cuda:
        pip(
            py,
            "torch==2.6.0",
            "torchvision==0.21.0",
            "--index-url",
            "https://download.pytorch.org/whl/cu124",
        )
        trellis_setup_sh(dest, py.parent, skip_cuda_build=False)
    else:
        pip(py, "-r", str(dest / "requirements.txt")) if (dest / "requirements.txt").is_file() else None

    m = (pins.get("models") or {}).get("trellis2") or {}
    if m.get("hf_repo"):
        local = root / "models" / m["local_subdir"]
        hf_download(hf_py, m["hf_repo"], local, revision=m.get("revision"))


def install_tool(tool: str, pins: dict[str, Any], root: Path, hf_py: Path) -> dict[str, Any]:
    meta = (pins.get("repos") or {}).get(tool)
    if not meta or not meta.get("url"):
        raise KeyError(tool)
    dest = root / "src" / tool
    head = clone_pin(meta["url"], dest, meta["commit"], recursive=(tool == "trellis2"))
    py = ensure_venv(tool, root, pins)
    record: dict[str, Any] = {"tool": tool, "head": head, "venv_python": str(py)}

    if tool == "comfyui":
        install_comfyui(dest, py, root, pins, hf_py)
    elif tool == "trellis2":
        install_trellis2(dest, py, root, pins, hf_py)
    elif tool == "skintokens":
        pip(py, "-r", str(dest / "requirements.txt"))
        _run([str(py), str(dest / "download.py"), "--model"], cwd=dest)
    elif tool == "kimodo":
        pip(py, "-e", str(dest))
        km = (pins.get("models") or {}).get("kimodo") or {}
        if km.get("hf_repo"):
            hf_download(hf_py, km["hf_repo"], root / "models" / km["local_subdir"], revision=km.get("revision"))
    elif tool == "qwen3_tts":
        pip(py, "-e", str(dest), "soundfile")
        m = (pins.get("models") or {}).get("qwen3_tts") or {}
        if m.get("hf_repo"):
            hf_download(hf_py, m["hf_repo"], root / "models" / m["local_subdir"], revision=m.get("revision"))
    elif tool == "stable_audio_3":
        pip(py, "-e", str(dest))
        m = (pins.get("models") or {}).get("stable_audio_3_sfx") or {}
        if m.get("hf_repo"):
            hf_download(hf_py, m["hf_repo"], root / "models" / m["local_subdir"], revision=m.get("revision"))
    elif tool == "hunyuan3d_21":
        pip(py, "-r", str(dest / "requirements.txt"))
        m = (pins.get("models") or {}).get("hunyuan3d_21") or {}
        if m.get("hf_repo"):
            hf_download(hf_py, m["hf_repo"], root / "models" / m["local_subdir"], revision=m.get("revision"))

    record["src"] = str(dest)
    return record


def plan_steps(tools: list[str], pins: dict[str, Any], root: Path) -> list[dict[str, Any]]:
    steps: list[dict[str, Any]] = []
    for tool in tools:
        meta = (pins.get("repos") or {}).get(tool) or {}
        steps.append(
            {
                "tool": tool,
                "action": "git_checkout",
                "commit": meta.get("commit"),
                "python": (pins.get("runtime_python") or {}).get(tool),
                "dest": str(root / "src" / tool),
            }
        )
        if tool == "trellis2":
            steps.append({"tool": tool, "action": "source_setup.sh", "flags": ["--basic", "--nvdiffrast", "--nvdiffrec", "--cumesh", "--o-voxel", "--flexgemm"]})
        mkey = "stable_audio_3_sfx" if tool == "stable_audio_3" else tool
        if tool == "kimodo":
            mkey = "kimodo"
        model = (pins.get("models") or {}).get(mkey)
        if model:
            steps.append({"tool": tool, "action": "download_models", "spec": model})
        if tool == "comfyui":
            for ck in ("z_image_turbo", "flux2_klein"):
                steps.append({"tool": tool, "action": "comfy_checkpoint", "spec": pins["models"][ck]})
    return steps


def write_manifest(root: Path, records: list[dict[str, Any]], pins: dict[str, Any]) -> None:
    manifest = {"install_root": str(root), "tools": records, "pins_review_date": pins.get("review_date")}
    (root / "install-manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def install_tools(tools: list[str], pins: dict[str, Any], root: Path) -> dict[str, Any]:
    root.mkdir(parents=True, exist_ok=True)
    hf_py = ensure_hf_bootstrap(root)
    records = []
    for tool in tools:
        if tool == "hunyuan3d_21" and os.environ.get("OGS_ALLOW_HUNYUAN3D") != "1":
            continue
        records.append(install_tool(tool, pins, root, hf_py))
    write_manifest(root, records, pins)
    return {"ok": True, "install_root": str(root), "tools": [r["tool"] for r in records]}


def diagnose(root: Path, pins: dict[str, Any]) -> dict[str, Any]:
    report: dict[str, Any] = {"install_root": str(root), "ok": True, "tools": {}, "models": {}, "issues": []}

    def issue(msg: str) -> None:
        report["issues"].append(msg)
        report["ok"] = False

    manifest_path = root / "install-manifest.json"
    report["manifest_present"] = manifest_path.is_file()

    for tool in TOOL_KEYS:
        if tool == "hunyuan3d_21" and os.environ.get("OGS_ALLOW_HUNYUAN3D") != "1":
            continue
        py = root / "venvs" / tool / "bin" / "python"
        src = root / "src" / tool
        entry = {"venv": py.is_file(), "src": src.is_dir()}
        if src.is_dir():
            try:
                head = subprocess.check_output(["git", "-C", str(src), "rev-parse", "HEAD"], text=True).strip()
                entry["head"] = head
                expected = (pins.get("repos") or {}).get(tool, {}).get("commit")
                if expected and head != expected:
                    issue(f"{tool}: checked out {head} != pinned {expected}")
            except subprocess.CalledProcessError:
                issue(f"{tool}: cannot read git HEAD")
        else:
            issue(f"{tool}: missing src checkout")
        if not py.is_file():
            issue(f"{tool}: missing venv python")
        report["tools"][tool] = entry

    model_checks = {
        "trellis2": root / "models" / "trellis2" / "TRELLIS.2-4B",
        "qwen3_tts": root / "models" / "qwen3_tts" / "Qwen3-TTS-12Hz-0.6B-CustomVoice",
        "stable_audio_3": root / "models" / "stable_audio_3" / "small-sfx",
        "kimodo": root / "models" / "kimodo" / "Kimodo-SOMA-RP-v1.2",
    }
    for name, path in model_checks.items():
        report["models"][name] = {"path": str(path), "present": path.is_dir()}
        if not path.is_dir():
            issue(f"{name}: model dir missing ({path})")

    z_ckpt = root / "src" / "comfyui" / "models" / "checkpoints" / "z_image_turbo_bf16.safetensors"
    report["models"]["comfy_z_image"] = {"path": str(z_ckpt), "present": z_ckpt.is_file()}
    if not z_ckpt.is_file():
        report["issues"].append("comfy: z_image checkpoint missing (optional until concept stage)")

    hf_py = root / "venvs" / "_bootstrap" / "bin" / "python"
    if hf_py.is_file():
        proc = subprocess.run([*_hf_cli(hf_py), "--help"], capture_output=True)
        report["hf_cli"] = proc.returncode == 0
    else:
        report["hf_cli"] = False
        issue("bootstrap venv / huggingface_hub CLI missing")

    return report