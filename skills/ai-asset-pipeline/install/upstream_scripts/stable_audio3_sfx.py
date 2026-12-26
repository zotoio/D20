#!/usr/bin/env python3
"""Stable Audio 3 text-to-audio (local snapshot or registered preset name)."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import torch
import torchaudio
from stable_audio_3.loading_utils import load_diffusion_cond
from stable_audio_3.model import StableAudioModel


def _local_sfx_dir() -> Path | None:
    root = os.environ.get("OGS_LOCAL_GPU_ROOT")
    if root:
        cand = Path(root) / "models" / "stable_audio_3" / "small-sfx"
        if (cand / "model_config.json").is_file() and (cand / "model.safetensors").is_file():
            return cand
    env = os.environ.get("OGS_STABLE_AUDIO_MODEL_DIR")
    if env:
        cand = Path(env)
        if (cand / "model_config.json").is_file() and (cand / "model.safetensors").is_file():
            return cand
    return None


def _audio_tensor_for_save(audio) -> torch.Tensor:
    tensor = audio
    if isinstance(tensor, (list, tuple)):
        tensor = tensor[0]
    if hasattr(tensor, "detach"):
        tensor = tensor.detach()
    if hasattr(tensor, "cpu"):
        tensor = tensor.cpu()
    if not isinstance(tensor, torch.Tensor):
        raise TypeError(f"unexpected audio type: {type(tensor)!r}")
    if tensor.dim() == 3:
        tensor = tensor.squeeze(0)
    elif tensor.dim() == 1:
        tensor = tensor.unsqueeze(0)
    if tensor.dim() != 2:
        raise ValueError(f"expected 2D audio tensor (channels, samples), got shape {tuple(tensor.shape)}")
    return tensor.float()


def _load_model(model_name: str) -> StableAudioModel:
    local = _local_sfx_dir()
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model_half = bool(torch.cuda.is_available())
    if local is not None:
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        cfg_path = local / "model_config.json"
        ckpt_path = local / "model.safetensors"
        with cfg_path.open(encoding="utf-8") as f:
            model_config = json.load(f)
        model = load_diffusion_cond(model_config, str(ckpt_path), device=device, model_half=model_half)
        model.use_lora = False
        model.lora_names = []
        return StableAudioModel(model, model_config, device, model_half)
    return StableAudioModel.from_pretrained(model_name, device=device, model_half=model_half)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--prompt", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--duration", type=float, default=2.0)
    p.add_argument("--model", default="small-sfx")
    args = p.parse_args()

    model = _load_model(args.model)
    audio = model.generate(prompt=args.prompt, duration=args.duration, seed=args.seed)
    tensor = _audio_tensor_for_save(audio)
    torchaudio.save(args.output, tensor, model.sample_rate)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())