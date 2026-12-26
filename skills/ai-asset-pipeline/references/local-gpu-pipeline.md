# Local GPU pipeline (zoto / RTX 4090)

## Install (dry-run first)

```bash
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --dry-run
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --install comfyui trellis2 skintokens kimodo qwen3_tts stable_audio_3
```

**Resume a partial install** (reuse existing venvs/models under `~/.local/share/ogs-local-gpu`; never deletes environments):

```bash
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --install trellis2 skintokens kimodo qwen3_tts stable_audio_3
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --diagnose
```

Independent tool failures no longer abort the rest; the JSON result lists `failed` and the process exits non-zero. Gated HF models (DINOv3, RMBG-2.0, Stable Audio 3 small-sfx) are warnings when no `HF_TOKEN` is set.

ComfyUI must listen on `127.0.0.1:8188` only. One GPU job at a time (file lock in `.ogs-cache/local-gpu/gpu.lock`).

## Studio visibility (Andrew / zoto)

Set in batch manifest `studio.visible_blender: true`. Blender 5.2.x: disable splash via user startup script (`show_splash = False`); see `local_gpu/studio.py`. Terminals should not steal focus (`OGS_BLENDER_NO_FOCUS` + `wmctrl` when present).

## Models (pin in reports)

| Role | Upstream | Pinned commit (see `upstream-pins.json`) |
| --- | --- | --- |
| Host | ComfyUI | `42fcf290e59d` |
| Concept / textures | Z-Image-Turbo | `26f23eda626f` |
| Style edit | FLUX.2 klein 4B | `50fe51627778` |
| Image→3D default | TRELLIS.2 | `75fbf0183001` |
| Image→3D opt-in | Hunyuan3D 2.1 | `cb8965df64dd` |
| Rigging | SkinTokens | `273b691d3598` |
| Motion | Kimodo / Mesh2Motion CC0 | `e1c219c99b4b` / D20 bundled |
| Voice | Qwen3-TTS | `022e286b98fb` |
| SFX | Stable Audio 3 | `4007b6f2987b` |
| Music | ACE-Step 1.5 | D20 bundled `2e59c9d0` |

## Evolution

Telemetry: `pipeline-events.jsonl`. Proposals: `python3 skills/ai-asset-pipeline/scripts/evolve_pipeline.py path/to/pipeline-events.jsonl`