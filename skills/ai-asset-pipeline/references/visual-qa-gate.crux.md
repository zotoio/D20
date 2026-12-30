---
generated: 2026-12-30 01:00
sourceChecksum: "107052591"
cruxLevel: 40
beforeTokens: 353
afterTokens: 358
reducedBy: -1%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Jev Automated Visual-QA Gate (Mandatory)

```crux
⟦CRUX:visual-qa-gate.md
Ρ{Jev visual-QA gate; mandatory}
Κ{use=GLB+turntable exported | gameplay frames need checking}

⊛ run gate (scripts/visual_qa_jev.py, d20-visual-qa, MCP d20_visual_qa)
  after every GLB + turntable export
  before frontier tokens or manual review

R{compare turntable contact sheet vs locked style ref (e.g. org1.jpg); verify <25k tris
  JSON: pass, score, findings, fix_instructions
  flags: decimation holes/pinches, texture speckles, floating/unparented props, silhouette drift, off-palette materials
  pass=false → apply fix_instructions » re-run until green before frontier model or human review}

P{JEV_API_KEY from environment only; --dry-run | --mock in CI}

R.see{modes, rubric ids, exit codes, gameplay gate: visual-qa-and-workflows.crux.md
  evidence manifest + Jev checkpoints: ../../game-director/references/evidence-and-qa.crux.md}

    python3 <this-skill-dir>/scripts/visual_qa_jev.py \
      --mode asset --style-ref design/org1.jpg \
      --candidate turntable=artifacts/hero-assets/hero_unit/hero_unit_turntable_sheet.png \
      --glb artifacts/hero-assets/hero_unit/hero_unit_final.glb --max-tris 24999

R.help{--help for all options}
⟧
```
