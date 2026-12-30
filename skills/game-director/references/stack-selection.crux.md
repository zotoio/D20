---
generated: 2026-12-30 01:00
sourceChecksum: "2834549968"
cruxLevel: 40
beforeTokens: 537
afterTokens: 572
reducedBy: -7%
confidence: 95%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Stack Selection

```crux
⟦CRUX:stack-selection.md
Ρ{use when the user's idea is settled and you must choose the engine and libraries, or check whether a library can run on this machine}

Γ.check{check the computer, then pick two to four libraries}
    node <this-skill-dir>/scripts/probe_hardware.mjs          # system, GPU memory, Blender, Node, pnpm
    node <this-skill-dir>/scripts/check_stack.mjs --list      # every library, with licence and hardware needs
    node <this-skill-dir>/scripts/check_stack.mjs rapier three.quarks weedsjs --commercial

R.pick{
 pick by the game: one library for the core action, one for the world, one for hits or light, and at most one unusual extra; the engine does not count; ask first whether a few lines of your own code would do
 tell the user what you left out and why, in one line
 check_stack prints STOP (cannot run here, or the picks clash), ASK (needs the user's yes: paid service, model licence, or running outside code), and WARN, plus the three version to use; do not download anything while a STOP or an unanswered ASK remains
 pass --commercial if the game might ever earn money; some models have their own licence, separate from the code
 the probe cannot see the player's device; set phone budgets from the brief}

R.engine{rule of thumb
 remote|shareable browser 2D → engine-2d-phaser (Phaser 4 + Tiled + Pixelorama)
 remote|shareable browser 3D → engine-3d-threejs (Three.js + Rapier/Jolt + three.quarks + Tone.js)
 desktop native, or deterministic video and cutscene rendering → engine-native-godot-bevy (Godot 4 with Jolt Physics, or Bevy for Rust ECS)
 find the specialist skill for each need in skill-routing.crux.md}

R.discipline{optional: gamedev-skills/awesome-gamedev-agent-skills has 82 Apache-2.0 engine, discipline and genre reference skills (Godot, Unity, Unreal, Bevy, Phaser, Three.js, Ebitengine, Defold, LÖVE, pygame, Roblox); reference individual discipline patterns when helpful, but do not install its router or overwrite AGENTS.md alongside Open Game Studio; game-director stays the single studio director}
⟧
```
