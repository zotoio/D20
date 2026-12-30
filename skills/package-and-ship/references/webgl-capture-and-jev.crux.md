---
generated: 2026-12-30 01:00
sourceChecksum: "4060368049"
cruxLevel: 40
beforeTokens: 539
afterTokens: 528
reducedBy: 2%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Deterministic 60 fps WebGL Capture and Jev Visual-QA Gate

```crux
⟦CRUX:webgl-capture-and-jev.md
Ρ{Deterministic 60 fps WebGL capture + Jev visual-QA gate}
Κ{script paths relative to package-and-ship; run cmds from game project+prefix that folder}

Λ.capture{scripts/capture_webgl_60fps.mjs (d20-capture-webgl, MCP d20_capture_webgl)
 steps frames deterministically at 1080p60 in Playwright on real GPU (--enable-gpu, never SwiftShader)
 encodes H.264|NVENC MP4 w/ ffmpeg; optional --tilt-shift, --subtitles, --audio --loudnorm (-14 LUFS)
 extracts 4 keyframes (hero_closeup, wide_shot, action_frame, hud_frame) plus poster.png
 loopback URLs only; --dry-run|--mock for offline CI checks
}

Ω.jev{run cheap Jev visual-QA gate (d20-visual-qa --mode gameplay|MCP d20_visual_qa) at every live visual checkpoint (lighting lock, hero swap, playtest polish, intro video) before spending frontier tokens|waiting on manual review
 feed returned findings and fix_instructions back into build loop until pass: true: contact shadows, lighting contrast, foliage density, tilt-shift on wide shots and sweeps, zero UI/title edge clipping, 60 fps errors
 details: ../../ai-asset-pipeline/references/visual-qa-and-workflows.crux.md
}

Λ.script{
  # Capture 1080p60 + keyframes, then chain the Jev gameplay gate
  node scripts/capture_webgl_60fps.mjs \
    --url http://127.0.0.1:5188 --out artifacts/capture-60fps \
    --width 1920 --height 1080 --fps 60 --duration 12 \
    --tilt-shift --audio artifacts/audio/intro-mix.wav --loudnorm \
    --style-ref design/org1.jpg --run-qa

  # Jev gate alone on extracted keyframes (reads JEV_API_KEY from env)
  python3 ../ai-asset-pipeline/scripts/visual_qa_jev.py \
    --mode gameplay --style-ref design/org1.jpg \
    --frames-dir artifacts/capture-60fps/keyframes \
    --fps-report artifacts/capture-60fps/capture-report.json

  node scripts/capture_webgl_60fps.mjs --help
}
⟧
```
