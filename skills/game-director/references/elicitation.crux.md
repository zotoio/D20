---
generated: 2026-12-30 01:00
sourceChecksum: "4084484447"
cruxLevel: 40
beforeTokens: 815
afterTokens: 745
reducedBy: 9%
confidence: 95%
---

> [!IMPORTANT]
> Generated file - do not edit!

# User-First Elicitation & Quick-Win Contract

```crux
⟦CRUX:elicitation.md
Ρ{use when user has ¬stated a game idea, idea is vague, or pitch→smallest playable core loop}
P.⊛{Never propose, invent, or default to a canned example game concept, starter template concept, or fixed genre or idea option list}

Γ.steps{
 1 ⊛ elicit user's own idea first; ask what they want to make, feel, explore, or avoid, in their own words; skip only questions their prompt already answered
 2 if ¬idea yet→discover from their interests, feelings, references, or constraints:
   first open prompt (mood, activity, world, memory, constraint, or media feeling they care about)
   once they share anything→multiple-choice questions with multi-select allowed + optional free-text other; ∀option generated from what user already said; ¬fixed genre list|pre-baked concept menu
   iterate briefly until user states own idea in one sentence
 3 only after user stated own idea→consult references/genre-catalog.crux.md (internal vocabulary + reference case studies only; never shown as a starting-idea menu) + references/novelty-and-tropes.crux.md to sharpen mechanics + steer away from stock clones|pop-culture reskins; user Avoid lists + explicit homage requests override; otherwise novelty wins
 4 ¬use bundled example games as starting ideas; structural refs (e.g. --greybox overlay | procedural-levels/assets/example-tiles.json) labelled reference case studies / technical fixtures only; replace any placeholder rule with user's own core loop immediately
 5 quick-win contract before building: smallest playable core loop
   one verb: single primary player action
   one goal: success|higher score in first 30 seconds
   one feedback moment: immediate visual, audio, or motion payoff when verb lands
   default surface for fastest "try it now" = playable browser vertical slice, unless user chose another engine|surface
 6 record concisely in design/game-brief.md:
   User's pitch (1 sentence in user's own words)
   Quick-win core loop: Verb: [...] | Goal: [...] | Feedback moment: [...]
   Novelty path: variant | break | hostile homage + trope debts kept on purpose + staples inverted|removed
   Core loop contract: Player does [verb] to achieve [objective] while [pressure] creates risk; success gives [reward], failure causes [cost/retry].
   Build mode, reason & switch history (build_mode: fast-track|staged|full-studio, mode_reason, mode_switch_history; see build-modes.crux.md)
   Current refinement rung & non-goals / Avoid list (explicit removals always win)}

R.progress{substantial builds→keep artifacts/game-progress.md current (intent, decisions, completed rungs, user choices at checkpoints, pending asset jobs, open defects, next step) so work survives compaction|multi-session handoffs}
⟧
```
