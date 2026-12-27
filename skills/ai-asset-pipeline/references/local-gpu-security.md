# Local GPU dependency security (OSV)

## Scan commands

**Planned effective install** (pins + constraints + pip dry-run transitives):

```bash
python3 skills/ai-asset-pipeline/scripts/scan_local_gpu_deps.py --out /tmp/local-gpu-osv.json
```

**Real venvs** on disk (includes everything each tool actually installed, including ComfyUI `-r` transitives):

```bash
ROOT=~/.local/share/ogs-local-gpu   # or OGS_LOCAL_GPU_ROOT
python3 skills/ai-asset-pipeline/scripts/scan_local_gpu_deps.py \
  --scan-venvs --install-root "$ROOT" --out /tmp/local-gpu-osv-venvs.json
```

**Pin existence / resolver smoke** (no installs):

```bash
python3 skills/ai-asset-pipeline/scripts/verify_local_gpu_pin_resolve.py
```

## Scan coverage

| Mode | What it inspects |
| --- | --- |
| Default | `upstream-pins.json` stacks, `local-gpu-install-constraints.json`, pip `--dry-run --report` transitives per tool |
| `--scan-venvs` | `pip freeze` from `venvs/<tool>/` under the install root (post-install ground truth) |
| Upstream slice | Pinned repo `requirements.txt` / `pyproject.toml` at commits; only **`==` pins** queried (not `>=` minima) |

Counts report **`distinct_vulnerabilities`** (CVE/GHSA/PYSEC alias merge) and **`osv_vuln_records`** (raw OSV objects). The JSON report includes **`pip_resolve_coverage`** when pip dry-run fails for a tool (incomplete transitive scan — not a silent fallback).

**Global** constraint pins (every tool at `finalize_tool_install`):

| Package | Pin | Notes |
| --- | --- | --- |
| `filelock` | **4.7.0** | OSV-clean vs 3.20.x; Python ≥3.11 |
| `urllib3` | **2.8.1** | OSV-clean vs 2.6.3 |
| `huggingface-hub` | **2.8.0** | gradio 6.33.x needs ≥1.16,&lt;3.0 |
| `setuptools` | **82.0.1** | Newer than 79.x on zoto; OSV may still report ~3 setuptools advisories (namespace noise) |
| `pillow` | **13.0.0** | Latest on PyPI; one moderate OSV (GHSA-rr9w-vmjp-9cg9 ImageMath) until a fixed wheel ships |

**Per-tool** overrides (see `local-gpu-install-constraints.json`) — **never** put `transformers`, `gradio`, or `opencv-python-headless` in `global_pins`:

| Tool | Key pins | Why |
| --- | --- | --- |
| trellis2 | `transformers==5.27.1`, `opencv-python-headless==4.10.0.84` | TRELLIS stack |
| skintokens | `numpy==1.26.4`, `opencv-python-headless==4.10.0.84` | **4.12.x opencv requires numpy 2+**; bpy needs numpy 1.x |
| kimodo | `transformers==5.1.0`, `huggingface-hub==1.9.2` | transformers 5.1 needs **hf-hub &lt;2** |
| qwen3_tts | `transformers==4.57.3`, `huggingface-hub==0.36.2` | **qwen-tts 0.1.1** breaks on transformers 5.x; hf-hub **&lt;1** |
| stable_audio_3 | `torch==2.7.1`, `torchaudio==2.7.1` | Upstream pyproject (cu126 wheels); OSV trade-off vs forced 2.14.1 |
| comfyui | `transformers==5.27.1` | Comfy stack |

`finalize_tool_install` **raises `ToolFinalizeError`** on pin mismatch or `pip check` failure (install exits non-zero). Only substrings in `_PIP_CHECK_ALLOWLIST` inside `core.py` are exempt (empty until a harmless case is documented).

Offline CI: default `pnpm run test:scripts` does **not** hit OSV/GitHub/pip resolve. Set `OGS_VERIFY_OSV_SCAN=1` or `OGS_VERIFY_PIN_RESOLVE=1` locally.

## zoto retest @ 9b01820 → fixes in this branch

| Issue | Fix |
| --- | --- |
| CuMesh **C++17 in setup.py** vs torch 2.14 | **`patch_extension_tree_for_torch`** before every TRELLIS CUDA extension build (CuMesh, FlexGEMM, o_voxel, nvdiffrast, nvdiffrec) |
| SkinTokens finalize: opencv 4.12 + numpy 1.26 | **opencv 4.10.0.84** per-tool; removed global opencv |
| Qwen import with transformers 5.27.1 | **`transformers==4.57.3`** + import smoke test |
| Kimodo | **`transformers==5.1.0`** per upstream |
| Stable Audio torch 2.14 vs 2.7.1 | **Stack + finalize 2.7.1 / 2.7.1** on cu126 |
| Broken venv still `ok` | **Finalize raises**; `setup_local_gpu.py` marks tool failed |
| pillow 11.3.0 (many OSV) / scattered 13.0.0 | Global **`pillow==13.0.0`** (unavoidable GHSA-rr9w until Pillow releases a fix) |
| setuptools 78–79 OSV | Pin **`setuptools==82.0.1`** at finalize |
| ComfyUI re-downloaded ~27GB | Skip HF fetch when **target or nested `hf_path` already exists**; hardlink reuse |
| bpy unsupported on zoto | **Warning only** after install (non-fatal) |

## CUDA / driver (zoto RTX 4090, Linux)

| Venv | PyTorch index | Minimum NVIDIA driver (approx.) |
| --- | --- | --- |
| trellis2, comfyui, kimodo, qwen3_tts, stable_audio_3 | CUDA **12.6** wheels (`cu126`; Comfy torch 2.16 from PyPI) | **≥ 535** (12.6 user-space); **550+** recommended |
| skintokens | CUDA **12.6** wheels (`cu126`) | **≥ 535** |

Host **CUDA 12.4** driver is OK for **cu126** PyTorch wheels; extension builds need **gcc ≤ 13** (installer selects `gcc-13` when default is newer).

```bash
python3 -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.get_device_name(0))"
```

## zoto smoke commands

Re-install or re-pin (rebuilds TRELLIS.2 CUDA extensions when needed):

```bash
cd /path/to/D20
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --install trellis2 skintokens kimodo qwen3_tts stable_audio_3 comfyui
python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --diagnose
```

Per-venv checks (no model weights):

```bash
ROOT=~/.local/share/ogs-local-gpu
$ROOT/venvs/trellis2/bin/python -c "import torch, transformers; print('trellis2', torch.__version__, transformers.__version__)"
$ROOT/venvs/skintokens/bin/python -c "import torch; import numpy; print('skintokens', torch.__version__, numpy.__version__)"
$ROOT/venvs/kimodo/bin/python -c "import torch, kimodo; print('kimodo', torch.__version__)"
$ROOT/venvs/qwen3_tts/bin/python -c "import torch, qwen_tts; print('qwen3', torch.__version__)"
$ROOT/venvs/stable_audio_3/bin/python -c "import torch; print('sa3', torch.__version__)"
$ROOT/venvs/comfyui/bin/python -c "import torch; print('comfy', torch.__version__, torch.cuda.is_available())"
```

**Stable Audio SFX generation** — use `ogs_tool.py` (correct venv/`cwd`), not a bare upstream script:

```bash
python3 skills/ai-asset-pipeline/scripts/ogs_tool.py stable_audio_3 sfx --prompt "whoosh" --out /tmp/out.wav
```

TRELLIS.2 may use **SDPA** instead of `flash_attn` on torch 2.14+ — that is expected.

**DINOv3 config (gated weights optional):**

```bash
$ROOT/venvs/trellis2/bin/python -c "from transformers import AutoConfig; AutoConfig.from_pretrained('facebook/dinov3-vitl16-pretrain-lvd1689m', local_files_only=True); print('dino config ok')"
```

## Unresolved OSV (after D20 pins)

| Tool / slice | Notes |
| --- | --- |
| **ComfyUI** | Upstream `requirements.txt` transitives; torch **2.16.0** OSV-clean. Re-scan with `--scan-venvs` after install. |
| **pillow 13.0.0** (all tools) | GHSA-rr9w-vmjp-9cg9 — no newer wheel on PyPI yet; moderate, ImageMath-only. |
| **setuptools** (~3 OSV across tools) | Pinned to **82.0.1**; PyPI/OSV may still list legacy setuptools CVEs against the package namespace — watch for upstream clears. |
| **transformers 4.57.3 / 5.1.0** (Qwen/Kimodo) | Upstream-required; accept OSV slice or bump only after import/motion QA. |
| **torch 2.7.1** (Stable Audio) | Upstream-required on cu126; ~11 OSV hits sampled vs cleaner 2.14.1 — documented trade-off. |
| **ACE-Step 1.5 bundled** (~25 distinct) | Separate venv on zoto; Linux upstream pins include older torch; D20 `ace_step_python_stack` + constraints align installer intent — full runtime scan is manual until ACE is a first-class `install_tool`. |
| **Hunyuan3D 2.1** | Opt-in only (`OGS_ALLOW_HUNYUAN3D=1`); legacy upstream pins. |

Do **not** downgrade zoto environments that already run **newer OSV-clean** torch (e.g. ComfyUI **2.16.0**).