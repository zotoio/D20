---
generated: 2026-12-30 01:00
sourceChecksum: "3102167799"
cruxLevel: 40
beforeTokens: 1204
afterTokens: 1061
reducedBy: 12%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# UniRig and Kimodo

```crux
⟦CRUX:unirig-and-kimodo.md
Ρ{UniRig auto-rig + Kimodo text-to-motion}

Κ{status:
  UniRig run start→finish on RTX 4090
  Kimodo installed + servers started; models ¬downloaded (licences need user yes)
  install both outside game folder, each own Python env; one GPU job at a time}

E.unirig{
  VAST-AI-Research/UniRig @ 6793c6640ff01c8fb389f3993434124bb43d2933
  https://github.com/VAST-AI-Research/UniRig
  CUDA, 8 GB GPU mem, Python 3.11; downloads 5.8 GB model files
}

Λ.unirig.install{
  worked on Linux inside UniRig folder:
  uv venv -p 3.11 && source .venv/bin/activate
  uv pip install torch==2.7.1 torchvision --index-url https://download.pytorch.org/whl/cu126
  grep -v flash_attn requirements.txt > work-requirements.txt && uv pip install -r work-requirements.txt psutil spconv-cu126
  uv pip install torch_scatter torch_cluster -f https://data.pyg.org/whl/torch-2.7.0+cu126.html
  uv pip install numpy==1.26.4
  flash_attn: ready-made file for Python 3.11, cu12, torch2.7
    from https://github.com/Dao-AILab/flash-attention/releases with --no-deps
    pick cxx11abiTRUE
}

P.unirig.traps{
  skin "Weights only load failed": newer PyTorch refuses Box in official file
    under import torch in run.py add torch.serialization.add_safe_globals([Box])
    ⊛ ¬switch the check off — it stops a bad file from running code
  extract.sh runs pip install psutil every time
    keep env active or it may reach system Python
  scripts print done even after error — check each output file exists before next step
}

Λ.unirig.rig{
  bash launch/inference/generate_skeleton.sh --input work/crab.glb --output work/crab_skeleton.fbx
  bash launch/inference/generate_skin.sh --input work/crab_skeleton.fbx --output work/crab_skin.fbx
  bash launch/inference/merge.sh --source work/crab_skin.fbx --target work/crab.glb --output work/crab_rigged.glb
}

⊛P.unirig.sec+licence{
  filenames can run commands: all 4 scripts in launch/inference/ pass args through eval
    confirmed w/ harmless test
    copy model to name w/ only letters, digits, _, -, ., / first
    plugin shell guard blocks other chars
  trusted files only: checkpoints use Python pickle (can run code when loaded)
    use only official ones
  licence: repo says MIT, but includes GPL-3.0 code from Michelangelo
    (src/model/parse_encoder.py imports it)
    using the tool does not put that licence on models you rig
    ¬ship UniRig ¬copy its code into a game
  check: bend each joint in Blender
    thin parts, cloth, touching limbs often wrong weights
    test giraffe: 44 bones, bent cleanly at neck, ~30s all 3 steps, <6 GB GPU
}

E.kimodo{
  nv-tlabs/kimodo @ e1c219c99b4b94ba48be1fb6a1cbc64ecee4c954
  https://github.com/nv-tlabs/kimodo
  developed on Linux; upstream says Windows works best w/ Docker
}

Λ.kimodo.gen{
  TEXT_ENCODER_DEVICE=cpu kimodo_gen "a tired guard turns around slowly" --output work/guard_turn --bvh --bvh_standard_tpose
}

R.kimodo{
  before install: CMake + C++ compiler
    uv pip install cmake ninja nodeenv covers all but compiler
    first kimodo_demo start downloads Node.js + builds viewer (~1 min)
  mem: ~17 GB GPU; TEXT_ENCODER_DEVICE=cpu → <3 GB GPU, plenty system RAM, slower
  ⊛ three licences — ask user before accepting any:
    code Apache-2.0
    weights NVIDIA Open Model License
    text model Meta Llama 3 — Hugging Face account + Meta approval
  Kimodo-SMPLX-RP-v1 = non-commercial research only
    keep default Kimodo-SOMA-RP-v1.2
    --bvh works only w/ SOMA models
  HF_TOKEN as env var; never on command line
  ⊛ open to network by default: kimodo_demo + kimodo_textencoder
    listen on every address w/o password
    confirmed settings below keep them on this computer
    the two names differ; wrong one does nothing
    start ONLY:
      SERVER_NAME=127.0.0.1 kimodo_demo
      GRADIO_SERVER_NAME=127.0.0.1 kimodo_textencoder
  into game: import BVH in Blender » move onto character skeleton
    » clean sliding feet » trim to loop » export GLB
    » follow in-place rules in SKILL.md
}
⟧
```
