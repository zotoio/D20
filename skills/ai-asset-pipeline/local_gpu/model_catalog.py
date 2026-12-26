"""Single source for installer → on-disk layout → runtime lookups (tested for consistency)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .upstream.paths import comfy_models_dir, comfyui_dir, install_root, model_tree


def load_pins(skill_dir: Path) -> dict[str, Any]:
    return json.loads((skill_dir / "references" / "upstream-pins.json").read_text(encoding="utf-8"))


def comfy_asset_path(asset: dict[str, Any]) -> Path:
    folder = asset["comfy_folder"]
    name = asset["local_name"]
    return comfy_models_dir(folder) / name


def expected_comfy_assets(pins: dict[str, Any], pack: str) -> list[Path]:
    spec = (pins.get("models") or {}).get(pack) or {}
    return [comfy_asset_path(a) for a in spec.get("assets") or []]


def expected_model_dir(pins: dict[str, Any], key: str) -> Path:
    spec = (pins.get("models") or {}).get(key) or {}
    sub = spec.get("local_subdir")
    if not sub:
        raise KeyError(key)
    return model_tree(*sub.split("/"))


def runtime_lookup_paths(pins: dict[str, Any]) -> dict[str, Path]:
    """Paths the GPU pipeline reads at runtime."""
    root = install_root()
    return {
        "install_root": root,
        "comfyui_main": comfyui_dir() / "main.py",
        "comfyui_output": comfyui_dir() / "output",
        "trellis2_weights": expected_model_dir(pins, "trellis2"),
        "qwen3_tts": expected_model_dir(pins, "qwen3_tts"),
        "stable_audio_sfx": model_tree("stable_audio_3", "small-sfx"),
        "kimodo_checkpoints": model_tree("kimodo"),
    }