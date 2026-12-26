#!/usr/bin/env python3
"""Stable Audio 3 text-to-audio (stable_audio_3.StableAudioModel.generate)."""

from __future__ import annotations

import argparse
import os

import torchaudio
from stable_audio_3 import StableAudioModel


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--prompt", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--duration", type=float, default=2.0)
    p.add_argument(
        "--model",
        default=os.environ.get("OGS_STABLE_AUDIO_MODEL", "small-sfx"),
    )
    args = p.parse_args()

    model = StableAudioModel.from_pretrained(args.model)
    audio = model.generate(prompt=args.prompt, duration=args.duration, seed=args.seed)
    if hasattr(audio, "cpu"):
        tensor = audio.cpu()
    else:
        tensor = audio
    if tensor.dim() == 1:
        tensor = tensor.unsqueeze(0)
    torchaudio.save(args.output, tensor, model.sample_rate)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())