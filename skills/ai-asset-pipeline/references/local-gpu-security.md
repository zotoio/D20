# Local GPU dependency security (OSV)

Scan pinned installer stacks and upstream requirement files at commits in `upstream-pins.json`:

```bash
python3 skills/ai-asset-pipeline/scripts/scan_local_gpu_deps.py --out /tmp/local-gpu-osv.json
```

## CUDA / driver (zoto RTX 4090, Linux)

| Venv | PyTorch index | Minimum NVIDIA driver (approx.) |
| --- | --- | --- |
| trellis2, comfyui, kimodo, qwen3_tts, stable_audio_3 | CUDA **12.6** wheels (`cu126`) | **≥ 535** (12.6 user-space); **550+** recommended on Ubuntu 22.04/24.04 |
| skintokens | CUDA **12.8** wheels (`cu128`) | **≥ 555** for 12.8 wheels |

Verify with `nvidia-smi` and:

```bash
python3 -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.get_device_name(0))"
```

## zoto smoke commands (economical)

Re-pin existing trees without deleting venvs (rebuilds CUDA extensions for TRELLIS.2 / SkinTokens):

```bash
cd /path/to/D20
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --install trellis2 skintokens kimodo qwen3_tts stable_audio_3 comfyui
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --diagnose
```

Per-venv import checks (no model weights):

```bash
ROOT=~/.local/share/ogs-local-gpu
$ROOT/venvs/trellis2/bin/python -c "import torch, flash_attn, transformers; print('trellis2', torch.__version__, flash_attn.__version__, transformers.__version__)"
$ROOT/venvs/skintokens/bin/python -c "import torch, flash_attn; print('skintokens', torch.__version__, flash_attn.__version__)"
$ROOT/venvs/kimodo/bin/python -c "import torch, kimodo; print('kimodo', torch.__version__)"
$ROOT/venvs/qwen3_tts/bin/python -c "import torch, qwen_tts; print('qwen3', torch.__version__)"
$ROOT/venvs/stable_audio_3/bin/python -c "import torch, stable_audio_3; print('sa3', torch.__version__)"
$ROOT/venvs/comfyui/bin/python -c "import torch; print('comfy', torch.__version__, torch.cuda.is_available())"
```

**transformers 5.27.1 (TRELLIS.2):** after the import line above, run a minimal DINOv3 config load if gated weights are present:

```bash
$ROOT/venvs/trellis2/bin/python -c "from transformers import AutoConfig; AutoConfig.from_pretrained('facebook/dinov3-vitl16-pretrain-lvd1689m', local_files_only=True); print('dino config ok')"
```

## Known unresolved / upstream-bound advisories

- **TRELLIS.2 torch 2.8.0:** OSV may still report a small number of PyTorch advisories (fewer than 2.6.0+cu124). **torch 2.13.0+cu126** is OSV-clean but has **no** Dao-AILab `flash-attn` release wheel; source builds are slow and unverified here.
- **Kimodo `transformers==5.1.0`:** pulled by editable `pyproject.toml`; not overridden without motion QA.
- **Qwen3-TTS `transformers==4.57.3`:** upstream pin; bump only after TTS smoke on zoto.
- **Hunyuan3D 2.1 (opt-in):** legacy pins (`transformers==4.46.0`, `gradio==5.33.0`, etc.) remain at repo commit; opt-in install only with `OGS_ALLOW_HUNYUAN3D=1`.
- **ComfyUI / SkinTokens / Hunyuan upstream `-r` trees:** many third-party pins still surface OSV hits in the scan; D20 installer pre-pins CUDA torch stacks but does not rewrite upstream requirement files.