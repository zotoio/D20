---
generated: 2026-12-30 01:00
sourceChecksum: "3140495368"
cruxLevel: 40
beforeTokens: 3427
afterTokens: 2987
reducedBy: 13%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# ComfyUI LoRA Pipeline & Custom Art-Bible Training

```crux
⟦CRUX:lora-pipeline.md
Ρ{ComfyUI LoRA pipeline + custom art-bible training}
Κ{consistent game art direction, character/prop sheets, 3D-ready studio turntables ahead of TRELLIS.2
  strict .safetensors-only, base-checkpoint compatibility, license/provenance guardrails}

P.safetensors{⊛ .safetensors only — legacy pickle formats are forbidden
  every LoRA in a ComfyUI workflow, production-handoff.json, batch-manifest.json,
    or <install_root>/src/comfyui/models/loras/ MUST end in .safetensors
  legacy pickle (.ckpt, .pt, .pth, .bin, .pkl, .pickle, .joblib) rejected at validation
    (local_gpu/lora.py, manifest.py, handoff.py)
    flagged by setup_local_gpu.py --diagnose
    caught on edit by hooks/post-edit-check.mjs
  never torch.load(..., weights_only=False) or Python pickle on LoRA weights
  inspect metadata with header-only parsing:
    python3 skills/ai-asset-pipeline/scripts/lora_workflow.py inspect-safetensors /path/to/my_style.safetensors}

P.provenance{⊛ every LoRA entry in production-handoff.json or batch-manifest.json MUST include a provenance object
  Hugging Face (source: "huggingface"): hf_repo (owner/repo), revision (40-char commit SHA, never main),
    base_model_version, license, optional sha256 / url
  local_trained: base_model_version, license, training_run (or sha256 of the .safetensors file),
    optional dataset_frames / trainer / trainer_commit
  batch runner aggregates used LoRAs into batch-result.json (lora_provenance)
    and includes workflow_template, lora_preset, and loras in stage cache fingerprints
    python3 skills/ai-asset-pipeline/scripts/lora_workflow.py provenance-table --manifest batch.json
  export Markdown table for game README.md or asset report}

P.license{LoRA inherits license constraints of the base checkpoint it runs on
    (and any model whose outputs were used to train it)
  commercial-friendly: FLUX.2 klein 4B (Apache-2.0), Z-Image-Turbo (Apache-2.0),
    SDXL 1.0 (CreativeML OpenRAIL++-M), FLUX.1-schnell (Apache-2.0)
  FLUX.1-dev: FLUX.1-dev Non-Commercial License
    confirm terms with user before downloading or using flux1-dev LoRAs in commercial titles
    never mix non-commercial LoRA weights silently into a commercial project}

P.local{all LoRA inference locally via ComfyUI (127.0.0.1:8188)
  optional trainers (ostris/ai-toolkit, kohya-ss/sd-scripts) via headless CLI by default
  never expose training Web UIs on 0.0.0.0 or Gradio --share
  always save strictly as .safetensors (--save_model_as=safetensors)}

E.templates{skills/ai-asset-pipeline/local_gpu/comfy_workflows/
  flux_lora_concept.api.json | flux2_klein (FLUX.2 klein 4B + Qwen3 4B) | LoraLoaderModelOnly | strength_model
    stylized 2D concepts, prop/character sheets, palette-locked lookdev
  sdxl_lora_concept.api.json | sdxl (SDXL 1.0 checkpoint) | LoraLoader | strength_model + strength_clip
    SDXL style/pixel/cel LoRAs needing CLIP + UNet adaptation
  turntable_lora_sheet.api.json | flux2_klein (FLUX.2 klein 4B) | LoraLoaderModelOnly | strength_model
    isolated orthographic 3D-ready studio turntables on flat neutral backdrop before TRELLIS.2
  concept_z_image.api.json | z_image_turbo | LoraLoaderModelOnly (injected) | strength_model
    fast Apache-2.0 concept drafts with Z-Image-compatible LoRAs
  style_flux_klein.api.json | flux2_klein | LoraLoaderModelOnly (injected) | strength_model
    style edits and texture refinement with stacked LoRAs}

R.compat{local_gpu/lora.py
  LoRA base_model (flux2_klein, flux1, z_image_turbo, sdxl) MUST match workflow template checkpoint family
  cross-architecture stacks (e.g. sdxl LoRA into flux_lora_concept.api.json) fail validation before GPU submission
  inject_lora_stack() strips template placeholders, chains 1–N LoraLoader / LoraLoaderModelOnly
    sequentially off base UNETLoader / CheckpointLoaderSimple (and CLIPLoader when LoraLoader is used)
    rewires all downstream MODEL and CLIP inputs (e.g. KSampler, CLIPTextEncode)
    appends deduplicated trigger_words to the positive prompt
  stacking cap: 1–3 LoRAs; combined strength_model around 0.9–1.35
    to avoid fried textures or geometry drift (especially before TRELLIS.2)}

R.presets{references/lora-presets.json}
    python3 skills/ai-asset-pipeline/scripts/lora_workflow.py list-presets

E.presets{
  wool_felt_diorama | needle-felted wool, miniature stop-motion diorama, handmade stitch seams
    flux_lora_concept.api.json | LoraLoaderModelOnly, 0.65–0.85
    avoid flat plastic/glossy noise; pairs with studio_turntable_3d at 0.55–0.70
  low_poly_handpainted | faceted low-poly, painterly diffuse brushwork, baked bevel highlights
    flux_lora_concept.api.json | LoraLoaderModelOnly, 0.60–0.85
    readable web/mobile silhouettes and stylized 3D props
  cel_shaded_ink | crisp ink linework, stepped 2–3 tone cel shading, graphic poster palette
    sdxl_lora_concept.api.json | LoraLoader (model 0.70–0.90, clip 0.65–0.85)
    keep ink outlines restrained on turntable_lora_sheet.api.json so TRELLIS.2 albedo stays clean
  pixel_art_crisp | nearest-neighbor pixel clusters, limited retro palette, zero anti-alias haze
    sdxl_lora_concept.api.json | LoraLoader (model 0.75–0.95, clip 0.70–0.90)
    follow with scripts/grid_slice.py and nearest-neighbor downscale to native sprite size
  studio_turntable_3d | flat neutral backdrop, diffuse studio lighting, clean silhouette for TRELLIS.2
    turntable_lora_sheet.api.json | LoraLoaderModelOnly, 0.55–0.80
    stack after style LoRA (style 0.65 + turntable 0.60) before image_to_3d
  bespoke_art_bible | custom project LoRA trained on 10–20 approved game concept frames
    flux_lora_concept.api.json | LoraLoaderModelOnly, 0.70–0.90
    cohesive palette, materials, and silhouette grammar across an entire game}

R.preset_scope{presets provide prompt framing, stacking guidance, strength defaults, and training recipes
  they do not hardcode unverified third-party weight downloads
  supply pinned .safetensors (Hugging Face with verified 40-char commit SHA, or locally trained) in handoff/manifest}

R.handoff{production-handoff.json: project-wide art direction + per-asset overrides}

E.handoff.json{
    {
      "schema_version": "1",
      "project_name": "felt-automata",
      "preset": "standard",
      "approved_by_user": true,
      "art_direction": {
        "lora_preset": "wool_felt_diorama",
        "loras": [
          {
            "name": "styles/felt_bible_v1.safetensors",
            "base_model": "flux2_klein",
            "loader": "LoraLoaderModelOnly",
            "strength_model": 0.75,
            "trigger_words": ["felt_bible_v1", "needle-felted wool diorama"],
            "provenance": {
              "source": "local_trained",
              "base_model_version": "FLUX.2-klein-4B (Apache-2.0)",
              "license": "Project-Internal / CC0-dataset",
              "training_run": "ai-toolkit-2026-12-felt-v1",
              "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
              "dataset_frames": 16
            }
          }
        ]
      },
      "asset_requests": [
        {
          "id": "lantern_golem",
          "kind": "prop_3d",
          "prompt": "brass clockwork lantern golem with stitched wool cloak",
          "workflow_template": "turntable_lora_sheet",
          "loras": [
            {
              "name": "utility/studio_turntable_flux2.safetensors",
              "base_model": "flux2_klein",
              "loader": "LoraLoaderModelOnly",
              "strength_model": 0.6,
              "trigger_words": ["3d studio turnaround", "flat neutral backdrop"],
              "provenance": {
                "source": "huggingface",
                "hf_repo": "example-org/flux2-studio-turntable-lora",
                "revision": "1111111111111111111111111111111111111111",
                "base_model_version": "FLUX.2-klein-4B (Apache-2.0)",
                "license": "Apache-2.0"
              }
            }
          ]
        }
      ]
    }
}

R.compile{compile_handoff_to_batch() or D20 MCP d20_handoff_compile
  project-level art_direction.loras stacked first; item-level loras append after
  (de-duplicated by name; item strengths override project defaults)
  examples/batch-lora-demo.mock.json = runnable mock batch}

    python3 skills/ai-asset-pipeline/scripts/lora_workflow.py validate \
      --manifest skills/ai-asset-pipeline/examples/batch-lora-demo.mock.json
  validate: .safetensors, base model match, provenance, optional disk files

    python3 skills/ai-asset-pipeline/scripts/lora_workflow.py build-workflow \
      --template turntable_lora_sheet \
      --preset wool_felt_diorama \
      --positive "clockwork lantern beetle with stitched wool shell" \
      --loras loras.json \
      --out .ogs-cache/lantern_beetle.api.json
  compile ready-to-submit ComfyUI API JSON with stacked LoRAs and preset framing

R.train{lightweight art-bible LoRA from 10–20 approved concept frames
  (human-painted, Blender-rendered, or curated lookdev stills)
  two security-reviewed pinned trainers; see references/upstream-pins.json under lora_trainers}

E.trainers{ostris/ai-toolkit | 0ac1c820c2c52ee21a0244e5e17569b06ad0b92d | MIT
    FLUX.2 klein / FLUX.1 / SDXL / Z-Image LoRAs from 10–20 images; YAML (python3 run.py config.yml)
    native .safetensors; push_to_hub: false; DISABLE_TELEMETRY=YES
  kohya-ss/sd-scripts | 88ff6b5391e89822d0463df8769591273d0d28b1 (v0.13.1) | Apache-2.0
    headless SDXL (sdxl_train_network.py) and FLUX (flux_train_network.py)
    --run_control JSON status and Post-Hoc EMA
    mandatory --save_model_as=safetensors (non-safetensors blocked by hooks/lib/shell-rules.mjs)}

R.dataset{1 collect 10–20 cohesive PNG/WebP frames (1024x1024 or mixed aspect buckets)
    covering hero materials, lighting, palette, and silhouette language
    never include third-party copyrighted franchise art or unlicensed scrapes
  2 matching .txt caption beside every image (frame_01.png + frame_01.txt)
    beginning with a unique rare trigger token (e.g. d20_feltworld_v1)
    then concise factual description of the subject only
    omit constant art style so the LoRA absorbs the style into the trigger token
  3 generate starter config or CLI command with lora_workflow.py}

    python3 skills/ai-asset-pipeline/scripts/lora_workflow.py train-config \
      --trainer ai-toolkit \
      --name d20_feltworld_v1 \
      --base-model flux2_klein \
      --dataset ./design/art-bible-frames \
      --trigger d20_feltworld_v1 \
      --steps 1200 \
      --rank 16 \
      --out .ogs-cache/train_feltworld.yml
  Option A: ostris/ai-toolkit YAML config (MIT, headless CLI)

    python3 skills/ai-asset-pipeline/scripts/lora_workflow.py train-config \
      --trainer sd-scripts \
      --name d20_feltworld_v1 \
      --base-model sdxl \
      --dataset ./design/art-bible-frames \
      --trigger d20_feltworld_v1 \
      --steps 1200 \
      --rank 16
  Option B: kohya-ss/sd-scripts headless command (Apache-2.0, v0.13.1)

R.post{1 copy resulting .safetensors into <install_root>/src/comfyui/models/loras/styles/ (ComfyUI models/loras/)
  2 inspect header and compute SHA-256:
    python3 skills/ai-asset-pipeline/scripts/lora_workflow.py inspect-safetensors --sha256 \
      ~/.local/share/ogs-local-gpu/src/comfyui/models/loras/styles/d20_feltworld_v1.safetensors
  3 record source: "local_trained", base_model_version, license, training_run, dataset_frames, and sha256
    in production-handoff.json / batch-manifest.json
  4 smoke-test 3–4 prompts at strengths 0.6, 0.75, and 0.9
    plus one turntable_lora_sheet.api.json → TRELLIS.2 prop
    to verify silhouettes stay clean before a full batch}
⟧
```
