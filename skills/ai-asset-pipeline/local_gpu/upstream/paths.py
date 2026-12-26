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