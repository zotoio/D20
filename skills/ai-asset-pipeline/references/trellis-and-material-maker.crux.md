---
generated: 2026-12-30 01:00
sourceChecksum: "691187442"
cruxLevel: 40
beforeTokens: 2073
afterTokens: 1881
reducedBy: 9%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Local 3D & PBR Texture Generation: TRELLIS, TRELLIS.2 & Material Maker

```crux
⟦CRUX:trellis-and-material-maker.md
Ρ{local 3D + PBR: TRELLIS, TRELLIS.2, Material Maker}
Κ{verified: microsoft/TRELLIS (193e0502, MIT), microsoft/TRELLIS.2 (75fbf018, MIT),
  RodZill4/material-maker (bc8ed144, MIT)}

    game-director/scripts/check_stack.mjs trellis-2 material-maker --commercial
  before downloading heavy CUDA models; wait until after the Stage 3 fun check

E.models{TRELLIS (microsoft/TRELLIS-image-large) | 193e0502 | 16 GB NVIDIA | Linux
    Textured GLB, 3D Gaussians, Radiance Fields
    rapid hero prop & creature base meshes from concept art
  TRELLIS.2 (microsoft/TRELLIS.2-4B) | 75fbf018 | 24 GB NVIDIA (zoto RTX 4090) | Linux
    Full PBR O-Voxel meshes (albedo, roughness, metallic, opacity) + UV/remeshing (CuMesh)
    production-grade PBR 3D assets & relighting-ready props}

P.licence{⊛ Critical Commercial License Check (Read Before Selling a Game!)
  Microsoft TRELLIS and TRELLIS.2 core code and model weights: MIT License
  setup.sh CUDA extensions carry separate, stricter licenses
  TRELLIS installs:
    NVlabs/nvdiffrast (NVIDIA Source Code License — non-commercial research only)
    JeffreyXiang/diffoctreerast (derived from Inria diff-gaussian-rasterization — non-commercial research only)
    modified nv-tlabs/FlexiCubes (NVIDIA Source Code License — non-commercial)
  TRELLIS.2 installs:
    NVlabs/nvdiffrast
    JeffreyXiang/nvdiffrec renderutils (package nvdiffrec_render — not the NVlabs training tree)
      NVIDIA Source Code License (non-commercial)
      trellis2_texturing.py / pbr_mesh_renderer.py import nvdiffrast.torch and nvdiffrec_render.light
    Hugging Face pipeline references Meta gated DINOv3 vision encoder (Meta DINOv3 License)
  Rule: show the user these sub-dependency terms before installing
    (check_stack.mjs flags model-license and commercial: check)
  commercial titles: verify export path avoids non-commercial renderers or obtain commercial licensing
    decimate/re-bake meshes in Blender before shipping
    (<= 30,000 tris for heroes, <= 5,000 tris for props, 1024x1024 textures)}

R.installer{scripts/setup_local_gpu.py with pins in references/upstream-pins.json
  shared root ~/.local/share/ogs-local-gpu (override only via OGS_LOCAL_GPU_ROOT)}

R.s1{1 match upstream CUDA install flags
  TRELLIS.2 setup.sh clones extensions into a work dir and runs pip install <path> --no-build-isolation
    so in-venv torch is visible
  never pip install git+… for nvdiffrast / nvdiffrec_render without that flag
    — setup.py exits with "Cannot compile … --no-build-isolation"}

R.s2{2 pre-install CUDA build deps (ninja, psutil, packaging, setuptools, wheel)
  before any --no-build-isolation extension or flash-attn
  missing psutil fails metadata generation; missing ninja warns during the wheel build
  prefer prebuilt flash-attn wheel (pip install … --only-binary=:all:) before compiling}

R.s3{3 keep large builds off /tmp tmpfs
  /tmp RAM-backed: pip hardlinking a built wheel into ~/.cache/pip raises [Errno 18] Invalid cross-device link
  point TMPDIR/TEMP/TMP at <install_root>/.build-tmp (same filesystem as pip cache / home)}

R.s4{4 pin the renderutils fork for nvdiffrec
  NVlabs/nvdiffrec is the training repo (no installable CUDA package)
  TRELLIS.2 imports nvdiffrec_render from JeffreyXiang/nvdiffrec @ renderutils (pinned in upstream-pins.json)}

R.s5{5 provide cmake via pip for Kimodo; do not require system cmake
  pip install cmake ninja into the tool venv
  prefer native binary at site-packages/cmake/data/bin on PATH
    (ahead of venv/bin/cmake, a Python console script that breaks under pip build isolation)
  install Kimodo with --no-build-isolation after preinstalling setuptools/pybind11
  build PATH with Path(py).absolute().parent (never resolve()):
    uv-managed venvs symlink bin/python to a shared cpython
  MotionCorrection needs system C++17 compiler (g++/c++) and Python development headers
    — warn if missing; do not sudo-install them}

R.s6{6 companion sparse decoder path
  pipeline.json names microsoft/TRELLIS-image-large/ckpts/ss_dec_conv3d_16l8_fp16
  Trellis2ImageTo3DPipeline.from_pretrained first probes <model_dir>/<that path>.{json,safetensors}
    and only then hits Hugging Face
  installer must place files under models/trellis2/TRELLIS.2-4B/microsoft/TRELLIS-image-large/ckpts/…
  --diagnose must check that runtime path (not only a flat ckpts/ drop)}

R.s7{7 resume without destruction
  reuse existing venvs when Python X.Y matches
    (do not compare absolute interpreter paths — uv vs system both report 3.11)
  never delete user venvs/models
  OGS_INSTALL_FORCE=1 means "reuse anyway", not "wipe and recreate"}

R.s8{8 isolate independent tools
  TRELLIS.2 / SkinTokens / Kimodo failure must not abort the others
  JSON result lists failed; process exits non-zero
  gated HF models (DINOv3, RMBG-2.0, Stable Audio 3 small-sfx) without HF_TOKEN are warnings, not hard stops
  do not accept licences on the user's behalf}

R.s9{9 sibling CUDA CLIs need torch first
  Kimodo's pyproject omits torch (NVIDIA container base supplies it)
  Qwen3-TTS / Stable Audio 3 expect CUDA wheels before editable install
  TRELLIS.2 pins transformers==5.27.1 (DINOv3),
    installs flash-attn==2.8.3.post2 from Dao-AILab cu12torch… release wheels,
    and writes ogs_trellis2_path.pth (upstream has no packaging metadata)
  SkinTokens uses the same flash-attn wheel matcher (2.8.3.post2)
  see references/local-gpu-security.crux.md for OSV notes and zoto smoke commands}

    python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --install trellis2 skintokens kimodo qwen3_tts stable_audio_3
    python3 skills/ai-asset-pipeline/scripts/setup_local_gpu.py --diagnose

P.sec{loopback Gradio only: GRADIO_SERVER_NAME=127.0.0.1 python3 app.py
    never pass --share (enforced by hooks/security-guard.mjs)
  TRELLIS.2 trellis2/pipelines/rembg/BiRefNet.py:10 loads ZhengPeng7/BiRefNet with trust_remote_code=True
  both repos call torch.hub.load('facebookresearch/dinov2', ...) (fetches & executes GitHub hub Python code)
  training/dataset utilities use weights_only=False (misc_ckpt) and pickle.load / np.load(..., allow_pickle=True)
  isolated Python venv outside the game repo; pin Hugging Face revisions
  only official Microsoft/Meta/BiRefNet inference checkpoints (never untrusted third-party .pt/.pkl files)}

E.mm{Material Maker (bc8ed144, MIT, Godot-based)
  seamless procedural PBR material graphs (.ptex -> albedo, normal, roughness, metallic, AO, height maps)
  headless CLI batch export into Three.js, Godot, Unity, Unreal, or Blender projects}

    material_maker --export -t "Godot 4" -o public/assets/textures/stone/ assets/materials/stone.ptex

P.mm{clean scan: 0 gitleaks, 0 OSV, 0 Semgrep findings; no telemetry
  untrusted .ptex: generator nodes evaluate Godot Expression.new().parse()/execute()
    (sandboxed to math/instance methods, no direct OS shell, but still only open trusted .ptex graphs)
  pasting an http* URL triggers an HTTP fetch (globals.gd:230)
  CLI website:<id> downloads graphs from materialmaker.org
  stick to local authored .ptex files in automated agent runs
  Windows CLI export quirk: start.gd:28 writes temporary %USERPROFILE%\Downloads\mm_cd.bat helper on Windows}
⟧
```
