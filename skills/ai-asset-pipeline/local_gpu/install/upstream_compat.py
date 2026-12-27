"""Reproducible source/metadata patches so tools run on D20 OSV-clean stacks (fix forward)."""

from __future__ import annotations

import re
from pathlib import Path

_D20_TRANSFORMERS_PIN = "5.27.1"

_SKINTOKENS_FLASH_IMPORT = """try:
    from flash_attn_interface import flash_attn_func # type: ignore
except Exception as e:
    from flash_attn.flash_attn_interface import flash_attn_func as _flash_attn_func
    def flash_attn_func(*args, **kwargs):
        res = _flash_attn_func(*args, **kwargs)
        return res, None
"""

_SKINTOKENS_FLASH_SDPA = """try:
    from flash_attn_interface import flash_attn_func # type: ignore
except Exception:
    try:
        from flash_attn.flash_attn_interface import flash_attn_func as _flash_attn_func
        def flash_attn_func(*args, **kwargs):
            res = _flash_attn_func(*args, **kwargs)
            return res, None
    except Exception:
        # D20: no OSV-clean flash-attn wheel for torch 2.14; use PyTorch SDPA.
        import torch.nn.functional as F
        def flash_attn_func(q, k, v, *args, **kwargs):
            out = F.scaled_dot_product_attention(
                q.transpose(1, 2), k.transpose(1, 2), v.transpose(1, 2),
                dropout_p=float(kwargs.get("dropout_p") or 0.0),
                is_causal=bool(kwargs.get("causal") or kwargs.get("is_causal") or False),
            )
            return out.transpose(1, 2), None
"""

_SPARSE_SDPA_HELPER = '''
def _ogs_sparse_sdpa_varlen(q, k, v, q_seqlen, kv_seqlen):
    """Packed varlen SDPA (block-diagonal) — avoids flash-attn / broken xformers.fmha."""
    import torch.nn.functional as F
    outs = []
    q_start = kv_start = 0
    for qs, kvs in zip(q_seqlen, kv_seqlen):
        qs_i, kvs_i = int(qs), int(kvs)
        qi = q[q_start:q_start + qs_i].transpose(0, 1).unsqueeze(0)
        ki = k[kv_start:kv_start + kvs_i].transpose(0, 1).unsqueeze(0)
        vi = v[kv_start:kv_start + kvs_i].transpose(0, 1).unsqueeze(0)
        oi = F.scaled_dot_product_attention(qi, ki, vi)
        outs.append(oi.squeeze(0).transpose(0, 1))
        q_start += qs_i
        kv_start += kvs_i
    return torch.cat(outs, dim=0) if outs else q
'''


def patch_skintokens_repo(dest: Path) -> None:
    """diffusers 0.43 LayerNorm + flash-attn SDPA fallback (no vulnerable flash-attn pin)."""
    trip2 = dest / "src" / "model" / "skin_vae" / "transformers" / "tripo2_transformer.py"
    if trip2.is_file():
        text = trip2.read_text(encoding="utf-8")
        old = (
            "from diffusers.models.normalization import (\n"
            "    AdaLayerNormContinuous,\n"
            "    FP32LayerNorm,\n"
            "    LayerNorm,\n"
            ")"
        )
        new = (
            "from diffusers.models.normalization import (\n"
            "    AdaLayerNormContinuous,\n"
            "    FP32LayerNorm,\n"
            ")\n"
            "LayerNorm = FP32LayerNorm"
        )
        if old in text:
            trip2.write_text(text.replace(old, new), encoding="utf-8")
    kl = dest / "src" / "model" / "skin_vae" / "autoencoders" / "autoencoder_kl_tripo2.py"
    if kl.is_file():
        text = kl.read_text(encoding="utf-8")
        patched = text.replace(
            "from diffusers.models.normalization import LayerNorm",
            "from diffusers.models.normalization import FP32LayerNorm as LayerNorm",
        )
        if patched != text:
            kl.write_text(patched, encoding="utf-8")

    skin = dest / "src" / "model" / "skin_vae_model.py"
    if skin.is_file():
        text = skin.read_text(encoding="utf-8")
        if _SKINTOKENS_FLASH_IMPORT in text:
            text = text.replace(_SKINTOKENS_FLASH_IMPORT, _SKINTOKENS_FLASH_SDPA)
            skin.write_text(text, encoding="utf-8")
        elif "D20: no OSV-clean flash-attn" not in text and "flash_attn.flash_attn_interface" in text:
            # Partial / hand-edited import — force SDPA fallback block if still dual-only.
            text = re.sub(
                r"try:\n    from flash_attn_interface import flash_attn_func.*?(?=\n\nclass )",
                _SKINTOKENS_FLASH_SDPA + "\n",
                text,
                count=1,
                flags=re.S,
            )
            skin.write_text(text, encoding="utf-8")


def patch_qwen3_tts_repo(dest: Path) -> None:
    """Qwen3-TTS 0.1.1 targets transformers 4.x; D20 pins transformers 5.27.1."""
    model_py = dest / "qwen_tts" / "core" / "tokenizer_12hz" / "modeling_qwen3_tts_tokenizer_v2.py"
    if model_py.is_file():
        text = model_py.read_text(encoding="utf-8")
        patched = text.replace("@check_model_inputs()", "@check_model_inputs")
        # MimiModel.upsample is a read-only property on transformers 5.27.1.
        patched = patched.replace(
            "        self.upsample = None\n        self.decoder_transformer = None\n        self.decoder = None\n",
            "        # D20: MimiModel.upsample/decoder_* are read-only properties on transformers 5.x\n"
            "        # (encoder-only subclass does not need to null them).\n",
        )
        if patched != text:
            model_py.write_text(patched, encoding="utf-8")

    modeling = dest / "qwen_tts" / "core" / "models" / "modeling_qwen3_tts.py"
    if modeling.is_file():
        text = modeling.read_text(encoding="utf-8")
        # Migrate stale installer edit that mapped default→linear (breaks without rope factor).
        patched = text.replace('self.rope_type = "linear"', 'self.rope_type = "default"')
        if patched != text:
            modeling.write_text(patched, encoding="utf-8")

    cfg_py = dest / "qwen_tts" / "core" / "models" / "configuration_qwen3_tts.py"
    if cfg_py.is_file():
        text = cfg_py.read_text(encoding="utf-8")
        marker_cp = "        layer_type_validation(self.layer_types)\n        self.num_code_groups = num_code_groups\n"
        insert_cp = (
            marker_cp
            + "        if getattr(self, \"pad_token_id\", None) is None:\n"
            + "            self.pad_token_id = 0\n"
        )
        if marker_cp in text and insert_cp not in text:
            text = text.replace(marker_cp, insert_cp)
        marker_talker = "        self.spk_is_dialect = spk_is_dialect\n"
        insert_talker = (
            marker_talker
            + "        if getattr(self, \"pad_token_id\", None) is None:\n"
            + "            self.pad_token_id = self.codec_pad_id\n"
        )
        if marker_talker in text and insert_talker not in text:
            text = text.replace(marker_talker, insert_talker)
        cfg_py.write_text(text, encoding="utf-8")

    pyproject = dest / "pyproject.toml"
    if pyproject.is_file():
        text = pyproject.read_text(encoding="utf-8")
        text = re.sub(
            r"transformers==4\.57\.3",
            f"transformers>={_D20_TRANSFORMERS_PIN}",
            text,
        )
        text = re.sub(
            r"accelerate==1\.12\.0",
            "accelerate>=1.15.0",
            text,
        )
        pyproject.write_text(text, encoding="utf-8")


def patch_trellis2_repo(dest: Path) -> None:
    """Add sparse ``sdpa`` backend; dense already supports sdpa via ATTN_BACKEND."""
    sparse_cfg = dest / "trellis2" / "modules" / "sparse" / "config.py"
    if sparse_cfg.is_file():
        text = sparse_cfg.read_text(encoding="utf-8")
        old = "env_sparse_attn_backend in ['xformers', 'flash_attn', 'flash_attn_3']"
        new = "env_sparse_attn_backend in ['xformers', 'flash_attn', 'flash_attn_3', 'sdpa']"
        if old in text:
            text = text.replace(old, new)
            sparse_cfg.write_text(text, encoding="utf-8")

    full = dest / "trellis2" / "modules" / "sparse" / "attention" / "full_attn.py"
    if full.is_file():
        text = full.read_text(encoding="utf-8")
        if "_ogs_sparse_sdpa_varlen" not in text:
            # Insert helper after imports
            needle = "from .. import config\n"
            if needle in text:
                text = text.replace(needle, needle + _SPARSE_SDPA_HELPER + "\n", 1)
            old_else = "    else:\n        raise ValueError(f\"Unknown attention module: {config.ATTN}\")"
            sdpa_branch = (
                "    elif config.ATTN == 'sdpa':\n"
                "        if num_all_args == 1:\n"
                "            q, k, v = qkv.unbind(dim=1)\n"
                "            out = _ogs_sparse_sdpa_varlen(q, k, v, q_seqlen, kv_seqlen)\n"
                "        elif num_all_args == 2:\n"
                "            k, v = kv.unbind(dim=1)\n"
                "            out = _ogs_sparse_sdpa_varlen(q, k, v, q_seqlen, kv_seqlen)\n"
                "        else:\n"
                "            out = _ogs_sparse_sdpa_varlen(q, k, v, q_seqlen, kv_seqlen)\n"
                + old_else
            )
            if old_else in text and "config.ATTN == 'sdpa'" not in text:
                text = text.replace(old_else, sdpa_branch)
            full.write_text(text, encoding="utf-8")

    windowed = dest / "trellis2" / "modules" / "sparse" / "attention" / "windowed_attn.py"
    if windowed.is_file():
        text = windowed.read_text(encoding="utf-8")
        if "_ogs_sparse_sdpa_varlen" not in text:
            needle = "from .. import config\n"
            if needle in text:
                text = text.replace(needle, needle + _SPARSE_SDPA_HELPER + "\n", 1)
        if "elif config.ATTN == 'sdpa':\n        attn_func_args = {'seq_lens': seq_lens}" not in text:
            old_flash_args = (
                "    elif config.ATTN == 'flash_attn':\n"
                "        attn_func_args = {\n"
                "            'cu_seqlens': torch.cat([torch.tensor([0], device=tensor.device), torch.cumsum(seq_lens, dim=0)], dim=0).int(),\n"
                "            'max_seqlen': torch.max(seq_lens)\n"
                "        }"
            )
            if old_flash_args in text:
                text = text.replace(
                    old_flash_args,
                    old_flash_args
                    + "\n"
                    + "    elif config.ATTN == 'sdpa':\n"
                    + "        attn_func_args = {'seq_lens': seq_lens}",
                )
        if "out = _ogs_sparse_sdpa_varlen(q, k, v, attn_func_args['seq_lens']" not in text:
            old_self = (
                "    elif config.ATTN == 'flash_attn':\n"
                "        if 'flash_attn' not in globals():\n"
                "            import flash_attn\n"
                "        out = flash_attn.flash_attn_varlen_qkvpacked_func(qkv_feats, **attn_func_args)  # [M, H, C]"
            )
            if old_self in text:
                text = text.replace(
                    old_self,
                    old_self
                    + "\n"
                    + "    elif config.ATTN == 'sdpa':\n"
                    + "        q, k, v = qkv_feats.unbind(dim=1)\n"
                    + "        out = _ogs_sparse_sdpa_varlen(q, k, v, attn_func_args['seq_lens'], attn_func_args['seq_lens'])",
                    1,
                )
        if "out = _ogs_sparse_sdpa_varlen(q_feats, k, v, q_seq_lens, kv_seq_lens)" not in text:
            old_cross = (
                "    elif config.ATTN == 'flash_attn':\n"
                "        if 'flash_attn' not in globals():\n"
                "            import flash_attn\n"
                "        out = flash_attn.flash_attn_varlen_kvpacked_func(q_feats, kv_feats,\n"
                "            cu_seqlens_q=q_attn_func_args['cu_seqlens'], cu_seqlens_k=kv_attn_func_args['cu_seqlens'],\n"
                "            max_seqlen_q=q_attn_func_args['max_seqlen'], max_seqlen_k=kv_attn_func_args['max_seqlen'],\n"
                "        )  # [M, H, C]"
            )
            if old_cross in text:
                text = text.replace(
                    old_cross,
                    old_cross
                    + "\n"
                    + "    elif config.ATTN == 'sdpa':\n"
                    + "        k, v = kv_feats.unbind(dim=1)\n"
                    + "        out = _ogs_sparse_sdpa_varlen(q_feats, k, v, q_seq_lens, kv_seq_lens)",
                    1,
                )
        windowed.write_text(text, encoding="utf-8")


def patch_kimodo_repo(dest: Path) -> None:
    """Kimodo metadata pins transformers 5.1.0 (OSV); D20 finalize installs 5.27.1."""
    pyproject = dest / "pyproject.toml"
    if not pyproject.is_file():
        return
    text = pyproject.read_text(encoding="utf-8")
    text = re.sub(
        r"transformers==5\.1\.0",
        f"transformers>={_D20_TRANSFORMERS_PIN}",
        text,
    )
    pyproject.write_text(text, encoding="utf-8")


def patch_stable_audio3_repo(dest: Path) -> None:
    """Stable Audio 3 pyproject pins torch 2.7.1 (OSV); D20 installs torch 2.14.1+cu126 from stack."""
    pyproject = dest / "pyproject.toml"
    if not pyproject.is_file():
        return
    text = pyproject.read_text(encoding="utf-8")
    text = re.sub(r'"torch==2\.7\.1"', '"torch>=2.14.1"', text)
    text = re.sub(r'"torchaudio==2\.7\.1"', '"torchaudio>=2.11.0"', text)
    pyproject.write_text(text, encoding="utf-8")
