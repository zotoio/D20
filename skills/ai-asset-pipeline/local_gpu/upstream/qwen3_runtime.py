"""Runtime fixes for Qwen3-TTS on D20 pinned transformers/accelerate stacks."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    import torch
    from transformers import PretrainedConfig

_QWEN3_MIMI_ENCODER_MAPPING_REGISTERED = False
_QWEN3_ENCODER_DECODER_NULL_APPLIED = False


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


def qwen3_tf4_mimi_encoder_key_mapping() -> list[Any]:
    """
    TF4 flat Mimi encoder keys → transformers 5.27 ``MimiEncoderModel`` nesting.

    Checkpoint (relative to ``Qwen3TTSTokenizerV2Encoder`` / ``MimiModel``)::

        encoder_transformer.*  → encoder.encoder_transformer.*
        encoder.layers*        → encoder.encoder_seanet.layers*
        downsample.*           → encoder.downsample.*

    Use ``encoder.layers`` (not ``encoder.``) so renames do not chain
    ``encoder_transformer`` into ``encoder_seanet``.
    """
    from transformers.conversion_mapping import WeightRenaming

    return [
        WeightRenaming(r"^encoder_transformer\.", "encoder.encoder_transformer."),
        WeightRenaming(r"^encoder\.layers", "encoder.encoder_seanet.layers"),
        WeightRenaming(r"^downsample\.", "encoder.downsample."),
    ]


def register_qwen3_mimi_encoder_weight_mapping() -> bool:
    """Register TF4→TF5 encoder key renames for ``Qwen3TTSTokenizerV2Encoder`` loads."""
    global _QWEN3_MIMI_ENCODER_MAPPING_REGISTERED
    if _QWEN3_MIMI_ENCODER_MAPPING_REGISTERED:
        return True
    try:
        from transformers.conversion_mapping import register_checkpoint_conversion_mapping
    except ImportError:
        return False
    register_checkpoint_conversion_mapping(
        "Qwen3TTSTokenizerV2Encoder",
        qwen3_tf4_mimi_encoder_key_mapping(),
        overwrite=True,
    )
    _QWEN3_MIMI_ENCODER_MAPPING_REGISTERED = True
    return True


def apply_qwen3_encoder_decoder_null() -> bool:
    """
    Ensure ``Qwen3TTSTokenizerV2Encoder`` drops TF5 Mimi decoder modules.

    Upstream nulled ``upsample`` / ``decoder_transformer`` / ``decoder``; on
    transformers 5.x only ``decoder`` remains assignable. Runtime patch covers
    installs that have not re-run the source installer patch yet.
    """
    global _QWEN3_ENCODER_DECODER_NULL_APPLIED
    if _QWEN3_ENCODER_DECODER_NULL_APPLIED:
        return True
    try:
        from transformers import MimiModel
        from qwen_tts.core.tokenizer_12hz.modeling_qwen3_tts_tokenizer_v2 import (
            Qwen3TTSTokenizerV2Encoder,
        )
    except ImportError:
        return False

    if getattr(Qwen3TTSTokenizerV2Encoder, "_ogs_decoder_null", False):
        _QWEN3_ENCODER_DECODER_NULL_APPLIED = True
        return True

    def _init(self, config):  # noqa: ANN001
        MimiModel.__init__(self, config)
        self.config = config
        self.decoder = None
        self.post_init()

    Qwen3TTSTokenizerV2Encoder.__init__ = _init  # type: ignore[method-assign]
    Qwen3TTSTokenizerV2Encoder._ogs_decoder_null = True  # type: ignore[attr-defined]
    _QWEN3_ENCODER_DECODER_NULL_APPLIED = True
    return True


def prepare_qwen3_runtime() -> None:
    """Call before importing Qwen3 model classes or ``Qwen3TTSModel.from_pretrained``."""
    apply_qwen3_transformers_rope_shim()
    register_qwen3_mimi_encoder_weight_mapping()
    try:
        from .trellis2_runtime import apply_transformers_hf_local_snapshots

        apply_transformers_hf_local_snapshots()
    except ImportError:
        pass
    # Best-effort: succeeds when qwen_tts is already importable; CLI also calls after import.
    apply_qwen3_encoder_decoder_null()


def finalize_qwen3_runtime_after_import() -> None:
    """Call after ``import qwen_tts`` so encoder ``decoder=None`` applies to the live class."""
    register_qwen3_mimi_encoder_weight_mapping()
    apply_qwen3_encoder_decoder_null()
