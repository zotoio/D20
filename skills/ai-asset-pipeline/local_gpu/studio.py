"""zoto studio host: visible Blender/terminals without focus stealing."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path
from typing import Sequence


def find_blender(explicit: str | None) -> str | None:
    if explicit and Path(explicit).is_file():
        return explicit
    return shutil.which("blender")


def blender_argv(
    blender_bin: str,
    *,
    headless: bool,
    script: Path,
    script_args: Sequence[str],
    factory_startup: bool = True,
) -> list[str]:
    argv = [blender_bin]
    if headless:
        argv.append("-b")
        if factory_startup:
            argv.append("--factory-startup")
    # GUI mode intentionally omits --factory-startup so BLENDER_USER_SCRIPTS startup runs (no splash).
    argv.extend(["-P", str(script), "--", *script_args])
    return argv


def blender_env_for_studio(
    base: dict[str, str] | None = None, *, user_scripts_dir: Path | None = None
) -> dict[str, str]:
    env = os.environ.copy() if base is None else dict(base)
    if user_scripts_dir is not None:
        env["BLENDER_USER_SCRIPTS"] = str(user_scripts_dir)
    return env


def spawn_blender_visible(
    blender_bin: str, argv: list[str], *, user_scripts_dir: Path | None = None
) -> subprocess.Popen[str]:
    env = blender_env_for_studio(user_scripts_dir=user_scripts_dir)
    # Linux: avoid raising window focus when Andrew is watching on zoto.
    if shutil.which("wmctrl"):
        env.setdefault("OGS_BLENDER_NO_FOCUS", "1")
    return subprocess.Popen(argv, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def blender_user_scripts_dir(install_root: Path) -> Path:
    return install_root / "blender_user_scripts"


def write_blender_startup_no_splash(user_config_dir: Path) -> None:
    """Studio hosts: no splash, and avoid Cycles OneAPI/Level Zero crashes when the UI enumerates devices."""
    startup = user_config_dir / "scripts" / "startup"
    startup.mkdir(parents=True, exist_ok=True)
    py = startup / "ogs_studio_startup.py"
    desired = """import bpy


def _ogs_disable_splash():
    try:
        bpy.context.preferences.view.show_splash = False
    except Exception:
        pass


def _ogs_cycles_safe_devices():
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
    except Exception:
        return
    try:
        prefs.compute_device_type = "CUDA"
        prefs.refresh_devices()
    except Exception:
        try:
            prefs.compute_device_type = "NONE"
        except Exception:
            pass


_ogs_disable_splash()
_ogs_cycles_safe_devices()
"""
    if py.is_file() and py.read_text(encoding="utf-8") == desired:
        return
    py.write_text(desired, encoding="utf-8")