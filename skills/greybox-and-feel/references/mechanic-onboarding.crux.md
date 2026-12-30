---
generated: 2026-12-30 01:00
sourceChecksum: "3516445158"
cruxLevel: 40
beforeTokens: 644
afterTokens: 628
reducedBy: 2%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Mechanic Onboarding & Always-Available Help

```crux
⟦CRUX:mechanic-onboarding.md
Ρ{Mechanic onboarding+always-available help; mechanic added|unlocked, or before any build mode calls a game done}
P.required{required in every mode; shared pass criteria+evidence: ../game-director/references/production-gates.crux.md}
P.fast_track{Fast Track skips separate grey-box staging — go straight to polished playable build — but do not skip this rule or any release gate}
R.scope{every mechanic — environment management, guns/weapons, tools, movement, and any mechanic unlocked later — must teach itself cleanly in play and stay documented on demand}

Γ.showhow{
 trigger one focused show-how signpost when mechanic first enters play|unlocks later
 advance on real player input/events (never dump a wall of text|auto-advance before the player actually performs the action)
 skippable at any time (Skip control|dismiss action) without blocking gameplay
 re-offers on struggle — gently re-surface if player repeatedly fails|sits idle past the struggle threshold
}

Γ.codex{persistent Help Codex reachable everywhere
 Desktop: integrated button + H / ? / F1 shortcut
 Touch / mobile: >= 44×44px safe-area-aware launcher button (touch-action: manipulation)
 Gamepad: Select button toggle
 unlocked mechanics w/ live device-matched glyphs, animated pictograms (paused under prefers-reduced-motion), Replay tutorial; locked mechanics render as silhouettes
 pauses gameplay while open; dismisses cleanly (tap outside, X, Esc, or the same key); never intercepts input once closed
}

E.guidance{reuse|mirror @demos/guidance in zotoio/D20-games (packages/guidance)
 defineMechanic(def) — validates and freezes mechanic descriptors (id, title, verb, steps, unlockedWhen, triggerWhen, struggleWhen, pictogram, controls)
 GuidanceDirector<Ctx> — pure state machine (locked → unlocked → active → mastered, plus skipped), persisted under d20.guidance.<gameId>.v1 w/ strict Zod validation
 GuidanceCoachView<Ctx> — non-blocking interactive signpost w/ step pips, live glyph, Skip button, struggle re-offer chip
 HelpCodex<Ctx> — accessible dialog (role="dialog", aria-modal="true", focus trap) and safe-area launcher
 InputDeviceDetector & createPictogram — detects keyboard / touch / gamepad; CSP-safe SVG pictograms (zero innerHTML)
}
⟧
```
