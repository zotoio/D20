#!/usr/bin/env python3
"""Stable Audio 3 text-to-audio (stable_audio_3.StableAudioModel.generate)."""

from __future__ import annotations

import argparse
import os

import torch
import torchaudio
from stable_audio_3 import StableAudioModel


def _resolve_model(default: str) -> str:
    env = os.environ.get("OGS_STABLE_AUDIO_MODEL")
    if env and os.path.isdir(os.path.expanduser(env)):
        return os.path.expanduser(env)
    root = os.environ.get("OGS_LOCAL_GPU_ROOT")
    if root:
        local = os.path.join(root, "models", "stable_audio_3", "small-sfx")
        if os.path.isdir(local):
            return local
    return env or default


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


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--prompt", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--duration", type=float, default=2.0)
    p.add_argument("--model", default="auto")
    args = p.parse_args()

    model_id = _resolve_model("small-sfx") if args.model == "auto" else args.model
    if os.path.isdir(os.path.expanduser(model_id)):
        os.environ.setdefault("HF_HUB_OFFLINE", "1")

    model = StableAudioModel.from_pretrained(model_id)
    audio = model.generate(prompt=args.prompt, duration=args.duration, seed=args.seed)
    tensor = _audio_tensor_for_save(audio)
    torchaudio.save(args.output, tensor, model.sample_rate)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())