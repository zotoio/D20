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


def resolve_hf_hub_id(pretrained_model_name_or_path: Any) -> Any:
    """Map a gated Hub repo id to an on-disk snapshot when one exists under the install root."""
    name = str(pretrained_model_name_or_path)
    if "/" in name and not Path(name).exists():
        local = hf_hub_local_snapshot(name)
        if local is not None:
            os.environ.setdefault("HF_HUB_OFFLINE", "1")
            return str(local)
    return pretrained_model_name_or_path


def _patch_class_from_pretrained(cls: type, *, marker: str) -> bool:
    if getattr(cls, marker, False):
        return False
    original = cls.from_pretrained.__func__  # type: ignore[attr-defined]

    @classmethod  # type: ignore[misc]
    @wraps(original)
    def from_pretrained(klass: type, pretrained_model_name_or_path: Any, *args: Any, **kwargs: Any) -> Any:
        pretrained_model_name_or_path = resolve_hf_hub_id(pretrained_model_name_or_path)
        return original(klass, pretrained_model_name_or_path, *args, **kwargs)

    cls.from_pretrained = from_pretrained  # type: ignore[method-assign]
    setattr(cls, marker, True)
    return True


def _patch_transformers_auto_modules() -> None:
    """AutoModel* and AutoConfig load configs before weights; patch every Auto* ``from_pretrained``."""
    try:
        import transformers.models.auto as auto_pkg
    except ImportError:
        return
    marker_attr = "_ogs_hf_local_from_pretrained"
    for mod_name in ("configuration_auto", "modeling_auto", "tokenization_auto", "processing_auto"):
        mod = getattr(auto_pkg, mod_name, None)
        if mod is None:
            continue
        for name in dir(mod):
            if not name.startswith("Auto"):
                continue
            obj = getattr(mod, name, None)
            if not isinstance(obj, type) or not hasattr(obj, "from_pretrained"):
                continue
            _patch_class_from_pretrained(obj, marker=marker_attr)


def apply_transformers_hf_local_snapshots() -> bool:
    """Route known gated Hub repo ids to on-disk snapshots (config + weight load paths)."""
    patched = False
    try:
        from transformers.configuration_utils import PretrainedConfig
    except ImportError:
        PretrainedConfig = None  # type: ignore[misc, assignment]
    if PretrainedConfig is not None and _patch_class_from_pretrained(
        PretrainedConfig, marker="_ogs_hf_local_snapshots"
    ):
        patched = True
    try:
        import torch  # noqa: F401
        from transformers import PreTrainedModel
    except ImportError:
        PreTrainedModel = None  # type: ignore[misc, assignment]
    if PreTrainedModel is not None and _patch_class_from_pretrained(
        PreTrainedModel, marker="_ogs_hf_local_snapshots"
    ):
        patched = True
        _patch_transformers_auto_modules()
    return patched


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


def _flash_attn_importable() -> bool:
    try:
        import flash_attn  # noqa: F401

        return True
    except ImportError:
        return False


def _xformers_importable() -> bool:
    try:
        import xformers  # noqa: F401

        return True
    except ImportError:
        return False


def configure_trellis2_attention_backends() -> dict[str, str]:
    """
    Set dense (``ATTN_BACKEND``) and sparse (``SPARSE_ATTN_BACKEND``) before trellis2 config modules import.

    Dense attention defaults to PyTorch SDPA when flash-attn is absent. Sparse attention uses xformers
    without coupling the two backends via a single ``ATTN_BACKEND`` override.
    """
    dense = os.environ.get("ATTN_BACKEND")
    sparse = os.environ.get("SPARSE_ATTN_BACKEND")

    if not dense:
        if _flash_attn_importable():
            dense_default = "flash_attn"
        else:
            dense_default = os.environ.get("OGS_TRELLIS2_DENSE_ATTN", "sdpa")
        os.environ.setdefault("ATTN_BACKEND", dense_default)
        dense = os.environ["ATTN_BACKEND"]

    if not sparse:
        if _flash_attn_importable():
            sparse_default = "flash_attn"
        elif _xformers_importable():
            sparse_default = "xformers"
        else:
            sparse_default = "xformers"
        os.environ.setdefault("SPARSE_ATTN_BACKEND", sparse_default)
        sparse = os.environ["SPARSE_ATTN_BACKEND"]

    return {"dense": dense, "sparse": sparse}


def prepare_trellis2_runtime() -> None:
    """Call once at process start before importing trellis2 or loading gated HF encoders."""
    configure_trellis2_attention_backends()
    apply_transformers_hf_local_snapshots()
    apply_transformers_dinov3_layer_shim()