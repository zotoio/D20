---
generated: 2026-12-30 01:00
sourceChecksum: "1129543672"
cruxLevel: 40
beforeTokens: 387
afterTokens: 431
reducedBy: -11%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Wiring into Game Director

```crux
⟦CRUX:director-wiring.md
Ρ{wire skill chain into game-director build + visual checkpoints}

Γ{
  1. after user-first elicitation
     (user's own idea + quick-win core loop in design/game-brief.md,
      novelty path recorded, never a canned starter concept)
     orient on graph (cli.mjs graph / walk)
     using intent, innovation, focus
     novelty edge bias on by default
  2. run game-production chain (fixture | live)
     S02b_novelty_gate forces clone-risk / novelty-path / break-strength
       decisions before the branch Choice
  3. when reuse signals set escalateQualitativeReview (incl. high clone-risk)
     call a high-end model for human-facing design review only
     ¬dump token-heavy generation onto Opus/Astra
     ¬spend art until novelty is cleared
  4. persist optimizer memory under artifacts/chain-memory.json
     so token use improves organically across sessions
  5. at every visual checkpoint
     (post-Blender <25k-tri hero GLB turntable
      | post-Playwright 60 fps WebGL capture)
     run cheap Jev automated visual-QA gate
       (../ai-asset-pipeline/scripts/visual_qa_jev.py
        / d20-visual-qa / MCP d20_visual_qa)
     before escalating to frontier qualitative review
  6. continue phase skills from game-director / d20-orchestrator as usual
}

Λ.script{
  node <plugin-root>/scripts/skill-chains/cli.mjs run --chain game-production --memory ./artifacts/chain-memory.json
  node <plugin-root>/scripts/skill-chains/cli.mjs --help for flags
}
⟧
```
