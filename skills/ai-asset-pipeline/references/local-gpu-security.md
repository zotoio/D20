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

Global constraint pins (applied to every tool via `finalize_tool_install`):

| Package | Pin | Notes |
| --- | --- | --- |
| `filelock` | **4.7.0** | Python ≥3.11; replaces OSV-heavy 3.20.3 (avoid downgrading zoto venvs already on newer clean builds) |
| `urllib3` | **2.8.1** | Replaces 2.6.3 (multiple OSV hits on 2.6.3) |
| `huggingface-hub` | **2.8.0** | gradio 6.33.1 requires ≥1.16,&lt;3.0 |
| `transformers` | **5.27.1** | Overrides Kimodo/Qwen/Stable upstream transformers pins |

Offline CI: default `pnpm run test:scripts` does **not** hit OSV/GitHub/pip resolve. Set `OGS_VERIFY_OSV_SCAN=1` or `OGS_VERIFY_PIN_RESOLVE=1` locally for live integration checks.

## zoto test findings (PR #10, RTX 4090, system CUDA 12.4)

| Issue | Decision |
| --- | --- |
| TRELLIS.2 / Kimodo on Python 3.10 | **`runtime_python` → 3.11** (`transformers==5.27.1`, `python-multipart==0.0.37` require 3.11+) |
| CUDA extensions + gcc 15.2 | Auto-select **`gcc-13` / `g++-13`** when default gcc &gt; 13 (CUDA 12.4 host); set **`CXXFLAGS=-std=c++20`** for torch ≥ 2.14 (extensions default to C++17) |
| `pillow-simd` build failure | Fallback **`pillow==11.3.0`** (constraint pin) |
| flash-attn 2.8.3.post2 + torch 2.14 | **No Dao wheel** — skip GitHub wheel attempts; **SDPA** fallback immediately |
| `huggingface-hub==0.36.2` vs gradio 6.33.1 | **`huggingface-hub==2.8.0`** (gradio requires ≥1.16,&lt;3.0; transformers 5.27.1 OK on zoto) |
| SkinTokens gradio → numpy 2.x vs bpy | Per-tool **`numpy==1.26.4`** via `finalize_tool_install` |
| Global `filelock` / `urllib3` pins | **4.7.0** / **2.8.1** — do not reintroduce 3.20.3 / 2.6.3 via `global_pins` |
| Kimodo / Qwen / Stable `--no-deps` | Install **pyproject runtime deps** (excluding torch/transformers/hub), then **finalize** constraints + torch stack |
| `torchaudio==2.14.1` | **Does not exist** on cu126; pin **`torchaudio==2.11.0`** (newest CUDA build on index) |
| Qwen upstream `transformers==4.57.3` | Override to **`5.27.1`** after zoto import/GPU smoke with constraints (same as Kimodo 5.1.0 override) |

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

TRELLIS.2 may use **SDPA** instead of `flash_attn` on torch 2.14+ — that is expected.

**DINOv3 config (gated weights optional):**

```bash
$ROOT/venvs/trellis2/bin/python -c "from transformers import AutoConfig; AutoConfig.from_pretrained('facebook/dinov3-vitl16-pretrain-lvd1689m', local_files_only=True); print('dino config ok')"
```

## Unresolved OSV (after D20 pins)

| Tool / slice | Notes |
| --- | --- |
| **ComfyUI** (~39 distinct in planned scan) | Dominated by upstream `requirements.txt` transitives; effective torch **2.16.0** is OSV-clean. Further bumps need per-package QA — use `--scan-venvs` on zoto for the live list. |
| **ACE-Step 1.5 bundled** (~25 distinct) | Separate venv on zoto; Linux upstream pins include older torch; D20 `ace_step_python_stack` + constraints align installer intent — full runtime scan is manual until ACE is a first-class `install_tool`. |
| **Hunyuan3D 2.1** | Opt-in only (`OGS_ALLOW_HUNYUAN3D=1`); legacy upstream pins. |

Do **not** downgrade zoto environments that already run **newer OSV-clean** torch (e.g. ComfyUI **2.16.0**).