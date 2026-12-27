"""Runtime fixes for TRELLIS.2 inside the D20-managed install root (no upstream edits)."""

from __future__ import annotations

import os
import sys
from functools import wraps
from pathlib import Path
from typing import Any

from .paths import hf_home, install_root, model_tree


def trellis2_src_dir(install_root_path: str | Path | None = None) -> Path | None:
    raw = install_root_path or os.environ.get("OGS_LOCAL_GPU_ROOT")
    if not raw:
        return None
    src = Path(raw).expanduser() / "src" / "trellis2"
    return src if src.is_dir() else None


def ensure_trellis2_import_path(install_root_path: str | Path | None = None) -> Path | None:
    """Put the editable/checkout tree on sys.path so ``import trellis2`` works for older installs."""
    src = trellis2_src_dir(install_root_path)
    if src is None:
        return None
    src_s = str(src.resolve())
    if src_s not in sys.path:
        sys.path.insert(0, src_s)
    return src


def hf_hub_local_snapshot(repo_id: str) -> Path | None:
    """Return a local snapshot dir for ``org/name`` when the installer or user already cached weights."""
    root = install_root()
    safe = repo_id.replace("/", "--")
    candidates = [
        model_tree("hf_hub", safe),
        hf_home() / "hub" / f"models--{safe}",
    ]
    # Legacy hub layout (snapshot_download local_dir)
    for cand in candidates:
        if (cand / "config.json").is_file():
            return cand
        snapshots = cand / "snapshots"
        if snapshots.is_dir():
            for child in sorted(snapshots.iterdir()):
                if (child / "config.json").is_file():
                    return child
    return None


def apply_transformers_hf_local_snapshots() -> bool:
    """Route known gated repo ids to on-disk snapshots under the install root."""
    try:
        from transformers import PreTrainedModel
    except ImportError:
        return False
    if getattr(PreTrainedModel, "_ogs_hf_local_snapshots", False):
        return True
    original = PreTrainedModel.from_pretrained.__func__  # type: ignore[attr-defined]

    @classmethod  # type: ignore[misc]
    @wraps(original)
    def from_pretrained(cls: type, pretrained_model_name_or_path: Any, *args: Any, **kwargs: Any) -> Any:
        name = str(pretrained_model_name_or_path)
        if "/" in name and not Path(name).exists():
            local = hf_hub_local_snapshot(name)
            if local is not None:
                os.environ.setdefault("HF_HUB_OFFLINE", "1")
                pretrained_model_name_or_path = str(local)
        return original(cls, pretrained_model_name_or_path, *args, **kwargs)

    PreTrainedModel.from_pretrained = from_pretrained  # type: ignore[method-assign]
    PreTrainedModel._ogs_hf_local_snapshots = True
    return True


def apply_transformers_dinov3_layer_shim() -> bool:
    """Transformers 5.x exposes ViT blocks on ``model.model.layer``; TRELLIS.2 reads ``model.layer``."""
    try:
        from transformers.models.dinov3_vit.modeling_dinov3_vit import DINOv3ViTModel
    except ImportError:
        return False
    if getattr(DINOv3ViTModel, "_ogs_layer_shim", False):
        return True

    @property  # type: ignore[misc]
    def _layer(self):  # noqa: ANN001
        inner = getattr(self, "model", None)
        if inner is None:
            raise AttributeError("layer")
        return inner.layer

    DINOv3ViTModel.layer = _layer  # type: ignore[assignment]

    if not getattr(DINOv3ViTModel, "_ogs_rope_shim", False):

        @property  # type: ignore[misc]
        def _rope_embeddings(self):  # noqa: ANN001
            return self.rotary_emb

        DINOv3ViTModel.rope_embeddings = _rope_embeddings  # type: ignore[assignment]
        DINOv3ViTModel._ogs_rope_shim = True

    DINOv3ViTModel._ogs_layer_shim = True
    return True


def configure_trellis2_sparse_attention() -> str:
    """Pick a sparse attention backend before ``trellis2.modules.sparse`` imports (reads env once)."""
    forced = os.environ.get("SPARSE_ATTN_BACKEND") or os.environ.get("ATTN_BACKEND")
    if forced:
        os.environ.setdefault("SPARSE_ATTN_BACKEND", forced)
        return forced
    try:
        import flash_attn  # noqa: F401

        os.environ.setdefault("SPARSE_ATTN_BACKEND", "flash_attn")
        return "flash_attn"
    except ImportError:
        pass
    try:
        import xformers  # noqa: F401

        os.environ.setdefault("SPARSE_ATTN_BACKEND", "xformers")
        return "xformers"
    except ImportError:
        pass
    os.environ.setdefault("SPARSE_ATTN_BACKEND", "xformers")
    return "xformers"


def prepare_trellis2_runtime() -> None:
    """Call once at process start before importing trellis2 or loading gated HF encoders."""
    apply_transformers_hf_local_snapshots()
    apply_transformers_dinov3_layer_shim()
    configure_trellis2_sparse_attention()