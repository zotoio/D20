---
generated: 2026-12-30 01:00
sourceChecksum: "3933213480"
cruxLevel: 40
beforeTokens: 252
afterTokens: 280
reducedBy: -11%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Novelty gate

```crux
⟦CRUX:novelty-gate.md
Ρ{novelty gate; clone risk before design branch or art spend}

⊛R.standing{
  always bias walks + Jev feeds toward
    novel variants | complete breaks
    from existing games and pop culture
  (../game-director/references/novelty-and-tropes.crux.md;
   runtime <plugin-root>/scripts/skill-chains/novelty-steer.mjs)
  saturated default cells are demoted
}

R.gate{
  chain step S02b_novelty_gate forces
    clone-risk (Noul), novelty-path (Choice), break-strength (Score)
    decisions before the branch Choice
  Clone-risk Noul >= 0.7 → deny: no auto-act toward production art
  Clone-risk Noul >= 0.45 → ask_human, escalate qualitative review
  Break / innovation Score < 1.5 → escalate qualitative review
  high clone-risk Noul | low break Score
    → escalate qualitative (high-end) review | re-walk the graph
  ⊛ do not proceed to art spend until novelty is cleared
}
⟧
```
