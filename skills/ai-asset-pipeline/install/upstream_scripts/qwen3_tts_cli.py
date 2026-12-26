#!/usr/bin/env python3
"""Qwen3-TTS CustomVoice CLI (qwen_tts.Qwen3TTSModel.generate_custom_voice)."""

from __future__ import annotations

import argparse
import os

import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--text", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--speaker", default=os.environ.get("OGS_QWEN3_SPEAKER", "Ryan"))
    p.add_argument("--language", default=os.environ.get("OGS_QWEN3_LANGUAGE", "English"))
    p.add_argument("--model", default=os.environ.get("OGS_QWEN3_MODEL", "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice"))
    args = p.parse_args()

    torch.manual_seed(args.seed)
    tts = Qwen3TTSModel.from_pretrained(
        args.model,
        device_map="cuda:0",
        dtype=torch.bfloat16,
        attn_implementation=os.environ.get("OGS_QWEN3_ATTN", "sdpa"),
    )
    wavs, sr = tts.generate_custom_voice(
        text=args.text,
        language=args.language,
        speaker=args.speaker,
        instruct="",
    )
    sf.write(args.output, wavs[0], sr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())