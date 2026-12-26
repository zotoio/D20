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
    argv.extend(["-P", str(script), "--", *script_args])
    return argv


def spawn_blender_visible(
    blender_bin: str, argv: list[str], *, user_scripts_dir: Path | None = None
) -> subprocess.Popen[str]:
    env = os.environ.copy()
    if user_scripts_dir is not None:
        env["BLENDER_USER_SCRIPTS"] = str(user_scripts_dir)
    # Linux: avoid raising window focus when Andrew is watching on zoto.
    if shutil.which("wmctrl"):
        env.setdefault("OGS_BLENDER_NO_FOCUS", "1")
    return subprocess.Popen(argv, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def write_blender_startup_no_splash(user_config_dir: Path) -> None:
    """Ensure show_splash = False in config/userpref.blend companion startup script."""
    startup = user_config_dir / "scripts" / "startup"
    startup.mkdir(parents=True, exist_ok=True)
    py = startup / "ogs_disable_splash.py"
    if py.exists():
        return
    py.write_text(
        """import bpy
try:
    bpy.context.preferences.view.show_splash = False
except Exception:
    pass
""",
        encoding="utf-8",
    )