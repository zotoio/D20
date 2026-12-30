---
generated: 2026-12-30 01:00
sourceChecksum: "2831960755"
cruxLevel: 40
beforeTokens: 264
afterTokens: 332
reducedBy: -26%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Unconventional Metric & Rubric Reuse

```crux
⟦CRUX:unconventional-rubrics.md
Ρ{unconventional metric + rubric reuse; scores, boxes, entropy → routing + budgets}

R{
  signals keep original System One meaning AND drive secondary controls
  quality safeguards always win
}

Π.reuse{
  Score innovation_fit:
    orig: rubric fit to innovation
    reuse: token budget multiplier (0.75–1.35); skill priority boost
    safeguard: low confidence → flag; do not auto-publish
  Box focus_box:
    orig: where to look in a capture
    reuse: attention tax (fewer next questions); crop hint for lookdev
    safeguard: ignore box when confidence < 0.3
  Choice entropy:
    orig: distribution over options
    reuse: escalate to high-end qualitative review
      when entropy high / confidence low
    safeguard: escalation is review-only, not generation
  Noul phase_ready:
    orig: stage exit yes/no
    reuse: soft-prune downstream chain edges when not ready
    safeguard: still ask_human / deny via gates
      never silent skip of safety
}

Λ.impl{
  <plugin-root>/scripts/skill-chains/rubric-reuse.mjs
  + token-optimizer.mjs
}
⟧
```
