from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any

# Pin hub client; modern releases expose the `hf` console script (not huggingface-cli).
HF_HUB_PIN = "huggingface_hub==0.36.2"


def bootstrap_hf_venv(venv_python: Path, hub_pin: str | None = None) -> None:
    pin = hub_pin or HF_HUB_PIN
    subprocess.run([str(venv_python), "-m", "pip", "install", "-U", "pip", "wheel"], check=True)
    subprocess.run([str(venv_python), "-m", "pip", "install", f"huggingface_hub=={pin.split('==')[-1]}"], check=True)


def hf_cli(py: Path) -> list[str]:
    cli = py.parent / "hf"
    if cli.is_file():
        return [str(cli)]
    raise RuntimeError("hf CLI missing from bootstrap venv (re-run installer bootstrap step)")


def snapshot_download(py: Path, repo_id: str, dest: Path, *, revision: str) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    code = f"""
from huggingface_hub import snapshot_download
snapshot_download(
    repo_id={repo_id!r},
    revision={revision!r},
    local_dir={str(dest)!r},
    local_dir_use_symlinks=False,
)
"""
    subprocess.run([str(py), "-c", code], check=True, env=_hf_env())


def download_file(py: Path, repo_id: str, filename: str, dest_dir: Path, *, revision: str) -> Path:
    dest_dir.mkdir(parents=True, exist_ok=True)
    code = f"""
from huggingface_hub import hf_hub_download
path = hf_hub_download(
    repo_id={repo_id!r},
    filename={filename!r},
    revision={revision!r},
    local_dir={str(dest_dir)!r},
    local_dir_use_symlinks=False,
)
print(path)
"""
    out = subprocess.check_output([str(py), "-c", code], env=_hf_env(), text=True).strip()
    return Path(out)


def _hf_env() -> dict[str, str]:
    env = os.environ.copy()
    root = env.get("OGS_LOCAL_GPU_ROOT")
    if root:
        hf_home = str(Path(root).expanduser().resolve() / "models" / "hf_home")
        env["HF_HOME"] = hf_home
        env.setdefault("HUGGINGFACE_HUB_CACHE", hf_home)
    return env


def model_access_report(py: Path, specs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return per-model access status (gated models need user acceptance on huggingface.co)."""
    code = f"""
import json
from huggingface_hub import HfApi
from huggingface_hub.utils import GatedRepoError, RepositoryNotFoundError

api = HfApi()
specs = json.loads({json.dumps(specs)!r})
out = []
for s in specs:
    repo = s["hf_repo"]
    rev = s.get("revision") or "main"
    row = {{"hf_repo": repo, "revision": rev, "ok": False, "gated": None, "action": None, "error": None}}
    try:
        info = api.model_info(repo, revision=rev)
        row["ok"] = True
        row["gated"] = bool(getattr(info, "gated", False))
        if row["gated"]:
            row["action"] = f"Visit https://huggingface.co/{{repo}} and accept the model license, then re-run install with HF_TOKEN set."
    except GatedRepoError:
        row["gated"] = True
        row["action"] = f"Gated: accept license at https://huggingface.co/{{repo}} then export HF_TOKEN and re-run."
        row["error"] = "GatedRepoError"
    except RepositoryNotFoundError as e:
        row["error"] = str(e)
    except Exception as e:
        row["error"] = f"{{type(e).__name__}}: {{e}}"
    out.append(row)
print(json.dumps(out))
"""
    raw = subprocess.check_output([str(py), "-c", code], env=_hf_env(), text=True)
    return json.loads(raw)