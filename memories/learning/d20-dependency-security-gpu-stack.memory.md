---
id: "8e010c7"
title: "D20 dependency security and GPU stack"
description: "Security scans cover planned installs, _bootstrap venv, and on-disk venv freezes; PR #10 merged PyTorch 2.16/2.14 fix-forward stacks; GPU pipeline follow-up fixes SkinTokens/TRELLIS.2/Qwen3-TTS/Stable Audio/Kimodo runtime gaps."
type: "learning"
strength: 1
created: 2026-12-27
modified: 2026-12-28
source: "d20-public-notes"
tags: [dependency-security, pytorch, comfyui, ace-step, trellis, gpu, snyk, local-gpu]
---

## Scan scope

- OSV scans must include **planned effective installs** (`scan_local_gpu_deps.py`), optional **`--scan-venvs`** (`pip freeze` per tool venv), and the **`venvs/_bootstrap`** Hugging Face helper (setuptools **84.1.0** pin).
- Count **`distinct_vulnerabilities`** (CVE/GHSA alias merge), not raw OSV record fan-out. Do not attribute ACE-Step advisory volume to tools that were not installed in the test root.
- Merge duplicate advisories; scan packages actually installed, not only lockfile names.

## Fix-forward GPU stack (post PR #10)

- **ComfyUI** stays on **torch 2.16.0** (OSV-clean on zoto). Other local-GPU tools use **torch 2.14.1+cu126** and **transformers 5.27.1** with checkout patches in `local_gpu/install/upstream_compat.py`.
- **Qwen3-TTS:** pin **accelerate 1.15.0** (CVE-2026-69112); default RoPE runtime shim; migrate stale `rope_type=linear`; skip Mimi `upsample=None`; HF routing via **get_config_dict** (never wrap Auto* — `_from_auto` clash).
- **SkinTokens:** bpy allowlist + scipy; LayerNorm→FP32LayerNorm; **do not** install flash-attn 2.7.4.post1 (GHSA-7g5w-pq96-8c5w) — SDPA `flash_attn_func` shim.
- **TRELLIS.2:** DINOv3 shims; dense+sparse **sdpa** when flash-attn missing (xformers 0.0.36 fmha broken without real mslk); install-patch sparse attention.
- **Installer reruns:** treat git `?? build/` (trailing slash) and `*.egg-info/` as benign; keep prior managed patch paths (incl. `modeling_qwen3_tts.py`) so stale edits migrate.
- **OSV scanner:** theoretical `installed` summary skips bundled **ace_step** unless `venvs/ace_step` exists; `--scan-venvs` remains authoritative on zoto.
- **Stable Audio 3:** rewrite gated conditioner repo ids to local `small-sfx` paths when loading offline snapshots.
- **Kimodo:** local generation needs **Meta Llama 3** Hugging Face access for LLM2Vec; diagnose/`ogs_tool` preflight reports this — use `TEXT_ENCODER_MODE=api` when Llama is unavailable (no license bypass).

## Unresolved / monitor

- **pillow 13.0.0 — GHSA-rr9w-vmjp-9cg9 (CVE-2026-137940):** advisory patched in **13.1.0**; PyPI still capped at **13.0.0** on 2026-12-27 — bump global pin to 13.1.0 once the wheel ships.
- **ComfyUI upstream transitives:** re-scan with `--scan-venvs` after installs.
- **ACE-Step 1.5 bundled:** separate optional venv; not part of default `setup_local_gpu.py` tools list.

## Hardware validation

- Re-validate on **Linux + RTX 4090** after installer/runtime changes: `setup_local_gpu.py --install` for affected tools, then `ogs_tool.py` smoke commands documented in `references/local-gpu-security.md`.