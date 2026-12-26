from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

from ..model_catalog import comfy_asset_path, expected_comfy_assets, expected_model_dir
from ..upstream.paths import comfy_models_dir, comfyui_dir, extensions_dir, install_root, model_tree
from .hf import (
    bootstrap_hf_venv,
    download_file,
    hf_cli,
    install_hub_file,
    model_access_report,
    snapshot_download,
)
from .python_runtime import create_venv, resolve_python

TOOL_KEYS = (
    "comfyui",
    "trellis2",
    "skintokens",
    "kimodo",
    "qwen3_tts",
    "stable_audio_3",
    "hunyuan3d_21",
)

UTILS3D_COMMIT = "9a4eb15e4021b67b12c460c7057d642626897ec8"


def _run(cmd: list[str], *, cwd: Path | None = None, env: dict[str, str] | None = None) -> None:
    subprocess.run(cmd, check=True, cwd=str(cwd) if cwd else None, env=env)


def _pip(py: Path, *args: str) -> None:
    _run([str(py), "-m", "pip", "install", "-U", "pip", "wheel"])
    if args:
        _run([str(py), "-m", "pip", "install", *args])


def _pip_git(py: Path, repo: str, commit: str) -> None:
    url = repo.rstrip("/").removesuffix(".git")
    _pip(py, f"git+{url}@{commit}")


def checkout_repo(url: str, dest: Path, commit: str, *, recursive: bool = False) -> str:
    force = os.environ.get("OGS_INSTALL_FORCE") == "1"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.is_dir() and (dest / ".git").is_dir():
        dirty = subprocess.check_output(["git", "-C", str(dest), "status", "--porcelain"], text=True).strip()
        if dirty and not force:
            raise RuntimeError(
                f"Refusing to modify dirty checkout at {dest} (commit local changes or set OGS_INSTALL_FORCE=1)"
            )
        head = subprocess.check_output(["git", "-C", str(dest), "rev-parse", "HEAD"], text=True).strip()
        if head == commit and not force:
            return head
        _run(["git", "-C", str(dest), "fetch", "origin", commit, "--depth", "1"])
        _run(["git", "-C", str(dest), "checkout", commit])
    else:
        if dest.exists():
            raise RuntimeError(f"Cannot clone into existing non-git path {dest}")
        args = ["git", "clone", "--filter=blob:none", "--no-checkout"]
        if recursive:
            args.append("--recursive")
        args.extend([url, str(dest)])
        _run(args)
        _run(["git", "-C", str(dest), "checkout", commit])
    if recursive:
        _run(["git", "-C", str(dest), "submodule", "update", "--init", "--recursive", "--depth", "1"])
    return subprocess.check_output(["git", "-C", str(dest), "rev-parse", "HEAD"], text=True).strip()


def ensure_hf_bootstrap(root: Path, pins: dict[str, Any]) -> Path:
    ver = (pins.get("runtime_python") or {}).get("comfyui", "3.11")
    py_bin = resolve_python(str(ver), root)
    venv = root / "venvs" / "_bootstrap"
    py = create_venv(py_bin, venv)
    pin = (pins.get("hf_client") or {}).get("huggingface_hub", "0.36.2")
    bootstrap_hf_venv(py, hub_pin=f"huggingface_hub=={pin}")
    return py


def _install_comfy_assets(py: Path, pins: dict[str, Any], pack: str) -> None:
    spec = (pins.get("models") or {}).get(pack) or {}
    repo = spec["hf_repo"]
    rev = spec["revision"]
    for asset in spec.get("assets") or []:
        dest_dir = comfy_models_dir(asset["comfy_folder"])
        returned = download_file(py, repo, asset["hf_path"], dest_dir, revision=rev)
        target = dest_dir / asset["local_name"]
        install_hub_file(returned, target)


def install_comfyui(dest: Path, py: Path, pins: dict[str, Any], hf_py: Path) -> None:
    _pip(py, "-r", str(dest / "requirements.txt"))
    for pack in ("z_image_turbo", "flux2_klein"):
        _install_comfy_assets(hf_py, pins, pack)
    for folder in ("input", "output"):
        (dest / folder).mkdir(parents=True, exist_ok=True)


def _system_packages_report() -> list[str]:
    missing = []
    if not shutil.which("ninja"):
        missing.append("ninja (pip install ninja)")
    if not shutil.which("git"):
        missing.append("git")
    try:
        import ctypes.util

        if ctypes.util.find_library("jpeg") is None:
            missing.append("libjpeg-dev (optional; plain pillow used without pillow-simd)")
    except Exception:
        pass
    return missing


def _install_trellis_extensions(py: Path, trellis_src: Path, root: Path, pins: dict[str, Any]) -> None:
    ext_root = extensions_dir()
    ext_root.mkdir(parents=True, exist_ok=True)
    specs = pins.get("trellis_extensions") or {}
    for name, meta in specs.items():
        if meta.get("from_trellis_subdir"):
            src = trellis_src / meta["from_trellis_subdir"]
            dest = ext_root / name.replace("-", "_")
            if dest.exists() and os.environ.get("OGS_INSTALL_FORCE") != "1":
                pass
            else:
                if dest.exists():
                    shutil.rmtree(dest)
                shutil.copytree(src, dest)
            _pip(py, str(dest), "--no-build-isolation")
            continue
        dest = ext_root / name
        checkout_repo(meta["url"], dest, meta["commit"], recursive=True)
        _pip(py, str(dest), "--no-build-isolation")

    for dep_name in ("nvdiffrast", "nvdiffrec"):
        dep = (pins.get("nvidia_deps") or {}).get(dep_name) or {}
        if dep.get("repo") and dep.get("commit"):
            _pip_git(py, dep["repo"], dep["commit"])


def install_trellis2(dest: Path, py: Path, root: Path, pins: dict[str, Any], hf_py: Path) -> list[str]:
    warnings: list[str] = []
    skip = os.environ.get("OGS_INSTALL_SKIP_CUDA_BUILD") == "1"
    warnings.extend(_system_packages_report())
    if skip:
        if (dest / "requirements.txt").is_file():
            _pip(py, "-r", str(dest / "requirements.txt"))
        return warnings

    _pip(
        py,
        "torch==2.6.0",
        "torchvision==0.21.0",
        "--index-url",
        "https://download.pytorch.org/whl/cu124",
    )
    _pip(
        py,
        "imageio",
        "imageio-ffmpeg",
        "tqdm",
        "easydict",
        "opencv-python-headless",
        "ninja",
        "trimesh",
        "transformers",
        "tensorboard",
        "pandas",
        "lpips",
        "zstandard",
        "kornia",
        "timm",
        "gradio==6.0.1",
    )
    _pip_git(py, "https://github.com/EasternJournalist/utils3d.git", UTILS3D_COMMIT)
    try:
        _pip(py, "pillow-simd")
    except subprocess.CalledProcessError:
        _pip(py, "pillow")
        warnings.append("pillow-simd build failed; installed pillow (install libjpeg-dev for simd)")

    try:
        _pip(py, "flash-attn==2.7.3", "--no-build-isolation")
    except subprocess.CalledProcessError:
        warnings.append("flash-attn build failed (optional for TRELLIS on some hosts)")

    _install_trellis_extensions(py, dest, root, pins)

    spec = (pins.get("models") or {}).get("trellis2") or {}
    local = expected_model_dir(pins, "trellis2")
    snapshot_download(hf_py, spec["hf_repo"], local, revision=spec["revision"])
    companion = spec.get("companion") or {}
    if companion.get("hf_repo"):
        for rel in companion.get("hf_paths") or []:
            returned = download_file(hf_py, companion["hf_repo"], rel, local, revision=companion["revision"])
            install_hub_file(returned, local / rel)

    for gated in spec.get("gated_runtime") or []:
        try:
            snapshot_download(
                hf_py,
                gated["hf_repo"],
                model_tree("hf_hub", gated["hf_repo"].replace("/", "--")),
                revision=gated["revision"],
            )
        except subprocess.CalledProcessError:
            warnings.append(
                f"Gated model {gated['hf_repo']}: accept license at {gated.get('accept_url')} and set HF_TOKEN before install"
            )
    return warnings


def install_skintokens(dest: Path, py: Path, pins: dict[str, Any], hf_py: Path) -> None:
    _pip(
        py,
        "torch==2.7.0",
        "torchvision==0.22.0",
        "torchaudio==2.7.0",
        "--index-url",
        "https://download.pytorch.org/whl/cu128",
    )
    _pip(py, "-r", str(dest / "requirements.txt"))
    try:
        _pip(py, "flash-attn", "--no-build-isolation")
    except subprocess.CalledProcessError as err:
        raise RuntimeError("SkinTokens requires flash-attn; build failed") from err
    _run([str(py), str(dest / "download.py"), "--model"], cwd=dest)
    weights = (pins.get("models") or {}).get("skintokens_weights") or {}
    if weights.get("hf_repo"):
        snapshot_download(
            hf_py,
            weights["hf_repo"],
            model_tree("skintokens", "hf_weights"),
            revision=weights["revision"],
        )


def install_kimodo(py: Path, dest: Path, pins: dict[str, Any], hf_py: Path) -> None:
    _pip(py, "-e", str(dest))
    km = (pins.get("models") or {}).get("kimodo") or {}
    snapshot_download(hf_py, km["hf_repo"], expected_model_dir(pins, "kimodo"), revision=km["revision"])


def install_qwen3_tts(py: Path, dest: Path, pins: dict[str, Any], hf_py: Path) -> None:
    _pip(py, "-e", str(dest), "soundfile")
    m = (pins.get("models") or {}).get("qwen3_tts") or {}
    snapshot_download(hf_py, m["hf_repo"], expected_model_dir(pins, "qwen3_tts"), revision=m["revision"])


def install_stable_audio(py: Path, dest: Path, pins: dict[str, Any], hf_py: Path) -> None:
    _pip(py, "-e", str(dest))
    m = (pins.get("models") or {}).get("stable_audio_3_sfx") or {}
    snapshot_download(hf_py, m["hf_repo"], model_tree(*m["local_subdir"].split("/")), revision=m["revision"])


def install_tool(tool: str, pins: dict[str, Any], root: Path, hf_py: Path) -> dict[str, Any]:
    meta = (pins.get("repos") or {}).get(tool)
    if not meta or not meta.get("url"):
        raise KeyError(tool)
    dest = root / "src" / tool
    head = checkout_repo(meta["url"], dest, meta["commit"], recursive=(tool == "trellis2"))
    runtime = (pins.get("runtime_python") or {}).get(tool, "3.11")
    py = create_venv(resolve_python(str(runtime), root), root / "venvs" / tool)
    record: dict[str, Any] = {"tool": tool, "head": head, "venv_python": str(py), "warnings": []}

    if tool == "comfyui":
        install_comfyui(dest, py, pins, hf_py)
    elif tool == "trellis2":
        record["warnings"] = install_trellis2(dest, py, root, pins, hf_py)
    elif tool == "skintokens":
        install_skintokens(dest, py, pins, hf_py)
    elif tool == "kimodo":
        install_kimodo(py, dest, pins, hf_py)
    elif tool == "qwen3_tts":
        install_qwen3_tts(py, dest, pins, hf_py)
    elif tool == "stable_audio_3":
        install_stable_audio(py, dest, pins, hf_py)
    elif tool == "hunyuan3d_21":
        _pip(py, "-r", str(dest / "requirements.txt"))
        m = (pins.get("models") or {}).get("hunyuan3d_21") or {}
        if m.get("hf_repo") and m.get("revision") != "main":
            snapshot_download(
                hf_py, m["hf_repo"], model_tree(*m["local_subdir"].split("/")), revision=m["revision"]
            )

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
            steps.append({"tool": tool, "action": "trellis_rerunnable_install", "extensions_under": str(extensions_dir())})
        mkey = {"stable_audio_3": "stable_audio_3_sfx", "kimodo": "kimodo", "trellis2": "trellis2"}.get(tool, tool)
        if (pins.get("models") or {}).get(mkey):
            steps.append({"tool": tool, "action": "download_models", "spec": pins["models"][mkey]})
        if tool == "comfyui":
            for pack in ("z_image_turbo", "flux2_klein"):
                steps.append({"tool": tool, "action": "comfy_assets", "pack": pack, "files": [str(p) for p in expected_comfy_assets(pins, pack)]})
    return steps


def write_manifest(root: Path, records: list[dict[str, Any]], pins: dict[str, Any]) -> None:
    manifest = {"install_root": str(root), "tools": records, "pins_review_date": pins.get("review_date")}
    (root / "install-manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def install_tools(tools: list[str], pins: dict[str, Any], root: Path) -> dict[str, Any]:
    os.environ.setdefault("OGS_LOCAL_GPU_ROOT", str(root))
    root.mkdir(parents=True, exist_ok=True)
    hf_py = ensure_hf_bootstrap(root, pins)
    records = []
    for tool in tools:
        if tool == "hunyuan3d_21" and os.environ.get("OGS_ALLOW_HUNYUAN3D") != "1":
            continue
        records.append(install_tool(tool, pins, root, hf_py))
    write_manifest(root, records, pins)
    return {"ok": True, "install_root": str(root), "tools": [r["tool"] for r in records]}


def _import_smoke(py: Path, stmt: str) -> tuple[bool, str]:
    proc = subprocess.run([str(py), "-c", stmt], capture_output=True, text=True)
    if proc.returncode == 0:
        return True, ""
    return False, (proc.stderr or proc.stdout)[-500:]


def diagnose(root: Path, pins: dict[str, Any]) -> dict[str, Any]:
    report: dict[str, Any] = {
        "install_root": str(root),
        "expected_install_root": str(install_root()),
        "ok": True,
        "tools": {},
        "models": {},
        "comfy_assets": {},
        "issues": [],
        "warnings": [],
    }

    if Path(report["install_root"]).resolve() != Path(report["expected_install_root"]).resolve():
        report["issues"].append(
            f"install_root mismatch: diagnose path {report['install_root']} != resolved {report['expected_install_root']}"
        )
        report["ok"] = False

    def issue(msg: str) -> None:
        report["issues"].append(msg)
        report["ok"] = False

    hf_py = root / "venvs" / "_bootstrap" / "bin" / "python"
    if hf_py.is_file():
        try:
            subprocess.run([*hf_cli(hf_py), "--help"], capture_output=True, check=True)
            report["hf_cli"] = "hf"
        except (subprocess.CalledProcessError, RuntimeError) as err:
            issue(f"hf CLI missing: {err}")
    else:
        issue("bootstrap venv missing")

    for tool in TOOL_KEYS:
        if tool == "hunyuan3d_21" and os.environ.get("OGS_ALLOW_HUNYUAN3D") != "1":
            continue
        py = root / "venvs" / tool / "bin" / "python"
        src = root / "src" / tool
        entry: dict[str, Any] = {"venv": py.is_file(), "src": src.is_dir()}
        if src.is_dir():
            try:
                head = subprocess.check_output(["git", "-C", str(src), "rev-parse", "HEAD"], text=True).strip()
                entry["head"] = head
                expected = (pins.get("repos") or {}).get(tool, {}).get("commit")
                if expected and head != expected:
                    issue(f"{tool}: HEAD {head} != pin {expected}")
            except subprocess.CalledProcessError:
                issue(f"{tool}: cannot read git HEAD")
        else:
            issue(f"{tool}: missing checkout {src}")
        if not py.is_file():
            issue(f"{tool}: missing venv")
        else:
            needed = (pins.get("runtime_python") or {}).get(tool)
            if needed:
                try:
                    ver = subprocess.check_output(
                        [str(py), "-c", "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"],
                        text=True,
                    ).strip()
                    entry["python"] = ver
                    if ver != needed:
                        issue(f"{tool}: venv uses Python {ver}, pin requires {needed}")
                except subprocess.CalledProcessError:
                    issue(f"{tool}: cannot inspect venv python version")
        report["tools"][tool] = entry

    for pack in ("z_image_turbo", "flux2_klein"):
        paths = expected_comfy_assets(pins, pack)
        report["comfy_assets"][pack] = {str(p): p.is_file() for p in paths}
        for p in paths:
            if not p.is_file():
                issue(f"comfy asset missing: {p}")

    model_keys = {
        "trellis2": expected_model_dir(pins, "trellis2"),
        "qwen3_tts": expected_model_dir(pins, "qwen3_tts"),
        "stable_audio_3_sfx": model_tree("stable_audio_3", "small-sfx"),
        "kimodo": expected_model_dir(pins, "kimodo"),
    }
    for name, path in model_keys.items():
        ok = path.is_dir()
        report["models"][name] = {"path": str(path), "present": ok}
        if not ok:
            issue(f"model dir missing: {path}")

    sa = model_tree("stable_audio_3", "small-sfx")
    for fname in ("model_config.json", "model.safetensors"):
        fpath = sa / fname
        if not fpath.is_file():
            issue(f"stable_audio_3 missing file {fpath}")

    if hf_py.is_file():
        access_specs: list[dict[str, Any]] = []
        for g in (pins.get("models") or {}).get("trellis2", {}).get("gated_runtime") or []:
            access_specs.append(
                {
                    "hf_repo": g["hf_repo"],
                    "revision": g["revision"],
                    "probe_file": g.get("probe_file", "config.json"),
                }
            )
        sa = (pins.get("models") or {}).get("stable_audio_3_sfx") or {}
        if sa.get("hf_repo"):
            access_specs.append(
                {
                    "hf_repo": sa["hf_repo"],
                    "revision": sa["revision"],
                    "probe_file": "model_config.json",
                }
            )
        report["gated_models"] = model_access_report(hf_py, access_specs)
        for row in report["gated_models"]:
            if not row.get("ok"):
                issue(row.get("action") or row.get("error") or f"gated model inaccessible: {row['hf_repo']}")

    if not (comfyui_dir() / "main.py").is_file():
        issue(f"comfyui main.py missing under {comfyui_dir()}")

    tspec = (pins.get("models") or {}).get("trellis2") or {}
    companion = tspec.get("companion") or {}
    trellis_local = expected_model_dir(pins, "trellis2")
    for rel in companion.get("hf_paths") or []:
        fp = trellis_local / rel
        if not fp.is_file():
            issue(f"trellis companion weight missing: {fp}")

    return report


def access_probe_specs(pins: dict[str, Any]) -> list[dict[str, Any]]:
    specs: list[dict[str, Any]] = []
    for g in (pins.get("models") or {}).get("trellis2", {}).get("gated_runtime") or []:
        specs.append(
            {
                "hf_repo": g["hf_repo"],
                "revision": g["revision"],
                "probe_file": g.get("probe_file", "config.json"),
            }
        )
    sa = (pins.get("models") or {}).get("stable_audio_3_sfx") or {}
    if sa.get("hf_repo"):
        specs.append(
            {"hf_repo": sa["hf_repo"], "revision": sa["revision"], "probe_file": "model_config.json"}
        )
    return specs