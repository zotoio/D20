"""PyTorch SDPA stand-ins for flash-attn / xformers FMHA (no vulnerable wheels required)."""

from __future__ import annotations

from typing import Any, Sequence

import torch
import torch.nn.functional as F


def flash_attn_func(
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
    *args: Any,
    **kwargs: Any,
) -> tuple[torch.Tensor, None]:
    """
    flash-attn layout ``[B, L, H, D]`` → SDPA layout ``[B, H, L, D]``.

    Returns ``(out, None)`` to match SkinTokens' flash-attn-3 wrapper shape.
    """
    out = F.scaled_dot_product_attention(
        q.transpose(1, 2),
        k.transpose(1, 2),
        v.transpose(1, 2),
        dropout_p=float(kwargs.get("dropout_p") or 0.0),
        is_causal=bool(kwargs.get("causal") or kwargs.get("is_causal") or False),
    )
    return out.transpose(1, 2), None


def _sdpa_varlen_packed(
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
    q_seqlens: Sequence[int],
    kv_seqlens: Sequence[int],
) -> torch.Tensor:
    """Packed varlen attention ``[T, H, C]`` with per-sample lengths (block-diagonal)."""
    outs: list[torch.Tensor] = []
    q_start = 0
    kv_start = 0
    for qs, kvs in zip(q_seqlens, kv_seqlens):
        qs_i = int(qs)
        kvs_i = int(kvs)
        qi = q[q_start : q_start + qs_i].transpose(0, 1).unsqueeze(0)  # [1, H, Lq, C]
        ki = k[kv_start : kv_start + kvs_i].transpose(0, 1).unsqueeze(0)
        vi = v[kv_start : kv_start + kvs_i].transpose(0, 1).unsqueeze(0)
        oi = F.scaled_dot_product_attention(qi, ki, vi)
        outs.append(oi.squeeze(0).transpose(0, 1))  # [Lq, H, C]
        q_start += qs_i
        kv_start += kvs_i
    if not outs:
        return q
    return torch.cat(outs, dim=0)


def sparse_attention_sdpa(
    *,
    num_args: int,
    qkv: torch.Tensor | None = None,
    q: torch.Tensor | None = None,
    kv: torch.Tensor | None = None,
    k: torch.Tensor | None = None,
    v: torch.Tensor | None = None,
    q_seqlen: Sequence[int],
    kv_seqlen: Sequence[int] | None = None,
) -> torch.Tensor:
    """SDPA path matching TRELLIS.2 sparse ``full_attn`` packed layouts."""
    kv_lens = list(kv_seqlen if kv_seqlen is not None else q_seqlen)
    q_lens = list(q_seqlen)
    if num_args == 1:
        assert qkv is not None
        q_t, k_t, v_t = qkv.unbind(dim=1)
        return _sdpa_varlen_packed(q_t, k_t, v_t, q_lens, kv_lens)
    if num_args == 2:
        assert q is not None and kv is not None
        k_t, v_t = kv.unbind(dim=1)
        return _sdpa_varlen_packed(q, k_t, v_t, q_lens, kv_lens)
    assert q is not None and k is not None and v is not None
    return _sdpa_varlen_packed(q, k, v, q_lens, kv_lens)