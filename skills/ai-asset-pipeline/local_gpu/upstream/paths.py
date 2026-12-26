from __future__ import annotations

import os
from pathlib import Path


def install_root() -> Path:
    raw = os.environ.get("OGS_LOCAL_GPU_ROOT") or "~/.local/share/ogs-local-gpu"
    return Path(os.path.expanduser(raw)).resolve()


def src_dir(tool: str) -> Path:
    return install_root() / "src" / tool


def venv_python(tool: str) -> Path:
    return install_root() / "venvs" / tool / "bin" / "python"


def models_dir() -> Path:
    return install_root() / "models"


def model_tree(*parts: str) -> Path:
    return models_dir().joinpath(*parts)


def local_trellis2_model() -> Path | None:
    p = model_tree("trellis2", "TRELLIS.2-4B")
    return p if p.is_dir() else None


def local_qwen3_tts_model() -> Path | None:
    p = model_tree("qwen3_tts", "Qwen3-TTS-12Hz-0.6B-CustomVoice")
    return p if p.is_dir() else None


def local_stable_audio_model() -> Path | None:
    p = model_tree("stable_audio_3", "small-sfx")
    return p if p.is_dir() else None


def local_kimodo_model() -> Path | None:
    p = model_tree("kimodo", "Kimodo-SOMA-RP-v1.2")
    return p if p.is_dir() else None