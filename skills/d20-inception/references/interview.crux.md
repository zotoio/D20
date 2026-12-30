---
generated: 2026-12-30 01:00
sourceChecksum: "1020741666"
cruxLevel: 40
beforeTokens: 694
afterTokens: 681
reducedBy: 2%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Inception interview

```crux
⟦CRUX:interview.md
Ρ{inception interview; /D20-inception or plan-a-game-with-specs before coding}

Κ.start{
  user supplies: detailed brief (fill gaps only) | rough idea | no idea yet
    (discovery interview derived from their own words)
  elicitation: ../game-director/references/elicitation.crux.md
  immediate quick-win w/o specs → keep using game-director
}

Γ.run{
  template path relative to plugin root (where plugin.json lives):
    skills/d20-inception/templates/d20-game-inception.template.yml
  1. load zoto-spec-inception from installed Spec System plugin
  2. use node <specPluginRoot>/scripts/spec-run.mjs for all its CLIs
     (no pnpm in the game repo)
     <specPluginRoot> = pluginRoot in JSON from scripts/ensure-spec-system.mjs
  3. pass --template w/ absolute path (plugin root + path above)
  4. optional seed brief from $ARGUMENTS | @file
  5. long interviews: --resume / --save-session
     (persistence.sessionArtifact in the template)
}

R.mode{
  classify: node <plugin-root>/scripts/classify-build-mode.mjs --text "<brief>"
    scores: scope, mechanic count+novelty, asset needs, audio needs,
      multiplayer, campaign length, platform targets
    Fast Track (0–4) | Staged (5–10) | Full Studio (11–18)
  mode note, confirmation Q, switch logging:
    ../game-director/references/build-modes.crux.md
  capture build_mode, mode_reason, mode_switch_history in brief + handoff
  log every mid-build escalation|de-escalation w/ reason
}

Π.ladder{
  1. Pitch (Rung 0: Elicitation)
     this: user-first interview (no canned concepts; multi-select + free-text other
       derived from user's words)
     later: game-director
  2. Grey box (Rung 1: Quick-win vertical slice)
     this: smallest playable browser loop (one verb, one goal, one feedback moment)
       + "try it now"
     later: greybox-and-feel
  3. Fun check (Rung 3: Objectives & clarity)
     this: success criteria + playtest check captured
     later: greybox-and-feel
  4. Game feel (Rung 2: Core loop feel)
     this: feel priorities + starter jsfxr feedback captured
     later: greybox-and-feel
  5–8. Content, art/audio, UX/mobile, polish/perf, intro video/release
     this: refinement-ladder execution guidance
       (Ultra 60 fps fallbacks, adaptive quality, adaptive audio, zoto intro,
        security scan, no Docker Hub publish)
     later: worlds-and-atmosphere, audio-and-music, package-and-ship, …
  source of truth for rungs: ../game-director/references/refinement-ladder.crux.md
}
⟧
```
