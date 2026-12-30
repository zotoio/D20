---
generated: 2026-12-30 01:00
sourceChecksum: "833347671"
cruxLevel: 40
beforeTokens: 1250
afterTokens: 1206
reducedBy: 4%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Architecture — Skill Chains + Design Graph

```crux
⟦CRUX:architecture.md
Ρ{skill chains + design graph; run/inspect chain, LLM feed, model tiers, token use}

Π.runtime{
  shared code @ <plugin-root>/scripts/skill-chains/
    (not under this skill folder)
  import surface: <plugin-root>/scripts/skill-chains/index.mjs
}

Λ.cli{
  node <plugin-root>/scripts/skill-chains/cli.mjs graph --seed d20-graph-v1
  node <plugin-root>/scripts/skill-chains/cli.mjs walk --seed d20-graph-v1 --steps 5
  node <plugin-root>/scripts/skill-chains/cli.mjs run --chain game-production
  node <plugin-root>/scripts/skill-chains/cli.mjs run --chain game-production --feed ollama --feed-cache ./artifacts/feed-cache.json
  node <plugin-root>/scripts/skill-chains/cli.mjs run --chain game-production --feed deterministic
  node <plugin-root>/scripts/skill-chains/cli.mjs --help
    for commands, flags, environment variables
}

Π.chain{
  default: <plugin-root>/scripts/skill-chains/chains/game-production.chain.json
  Deterministic code:
    graph walk, gates, hashing, scaffolds, memory I/O, offline feed fallback
  Cheap LLM (built-in Ollama / OpenAI-compatible):
    candidates, rubrics, state drafts for Jev; cached for replay
  Jev System One:
    Noul / Choice / Score / Box (+ image assets) decisions
  High-end LLM:
    original design (short seed) + qualitative / human-interaction review
    never token-heavy feed
}

R.jev{
  Jev proposes; code promotes
  confidence gates: act | ask_human | deny | abstain
  Box act floor: confidence >= 0.3
    (BOX_MIN_CONF, matching splat-explode / presentation sandbox)
  fixture mode default (no API key)
  live mode (--live) requires TYPESAFE_API_KEY | JEV_API_KEY in env
    never CLI --api-key
  node skills/game-director/scripts/probe_credentials.mjs
    # includes TYPESAFE_API_KEY / JEV_API_KEY = SET|MISSING
}

P.sec{
  no new npm dependencies for the runtime (Node built-ins only)
  secrets only in env
  memory store refuses api_key / sk- shaped payloads
  Image / Box requests send TypeSafe-Danger-Zone-Images: true only when needed
    (dreamer-ready upstream — see references/gaps.crux.md)
  confirm before paid live Jev spend
}

R.goals{
  1. deterministic yet evolving:
     chain version + seed + memory snapshot fingerprints a run
     evolution = append-only feedback into optimizer/steer memory
  2. Jev bulk decisions: Noul, Choice, Score, Box (+ images) via TypeSafe System One
  3. LLM feed: built-in OpenAI-compatible / Ollama adapter
     authors candidates, rubrics, compressed state
     deterministic templates remain offline/test fallback
     feeds cached/recorded for replay
  4. token optimization: Jev + actual LLM feed usage tracked
     yield tracking prunes low-signal questions + compresses state over time
  5. unconventional rubrics: reuse scores/boxes/entropy for routing budgets
     w/ hard safeguards
  6. high-end for design + review:
     Opus/Astra/etc. for original_design (short authorship)
     + qualitative_review / human_interaction / design_review
     never token-heavy feed generation
  7. novelty-first: steer to novel variants | complete breaks
     from existing games / pop culture
}

Γ.flow{
  intent + innovation + focus
    → high-end original_design (short JSON seed, cached)
    → cheap LLM feed (Ollama/OpenAI-compatible, cached)
        → System One questions + state
      └ deterministic templates when --feed deterministic / no creds
    → Jev (propose) → typed answers + confidence + usage
    → code gates (act|ask_human|deny|abstain) + rubric reuse signals
        ├ advance 1024-node graph (entropy walk ⊕ Choice ⊕ novelty bias)
        ├ load next D20 skill
        └ optional high-end qualitative review
}

Λ.llm{
  OpenAI-compatible POST {baseURL}/chat/completions
    (Ollama default http://127.0.0.1:11434/v1)
  env: D20_LLM_PROVIDER,
    D20_LLM_BASE_URL / OPENAI_BASE_URL / OLLAMA_HOST,
    D20_LLM_API_KEY / OPENAI_API_KEY,
    D20_LLM_MODEL, D20_LLM_DESIGN_MODEL, D20_LLM_FEED_CACHE
  auto w/o credentials → deterministic templates (CI-safe)
  --feed ollama|openai|llm enables live feed
  cache key fingerprints model + role + draft
    replay skips network; keeps runs stable
}

Π.matrix{
  axes, edges, walks, human steering: references/design-graph.crux.md
}

Γ.evolution{
  recordFeedback updates per-question yield from Jev usage
  recordFeedUsage tracks actual LLM feed/design tokens
  keys w/ repeated low confidence/act rate → pruneQuestionKeys
  tokenBudgetMultiplier (innovation Score reuse + heavy feed pressure)
    → compressState
  next chain run w/ same memory + feed cache still reproducible
}
⟧
```
