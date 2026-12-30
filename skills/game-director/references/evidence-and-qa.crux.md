---
generated: 2026-12-30 01:00
sourceChecksum: "3416268293"
cruxLevel: 40
beforeTokens: 598
afterTokens: 580
reducedBy: 3%
confidence: 95%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Evidence Verification & Jev Visual-QA Checkpoints

```crux
⟦CRUX:evidence-and-qa.md
Ρ{use when visual checkpoint needs review (lighting lock, hero GLB swap, 60 fps gameplay, intro video), or before claiming a browser game is complete}

Γ.jev{before frontier tokens|manual visual review at ∀visual checkpoint (Stage 5 lighting lock, Stage 6 hero GLB|turntable swap, Stage 8 60 fps gameplay + intro video)→run cheap Jev visual-QA gate (ai-asset-pipeline/scripts/visual_qa_jev.py, d20-visual-qa, | MCP d20_visual_qa); reads JEV_API_KEY from env; CI: --dry-run|--mock}
    # Asset checkpoint (post-ComfyUI / TRELLIS.2 / Blender <25k-tri GLB + turntable)
    python3 ../ai-asset-pipeline/scripts/visual_qa_jev.py \
      --mode asset --style-ref design/org1.jpg \
      --candidate turntable=artifacts/hero-assets/hero/hero_turntable_sheet.png \
      --glb artifacts/hero-assets/hero/hero_final.glb

    # Live gameplay checkpoint (post-Playwright 60 fps WebGL capture)
    node ../package-and-ship/scripts/capture_webgl_60fps.mjs \
      --url http://127.0.0.1:5188 --out artifacts/capture-60fps \
      --style-ref design/org1.jpg --run-qa

R.jev{fix ∀item in fix_instructions; re-run until pass: true before escalating to frontier qualitative review|human sign-off}

Γ.manifest{before claiming browser game complete→declare expected viewport+state captures in artifacts/evidence.json (see references/evidence-manifest.crux.md); capture w/ ../package-and-ship/scripts/inspect_canvas.mjs; then verify coverage}
    python3 <this-skill-dir>/scripts/check_evidence.py ./my-game --manifest artifacts/evidence.json

Γ.aq{record 3 required profiles (low-end mobile, mid-range laptop, high-end Ultra); check vs release gate}
    node <this-skill-dir>/scripts/check_adaptive_gate.mjs artifacts/adaptive-quality-qa.json
    node <this-skill-dir>/scripts/check_adaptive_gate.mjs --print-template   # example matrix

Ω{exit 0=gate passes; exit 1 lists ∀failed check}
R.report{report what actually ran, observed metrics, controls, local URL|build artifact, remaining limitations; ¬substitute a completion claim for missing evidence}
⟧
```
