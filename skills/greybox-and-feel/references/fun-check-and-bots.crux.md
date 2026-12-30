---
generated: 2026-12-30 01:00
sourceChecksum: "726126143"
cruxLevel: 40
beforeTokens: 636
afterTokens: 547
reducedBy: 14%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Fairness Bots and the Fun Check

```crux
⟦CRUX:fun-check-and-bots.md
Ρ{Fairness bots+fun check; unfair|too easy|too hard|boring; user decides if loop is fun (Rung 3: Objectives & Clarity / legacy stage 3)}

Γ.bots{three simple players, 40 seeds each
 idle: doing nothing → loses almost every run
 careful: taking the free way → wins almost every run with few hits
 greedy: chasing every reward → sometimes wins with a higher score, sometimes does worse
 failed gate prints what to change
 bots show fair + real risk; they cannot show that it is fun
 no ending → surviving a set time counts as a win
}

Λ.bots{
  node <this-skill-dir>/scripts/run_bots.mjs <rules-module> [--seeds 40] [--max-seconds 240] [--json]
  node <this-skill-dir>/scripts/run_bots.mjs src/game/sim.ts
  node <this-skill-dir>/scripts/run_bots.mjs --help
 exit: 0 balanced; 1 a gate failed; 2 bad usage|module
 rules module must export:
  createSim(seed) returning { over: "" | "win" | "lose", score, hits, step(dt, input) }
  bots w/ idle(sim), careful(sim), greedy(sim), each returning the input for step()
 TypeScript rules need Node 22.18 or later and .ts import extensions
}

Γ.fun{user decides; stop here
 give link+controls; play three quick rounds
 ask: did you want a fourth? + multi-select refinement options (+ optional free-text other) from their rounds (clarity, stakes, pacing, controls)
 Yes → next refinement rung
 Not sure|no → which moment was dull; change one rule; keep playable; play again. Levers: sooner first danger, reward that needs a risk, faster start, clearer reason for each loss
 "It looks plain": expected; do not fix a dull game with textures
 after three rounds of changes without a yes: multi-select from what worked|fell flat + free-text other; which part of their core verb|goal to reshape; never substitute a canned example game concept
 nobody to play → say so, report bot results, mark fun check as not done in artifacts/game-progress.md; do not mark it as passed yourself
}
⟧
```
