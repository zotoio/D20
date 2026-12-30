---
generated: 2026-12-30 01:00
sourceChecksum: "847189517"
cruxLevel: 40
beforeTokens: 739
afterTokens: 628
reducedBy: 15%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Grey-Box Rules: The Quick-Win Vertical Slice

```crux
⟦CRUX:greybox-rules.md
Ρ{Grey-box rules: quick-win vertical slice from user's own idea (Rung 1 / legacy stage 2 in game-director)}

Γ.strip{from the user's own idea, smallest playable core loop first
 one verb (single action the player performs repeatedly)
 one goal (winning|scoring in the first 30 seconds)
 one feedback moment (immediate visual/motion/sound reaction when the verb lands)
}

Λ.scaffold{3D browser game may scaffold structural harness
  node <engine-3d-threejs-dir>/scripts/scaffold_game.mjs ./my-game --greybox
}
P.fixture{reference case study / technical fixture only
 --greybox overlay placeholder runner rules (src/game/sim.ts) solely to demonstrate fixed-step simulation, ?grey, bot hooks, test hooks
 never treat|pitch that placeholder runner as the user's game concept
 immediately replace src/game/sim.ts (and settings.ts / look.ts) w/ user's one-verb, one-goal, one-feedback-moment core loop; keep decoupled structure
 Phaser, Godot, Bevy: same split w/ engine's own shapes
}

Γ.try_now{
 boxes, capsules, planes in flat colours that carry meaning: floor, walls, danger, reward; danger and reward colours for nothing else
 real sizes in metres: person 1.8 tall, door 1 x 2.1, step 0.3 high, car 4.5 x 1.8, running lane 2 to 3.5 wide; wrong scale ruins speed and jumps later
 first reward, then first danger at about 5 seconds; every run must include a real decision
 way to lose, way to win|score to beat, restart on one key in under a second
 live local URL, controls, one-line objective so the user can try it now
}

R.build{
 rules and pictures stay apart; rules file never imports renderer, reads a clock|calls Math.random(); exposes step(dt, input) and a list of events; picture and sound code reads them
 fixed step: 1/60 s, at most 0.1 s of catch-up after a stall
 seeded: same seed gives same level
 one settings file holds every tunable number, w/ units
 keep the grey look; when finished art arrives, leave grey version behind ?grey
}

Ω.checkpoint{share playable browser link+controls; multi-select refinement questions (+ optional free-text other) from what user notices in first try
 done when: playable end-to-end in the browser w/ one-key restart < 1 s, zero console errors, user has seen the "try it now" moment
}
⟧
```
