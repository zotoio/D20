---
generated: 2026-12-30 01:00
sourceChecksum: "3954925293"
cruxLevel: 40
beforeTokens: 442
afterTokens: 461
reducedBy: -4%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# 1024-node design graph and human steering

```crux
⟦CRUX:design-graph.md
Ρ{1024-node design graph + human steering}

⊛P.internal{
  internal routing space only
  never present dimensions.json labels to the user
    as a fixed genre | starter-idea option list
  always elicit the user's own idea first
    (../game-director/references/elicitation.crux.md)
    before orienting on the graph
}

Π.matrix{
  first design graph: <plugin-root>/scripts/skill-chains/dimensions.json
  Gameplay types | 16 | Genre / verb families
  Aesthetics | 8 | Visual / mood languages
  Features | 8 | Mode / persistence packs
  16 × 8 × 8 = 1024 nodes
  nodes = cells in gameplay × aesthetics × features
  fractal structure = power-of-two clustering on each axis
}

R.edges{
  edges combine:
    local axis neighbors
    entropy-weighted fractal sibling jumps
    optional human steering (pins, forbids, reshape bias, edge boost/suppress)
  same seed → same graph fingerprint and walks
  walks apply novelty edge bias by default
    saturated default cells demoted
    (<plugin-root>/scripts/skill-chains/novelty-steer.mjs)
}

R.steer{
  persisted in local memory JSON (never secrets)
  overlay: never mutates seeded base weights in place
  withSteer returns a new graph view w/ a new fingerprint
}

Λ.cli{
  node <plugin-root>/scripts/skill-chains/cli.mjs graph --seed d20-graph-v1
  node <plugin-root>/scripts/skill-chains/cli.mjs walk --seed d20-graph-v1 --steps 5
  node <plugin-root>/scripts/skill-chains/cli.mjs steer --memory ./artifacts/chain-memory.json --pin 42 --reshape-gameplay 3
  node <plugin-root>/scripts/skill-chains/cli.mjs --help for flags
}
⟧
```
