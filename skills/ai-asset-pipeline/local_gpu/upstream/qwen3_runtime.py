"""Runtime fixes for Qwen3-TTS on D20 pinned transformers/accelerate stacks."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    import torch
    from transformers import PretrainedConfig


def _compute_default_rope_parameters(
    config: Optional["PretrainedConfig"] = None,
    device: Optional["torch.device"] = None,
    seq_len: Optional[int] = None,
    **kwargs: Any,
) -> tuple["torch.Tensor", float]:
    """
    Transformers 5.x dropped ``default`` RoPE for Qwen talker configs.

    Accepts either top-level ``rope_theta`` (Qwen) or ``rope_parameters`` /
    ``rope_scaling`` dicts (Mimi-style) so a global registration cannot break
    speech-tokenizer weight init.
    """
    import torch

    assert config is not None
    base = getattr(config, "rope_theta", None)
    if base is None:
        params = getattr(config, "rope_parameters", None) or getattr(config, "rope_scaling", None) or {}
        if isinstance(params, dict):
            base = params.get("rope_theta")
    if base is None:
        raise AttributeError(
            f"{type(config).__name__} has no rope_theta (checked rope_parameters/rope_scaling)"
        )

    partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)
    head_dim = getattr(config, "head_dim", None)
    if head_dim is None:
        head_dim = config.hidden_size // config.num_attention_heads
    dim = int(head_dim * partial_rotary_factor)
    attention_factor = 1.0
    inv_freq = 1.0 / (
        base ** (torch.arange(0, dim, 2, dtype=torch.int64).to(device=device, dtype=torch.float) / dim)
    )
    return inv_freq, attention_factor


def apply_qwen3_transformers_rope_shim() -> bool:
    """Register ``default`` RoPE init removed from transformers 5.27.x (Mimi-safe)."""
    try:
        from transformers.modeling_rope_utils import ROPE_INIT_FUNCTIONS
    except ImportError:
        return False
    ROPE_INIT_FUNCTIONS["default"] = _compute_default_rope_parameters
    return True


def prepare_qwen3_runtime() -> None:
    """Call before importing Qwen3 model classes or ``Qwen3TTSModel.from_pretrained``."""
    apply_qwen3_transformers_rope_shim()
    try:
        from .trellis2_runtime import apply_transformers_hf_local_snapshots

        apply_transformers_hf_local_snapshots()
    except ImportError:
        pass
