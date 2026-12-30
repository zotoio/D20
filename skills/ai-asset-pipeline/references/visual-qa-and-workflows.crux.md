---
generated: 2026-12-30 01:00
sourceChecksum: "3873504324"
cruxLevel: 40
beforeTokens: 1930
afterTokens: 1735
reducedBy: 10%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# D20 One-Command Workflows & Jev Automated Visual-QA Gate

```crux
⟦CRUX:visual-qa-and-workflows.md
Ρ{D20 one-command workflows + Jev visual-QA gate}
Κ{three deterministic CLIs, also D20 MCP tools in mcp/d20_mcp_server.py
  hero asset → 1080p60 WebGL capture
  cheap TypeSafe Jev vision gate at every visual checkpoint
  before frontier tokens or manual review}

E.qa{CLI: python3 skills/ai-asset-pipeline/scripts/visual_qa_jev.py
    (or pnpm run d20:visual-qa ... / d20-visual-qa)
  MCP: d20_visual_qa
  Auth: JEV_API_KEY (or TYPESAFE_API_KEY fallback) strictly from env
    never CLI flags, never logged, stripped from children (hf_auth.strip_secret_env)
  pins jev-1.14.0 (remaps jev-latest for images/Box)
  TypeSafe-Danger-Zone-Images: true against POST https://api.typesafe.ai/v1/systemone}

R.asset{Mode A --mode asset: compare GLB turntable/contact sheet vs locked style ref (e.g. org1.jpg)
  optional deterministic <25k-tri GLB budget}
    python3 skills/ai-asset-pipeline/scripts/visual_qa_jev.py \
      --mode asset \
      --style-ref design/org1.jpg \
      --candidate turntable=artifacts/hero-assets/highland_hero/highland_hero_turntable_sheet.png \
      --glb artifacts/hero-assets/highland_hero/highland_hero_final.glb \
      --max-tris 24999
  mesh_decimation_clean — holes, non-manifold tears, pinched bevels, collapsed thin parts
  texture_clean — speckles, UV seam bleeding, blotchy baked noise
  props_grounded_parented — floating/unparented props, disconnected limbs, hovering base
  silhouette_matches_ref — silhouette/proportion drift vs locked style reference
  palette_material_match — off-palette colors or mismatched roughness/metallic
  overall_quality (score 0–3, ship floor >= 2) + primary_defect_box (box)
  deterministic GLB triangle budget (< 25,000 triangles)

R.gameplay{Mode B --mode gameplay: live Playwright WebGL frames
  (hero_closeup, wide_shot, action_frame, hud_frame)
  vs locked style ref and Ultra 60 fps visual rubric}
    python3 skills/ai-asset-pipeline/scripts/visual_qa_jev.py \
      --mode gameplay \
      --style-ref design/org1.jpg \
      --frames-dir artifacts/capture-60fps/keyframes \
      --fps-report artifacts/capture-60fps/capture-report.json
  style_palette_cohesion — palette/material cohesion vs style reference
  contact_shadows_grounded — crisp grounded contact shadows, no floating silhouettes
  lighting_contrast_readability — key/rim/fill contrast and figure-ground readability
  foliage_environment_density — balanced foliage and environment dressing
  tilt_shift_wide_shots — miniature tilt-shift DoF on wide shots/sweeps without blurring the hero
  ui_title_no_clipping — zero HUD, title, or subtitle edge clipping or overlap
  ultra_60fps_visual_bar (score 0–3, ship floor >= 2) + primary_defect_box (box)
  capture report: fps >= 60, zero console/page/network errors, software-GPU warning

E.json{ok, pass, mode, source, model, score, threshold, rubric_score, findings[], fix_instructions[]
  finding: id, severity, category, score, threshold, summary, fix
  example finding id mesh_decimation_clean severity error category mesh_decimation
    score 0.38 threshold 0.7
    summary "Mesh decimation artifacts detected (holes, tears, or pinched geometry)."
    fix "Raise TRELLIS.2/Blender decimate floor or add WeightedNormal + Weld cleanup in postprocess_glb.py, then re-export under 25k tris without collapsing thin limbs/edges."
  example scores: ok true, pass false, mode asset, source live, model jev-1.14.0,
    score 0.61, threshold 0.75, rubric_score 1.0}

R.exit{0 gate passed (or --dry-run valid)
  1 gate failed — read findings and fix_instructions and loop back into the build
  2 usage error, missing file, or missing JEV_API_KEY in live mode}

Λ.offline{
    python3 skills/ai-asset-pipeline/scripts/visual_qa_jev.py \
      --mode asset --style-ref design/org1.jpg --candidate sheet.png --dry-run
    python3 skills/ai-asset-pipeline/scripts/visual_qa_jev.py \
      --mode asset --style-ref design/org1.jpg --candidate sheet.png --mock --mock-verdict fail
  dry-run: validate images & emit redacted System One payload (zero network, no API key)
  mock: full scoring, findings, and exit codes offline}

E.hero{CLI: python3 skills/ai-asset-pipeline/scripts/hero_asset_build.py
    (or pnpm run d20:hero-asset ... / d20-hero-asset)
  MCP: d20_hero_asset_build}

Γ.hero{1 ComfyUI + optional .safetensors LoRA
    (--loras, --lora-preset, --workflow-template, or --concept-image)
  2 TRELLIS.2 image-to-3D GLB
  3 Blender 5.2.1 visible postprocess
    (<25k-tri GLB default 24500, hard cap 24999
     no-splash startup with register()/unregister()
     zero Cycles device enumeration
     temp_override(active_object, window, screen)
     Wayland wl_egl_window_destroy quit SIGSEGV salvage via ogs_done.json
     gltf-transform meshopt compression)
  4 multi-angle turntable + contact sheet
    (render_turntable.py EEVEE/Workbench — never Cycles enumeration
     composited into <id>_turntable_sheet.png)
  5 optional Jev asset visual-QA (--run-qa --style-ref design/org1.jpg)}

    python3 skills/ai-asset-pipeline/scripts/hero_asset_build.py \
      --project . \
      --id <asset_id> \
      --prompt "<subject and style from the user's brief>, studio turnaround" \
      --lora-preset <preset_id> \
      --loras design/hero_loras.json \
      --max-tris 24500 \
      --style-ref design/org1.jpg \
      --run-qa
  CLI syntax example only (reference case study — substitute the user's own asset ID, prompt, and style)
  --headless-blender only when no display; keep default --visible-blender on zoto
  --dry-run | --mock for zero-GPU CI

E.capture{CLI: node skills/package-and-ship/scripts/capture_webgl_60fps.mjs
    (or pnpm run d20:capture-webgl ... / d20-capture-webgl)
  MCP: d20_capture_webgl}

R.capture{fixed-step WebGL on real GPU Chromium (--enable-gpu --ignore-gpu-blocklist, never SwiftShader)
  1080p60 H.264 MP4 via ffmpeg
    (optional --nvenc, --tilt-shift, --subtitles burn/soft-mux, --audio + --loudnorm -14 LUFS)
  4 canonical Jev keyframes: hero_closeup.png, wide_shot.png, action_frame.png, hud_frame.png + poster.png
  optional chain into d20-visual-qa --mode gameplay}

    node skills/package-and-ship/scripts/capture_webgl_60fps.mjs \
      --url http://127.0.0.1:5188 \
      --out artifacts/capture-60fps \
      --width 1920 --height 1080 --fps 60 --duration 12 \
      --tilt-shift \
      --audio artifacts/audio/intro-mix.wav --loudnorm \
      --subtitles artifacts/intro.srt --subtitles-mode burn \
      --style-ref design/org1.jpg \
      --run-qa

P.capture{loopback URLs only (127.0.0.1, localhost, [::1])
  all host secrets stripped before ffmpeg or Playwright
  --dry-run | --mock for offline CI}
⟧
```
