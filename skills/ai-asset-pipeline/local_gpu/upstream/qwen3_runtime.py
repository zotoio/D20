"""Runtime fixes for Qwen3-TTS on D20 pinned transformers/accelerate stacks."""

from __future__ import annotations


def apply_qwen3_transformers_rope_shim() -> bool:
    """Transformers 5.x removed the ``default`` RoPE init; Qwen3-TTS still requests it."""
    try:
        from transformers.modeling_rope_utils import ROPE_INIT_FUNCTIONS
    except ImportError:
        return False
    if "default" in ROPE_INIT_FUNCTIONS:
        return True
    linear = ROPE_INIT_FUNCTIONS.get("linear")
    if linear is None:
        return False
    ROPE_INIT_FUNCTIONS["default"] = linear
    return True


def prepare_qwen3_runtime() -> None:
    """Call before importing Qwen3 model classes or ``Qwen3TTSModel.from_pretrained``."""
    apply_qwen3_transformers_rope_shim()