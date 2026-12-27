"""Reproducible source/metadata patches so tools run on D20 OSV-clean stacks (fix forward)."""

from __future__ import annotations

import re
from pathlib import Path

_D20_TRANSFORMERS_PIN = "5.27.1"


def patch_skintokens_repo(dest: Path) -> None:
    """diffusers 0.43+ dropped ``LayerNorm`` from ``models.normalization``; SkinTokens still imports it."""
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


def patch_qwen3_tts_repo(dest: Path) -> None:
    """Qwen3-TTS 0.1.1 targets transformers 4.x decorators; D20 pins transformers 5.27.1."""
    model_py = dest / "qwen_tts" / "core" / "tokenizer_12hz" / "modeling_qwen3_tts_tokenizer_v2.py"
    if model_py.is_file():
        text = model_py.read_text(encoding="utf-8")
        patched = text.replace("@check_model_inputs()", "@check_model_inputs")
        if patched != text:
            model_py.write_text(patched, encoding="utf-8")

    model_main = dest / "qwen_tts" / "core" / "models" / "modeling_qwen3_tts.py"
    if model_main.is_file():
        text = model_main.read_text(encoding="utf-8")
        patched = text.replace('self.rope_type = "default"', 'self.rope_type = "linear"')
        if patched != text:
            model_main.write_text(patched, encoding="utf-8")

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