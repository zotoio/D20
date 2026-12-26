from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


def resolve_python(version: str, install_root: Path) -> str:
    """Return a Python interpreter for the given X.Y version (no silent fallback to wrong runtime)."""
    ver = version.strip()
    candidates = [f"python{ver}"]
    if "." in ver:
        candidates.append(f"python{ver.replace('.', '')}")

    for name in candidates:
        path = shutil.which(name)
        if path and _matches_minor(path, ver):
            return path

    uv = shutil.which("uv")
    if uv:
        try:
            subprocess.run([uv, "python", "install", ver], check=True, capture_output=True)
        except subprocess.CalledProcessError:
            pass
        found = subprocess.check_output([uv, "python", "find", ver], text=True).strip()
        if found and Path(found).is_file():
            return found

    raise RuntimeError(
        f"Python {ver} is required for this toolchain. Install python{ver} on PATH, or install https://github.com/astral-sh/uv and re-run setup."
    )


def _matches_minor(py_bin: str, want: str) -> bool:
    try:
        out = subprocess.check_output([py_bin, "-c", "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"], text=True).strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False
    return out == want or out.startswith(want + ".")


def create_venv(python_bin: str, venv_path: Path) -> Path:
    py_out = venv_path / "bin" / "python"
    if venv_path.is_dir() and py_out.is_file():
        if not _venv_python_matches(venv_path, python_bin):
            raise RuntimeError(
                f"Existing venv at {venv_path} uses a different Python; remove it or set OGS_INSTALL_FORCE=1"
            )
        return py_out
    venv_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([python_bin, "-m", "venv", str(venv_path)], check=True)
    return py_out


def _venv_python_matches(venv: Path, want_bin: str) -> bool:
    try:
        cur = subprocess.check_output([str(venv / "bin" / "python"), "-c", "import sys; print(sys.executable)"], text=True).strip()
        want = subprocess.check_output([want_bin, "-c", "import sys; print(sys.executable)"], text=True).strip()
        return cur == want
    except subprocess.CalledProcessError:
        return False