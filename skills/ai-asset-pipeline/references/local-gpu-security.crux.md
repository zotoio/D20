---
generated: 2026-12-30 01:00
sourceChecksum: "3938394810"
cruxLevel: 40
beforeTokens: 2354
afterTokens: 2153
reducedBy: 9%
confidence: 92
---

> [!IMPORTANT]
> Generated file - do not edit!

# Local GPU dependency security (OSV)

```crux
⟦CRUX:local-gpu-security.md
Ρ{local GPU dependency security (OSV)}

R.daily{run every day (also on PRs via .github/workflows/daily-agent-surface-scan.yml)}
    python3 scripts/scan_agent_surface.py
    pnpm run scan:agent-surface
  walks plugin for hidden Unicode / prompt-injection directives, env dumps (printenv, process.env),
    token-file reads, embedded credentials, and CLI --api-key
  GPU inference, ComfyUI, Blender, and ogs_tool.py children use inference_env()
    so host HF_TOKEN / API keys are not inherited
  hub downloads keep HF auth only (augment_hf_env())

Λ.scan{
    python3 skills/ai-asset-pipeline/scripts/scan_local_gpu_deps.py --out /tmp/local-gpu-osv.json
  planned effective install (pins + constraints + pip dry-run transitives)
    ROOT=~/.local/share/ogs-local-gpu   # or OGS_LOCAL_GPU_ROOT
    python3 skills/ai-asset-pipeline/scripts/scan_local_gpu_deps.py \
      --scan-venvs --install-root "$ROOT" --out /tmp/local-gpu-osv-venvs.json
  real venvs on disk (everything each tool actually installed, including ComfyUI -r transitives)
    OGS_VERIFY_PIN_RESOLVE=1 python3 skills/ai-asset-pipeline/scripts/verify_local_gpu_pin_resolve.py
  pin existence / resolver smoke (no installs)}

M.coverage{Default: upstream-pins.json stacks, local-gpu-install-constraints.json,
    pip --dry-run --report transitives per tool
    (bundled ace_step omitted unless venvs/ace_step exists under the install root)
  --scan-venvs: pip freeze from venvs/_bootstrap/ and venvs/<tool>/ (post-install ground truth)
  Upstream slice: pinned repo requirements.txt / pyproject.toml at commits; only == pins queried (not >= minima)
  counts: distinct_vulnerabilities (CVE/GHSA/PYSEC alias merge) and osv_vuln_records (raw OSV objects)
  JSON includes pip_resolve_coverage when pip dry-run fails for a tool
    (incomplete transitive scan — not a silent fallback)}

P.fixforward{Andrew review @ 89b6ef4
  do not satisfy upstream pyproject.toml by downgrading to OSV-vulnerable pins
    (e.g. transformers==4.57.3, transformers==5.1.0, torch==2.7.1)
  keep D20 secure stack; adapt tools with reproducible checkout patches
    in local_gpu/install/upstream_compat.py (same pattern as CuMesh C++20 in extension_build.py)}

E.secure{transformers==5.27.1 → trellis2, comfyui, kimodo, qwen3_tts, stable_audio_3, …
    Kimodo/Qwen: relax pyproject metadata; Qwen: @check_model_inputs() → @check_model_inputs
  torch==2.14.1 + torchaudio==2.11.0 (cu126) → kimodo, qwen3_tts, stable_audio_3, trellis2, …
    Stable Audio: relax pyproject torch 2.7.1 pins to >=2.14.1 / >=2.11.0
  setuptools==84.1.0 → all tools at finalize; OSV-clean vs 82.x
  huggingface-hub==2.8.0 → global; Kimodo/Qwen per-venv finalize (no legacy hf-hub downgrade)}

P.finalize{finalize_tool_install raises ToolFinalizeError on pin mismatch or pip check failure
  allowlisted pip check lines (currently the bpy platform-tag diagnostic) dropped individually
  any remaining diagnostic still fails the install}

Φ.global{every tool at finalize_tool_install
  filelock 4.7.0 — OSV-clean vs 3.20.x; Python ≥3.11
  urllib3 2.8.1 — OSV-clean vs 2.6.3
  huggingface-hub 2.8.0 — works with transformers==5.27.1
  setuptools 84.1.0 — OSV-clean vs 82.0.1 (Andrew scan)
  pillow 13.0.0 — Latest PyPI; one moderate OSV until a fixed wheel ships}

P.per_tool{never put transformers, gradio, or opencv-python-headless in global_pins
  trellis2: transformers==5.27.1, opencv-python-headless==4.10.0.84 — TRELLIS + DINOv3 shim
  skintokens: numpy==1.26.4, opencv-python-headless==4.10.0.84
    — 4.12.x opencv needs numpy 2+; bpy needs numpy 1.x
  kimodo / qwen3_tts / stable_audio_3: transformers==5.27.1 — OSV-clean; upstream metadata patched at install
  comfyui: transformers==5.27.1 — Comfy stack}

R.ci{default pnpm run test:scripts does not hit OSV/GitHub/pip resolve
  set OGS_VERIFY_OSV_SCAN=1 or OGS_VERIFY_PIN_RESOLVE=1 locally}

M.fixes{89b6ef4+
  CuMesh C++17 in setup.py → patch_extension_tree_for_torch before TRELLIS CUDA extension builds
  SkinTokens opencv / numpy → opencv 4.10.0.84 + numpy 1.26.4 per-tool
  Broken venv reported ok → Finalize raises; setup_local_gpu.py marks tool failed
  ComfyUI re-downloaded weights → skip HF fetch when file exists; hardlink reuse
  bpy unsupported on zoto → pip check platform tag allowlisted; import smoke remains warning-only
  TRELLIS.2 dense/sparse attention → sdpa/sdpa when real flash-attn absent
    never install D20 flash_attn SDPA shim into trellis2
    remove marked and legacy unmarked (1336eb1) shim files only
  SkinTokens flash-attn → skip vulnerable 2.7.4.post1
    SDPA site-packages shims + tokenrig/skin_vae_model/miche patches; force sdpa attn
    shims never overwrite real flash-attn
  HF local routing → get_config_dict + PreTrainedModel.from_pretrained + get_cached_module_file (no Auto* wrap)
  CUDA extension reruns → untracked build/build/ + *.egg-info allowed
    managed paths include SkinTokens tokenrig/spec + Qwen modeling + TRELLIS sparse
  TRELLIS.2 RMBG / gated Hub loads → config/weights/dynamic modules route to models/hf_hub/* snapshots (incl. BiRefNet_config.py)
  Qwen3 RoPE / mask / _from_auto → Mimi-safe RoPE shim; inputs_embeds mask kwargs; strip nested _from_auto; accelerate 1.15.0
  Qwen3 speech-tokenizer weights → TF4→TF5 Mimi encoder WeightRenaming + self.decoder = None
  Qwen3 rotary inv_freq + TF5 cache= → non-persistent buffers lost/NaN after materialization
    and generate’s cache= ignored by Qwen past_key_values forwards → identical short “Thank you.” WAVs
    reinit_qwen3_rotary_embeddings + apply_qwen3_transformers_cache_alias; verify two sentences + Whisper
  SkinTokens diffusers LayerNorm → patch_skintokens_repo uses FP32LayerNorm alias
  OSV “installed” vs ace_step → theoretical install scan excludes bundled ACE-Step unless its venv is present
    use --scan-venvs for ground truth
  Kimodo Meta Llama gate → diagnose probes meta-llama/Meta-Llama-3-8B-Instruct
    no bypass — TEXT_ENCODER_MODE=api alternative}

Φ.cuda{zoto RTX 4090, Linux
  trellis2, comfyui, kimodo, qwen3_tts, stable_audio_3: CUDA 12.6 wheels (cu126; Comfy torch 2.16 from PyPI)
    min NVIDIA driver ≥ 535 (12.6 user-space); 550+ recommended
  skintokens: CUDA 12.6 wheels (cu126); ≥ 535
  host CUDA 12.4 driver OK for cu126 PyTorch wheels
  extension builds need gcc ≤ 13 (installer selects gcc-13 when default is newer)}

R.verify{re-install tools that received compatibility patches
  (rewrites checked-out pyproject.toml / Qwen sources under src/)}
    cd /path/to/D20
    git pull   # branch cursor/gpu-deps-security-scan-0954
    python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --install kimodo qwen3_tts stable_audio_3
    python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --diagnose

Λ.pins{per-venv pins (expect 5.27.1 / 2.14.1 / 84.1.0 where applicable)
    ROOT=~/.local/share/ogs-local-gpu
    $ROOT/venvs/kimodo/bin/python -c "import torch, transformers; print('kimodo', torch.__version__, transformers.__version__)"
    $ROOT/venvs/qwen3_tts/bin/python -c "import torch, transformers, qwen_tts; print('qwen', torch.__version__, transformers.__version__)"
    $ROOT/venvs/stable_audio_3/bin/python -c "import torch, transformers; print('sa3', torch.__version__, transformers.__version__)"
    python3 skills/ai-asset-pipeline/scripts/ogs_tool.py qwen3_tts tts --text "hello" --output /tmp/qwen.wav
    python3 skills/ai-asset-pipeline/scripts/ogs_tool.py stable_audio_3 sfx --prompt "whoosh" --output /tmp/sa.wav
    python3 skills/ai-asset-pipeline/scripts/ogs_tool.py kimodo motion --input /path/to/rigged.glb --prompt "walk" --output /tmp/motion.glb}

    python3 skills/ai-asset-pipeline/scripts/scan_local_gpu_deps.py --scan-venvs --install-root "$ROOT" --out /tmp/osv-venvs.json

R.sdpa{TRELLIS.2 may use SDPA instead of flash_attn on torch 2.14+ — expected}

M.unresolved{pillow 13.0.0 (all tools): GHSA-rr9w-vmjp-9cg9 — fixed in 13.1.0 per advisory
    PyPI still at 13.0.0 (2026-12-27); ImageMath edge case on untrusted mode-I TIFFs
  ComfyUI: upstream requirements.txt transitives; torch 2.16.0 OSV-clean; re-scan with --scan-venvs
  ACE-Step 1.5 bundled: separate venv; not a first-class install_tool
  Hunyuan3D 2.1: opt-in (OGS_ALLOW_HUNYUAN3D=1)}

P.nodowngrade{do not downgrade zoto environments that already run newer OSV-clean torch (e.g. ComfyUI 2.16.0)}
⟧
```
