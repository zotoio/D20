# UniRig and Kimodo

**Reviewed, not run.** These commands come from the upstream documentation and code at the pinned commits. The review machine had no NVIDIA GPU. Install both outside the game folder, each in its own Python environment, and run one GPU job at a time.

## UniRig: Automatic Rigging

[VAST-AI-Research/UniRig](https://github.com/VAST-AI-Research/UniRig) at `6793c6640ff01c8fb389f3993434124bb43d2933`. Needs CUDA, 8 GB of GPU memory and Python 3.11.

```bash
bash launch/inference/generate_skeleton.sh --input work/crab.glb --output work/crab_skeleton.fbx
bash launch/inference/generate_skin.sh --input work/crab_skeleton.fbx --output work/crab_skin.fbx
bash launch/inference/merge.sh --source work/crab_skin.fbx --target work/crab.glb --output work/crab_rigged.glb
```

- **File names can run commands.** All four scripts in `launch/inference/` pass their arguments through `eval`. We confirmed this with a harmless test. Copy the model to a name with only letters, digits, `_`, `-`, `.` and `/` first. The plugin's shell guard blocks other characters.
- **Trusted files only.** Its checkpoints use Python's pickle format, which can run code when loaded. Use only the official ones.
- **Licence:** the repository says MIT, but it includes GPL-3.0 code from Michelangelo (`src/model/parse_encoder.py` imports it). Using the tool does not put that licence on the models you rig. Do not ship UniRig or copy its code into a game.
- **Check the result:** bend each joint in Blender. Thin parts, cloth and touching limbs often get the wrong weights.

## Kimodo: Motion From Text

[nv-tlabs/kimodo](https://github.com/nv-tlabs/kimodo) at `e1c219c99b4b94ba48be1fb6a1cbc64ecee4c954`. Developed on Linux; upstream says Windows works best with Docker.

```bash
TEXT_ENCODER_DEVICE=cpu kimodo_gen "a tired guard turns around slowly" --output work/guard_turn --bvh --bvh_standard_tpose
```

- **Memory:** about 17 GB of GPU memory. With `TEXT_ENCODER_DEVICE=cpu` it uses under 3 GB, but needs plenty of system memory and is slower.
- **Three licences.** The code is Apache-2.0. The model weights use the NVIDIA Open Model License. The text model is Meta's Llama 3, which needs a Hugging Face account and Meta's approval. Ask the user before accepting any of them.
- **`Kimodo-SMPLX-RP-v1` is for non-commercial research only.** Keep the default `Kimodo-SOMA-RP-v1.2`. `--bvh` works only with the SOMA models.
- **Hugging Face token:** set `HF_TOKEN` as an environment variable. Never put it on the command line.
- **Open to the network by default.** `kimodo_demo` and `kimodo_textencoder` listen on every address without a password. Start them only like this:

```bash
SERVER_NAME=127.0.0.1 kimodo_demo
GRADIO_SERVER_NAME=127.0.0.1 kimodo_textencoder
```

- **Into the game:** import the BVH in Blender, move it onto the character's skeleton, clean up sliding feet, trim it to a loop, and export a GLB. Then follow the in-place rules in `SKILL.md`.
