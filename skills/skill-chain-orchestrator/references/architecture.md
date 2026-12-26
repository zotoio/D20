# Architecture — Skill Chains + Design Graph

## Goals

1. **Deterministic yet evolving** — a chain version + seed + memory snapshot fingerprints a run; evolution is append-only feedback into optimizer/steer memory.
2. **Jev bulk decisions** — Noul, Choice, Score, Box (+ images) via TypeSafe System One.
3. **LLM feed only** — cheap models (or deterministic templates) author candidates, rubrics, and compressed state.
4. **Token optimization** — yield tracking prunes low-signal questions and compresses state over time.
5. **Unconventional rubrics** — reuse scores/boxes/entropy for routing budgets with hard safeguards.
6. **High-end reserved** — Opus/Astra/etc. only for `qualitative_review` / `human_interaction` / `design_review`.

## Data flow

```
user intent + innovation + focus
            │
            ▼
   cheap LLM / deterministic feed ──► System One questions + state (+ assets)
            │
            ▼
        Jev (propose) ──► typed answers + confidence + usage
            │
            ▼
   code gates (act|ask_human|deny|abstain) + rubric reuse signals
            │
            ├─► advance 1024-node graph (entropy walk ⊕ Choice)
            ├─► load next D20 skill
            └─► optional high-end qualitative review
```

## 1024-node matrix

Nodes are cells in gameplay × aesthetics × features. Fractal structure is power-of-two clustering on each axis. Human steering is an overlay: it never mutates the seeded base weights in place; `withSteer` returns a new graph view with a new fingerprint.

## Evolution

`recordFeedback` updates per-question yield. Keys with repeated low confidence/act rate enter `pruneQuestionKeys`. `tokenBudgetMultiplier` (from innovation Score reuse) drives `compressState`. Next chain run with the same memory is still reproducible.
