---
generated: 2026-12-30 01:00
sourceChecksum: "3060569124"
cruxLevel: 40
beforeTokens: 699
afterTokens: 713
reducedBy: -2%
confidence: 95%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Studio Roles for Split Work

```crux
⟦CRUX:studio-roles.md
Ρ{use when a job is large enough to share between agents, or as a checklist of viewpoints when one agent does everything; role ideas adapted from Donchitos/Claude-Code-Game-Studios (https://github.com/Donchitos/Claude-Code-Game-Studios) and seeconever/game-studio (https://github.com/seeconever/game-studio), both MIT}

E.modes{
 Fast Track (fast-track): one agent executes end-to-end straight to a polished, playable build (skips separate grey-box and early ladder rungs; passes all release gates)
 Staged (staged): stages 1 to 4 stay on one agent (splitting a grey box costs more than it saves); optionally split specialist roles after Rung 4 once the rules are stable
 Full Studio (full-studio): multi-agent, multi-stage pipeline with parallel lanes for art, audio, systems, and QA using the table below}

R.note{show a brief mode visibility note at start and every handoff/escalation (naming Fast Track | Staged | Full Studio, chosen mode + reason, and how to switch); log escalations/de-escalations via scripts/classify-build-mode.mjs --switch}

E.roles{Role | Owns | Decides | Hands over
 Director | design/, artifacts/game-progress.md | Scope, stage order, what to cut | The brief and one clear task per role
 Gameplay | Rules file, settings file, bots | Numbers and difficulty, inside the brief | Event list and passing bot results
 World and light | World, sky and camera files | Look, inside the colour plan | Scene and measured frame time
 Characters | Models, rigs, animation | Clip timing, never hit timing | GLB files with real heights
 Effects and audio | VFX and sound files | How each event looks and sounds | One handler per event
 Quality | artifacts/, tests | Whether a check passed. Never edits game code | A ranked list of problems with evidence}

P.clash{
 1 One owner per file. To change someone else's file, ask its owner
 2 The event list is the contract. Agree on it before splitting, e.g. hit { x, z, strength }. Effects and audio listen to events and never change the rules
 3 Only the director talks to the user at the stops, and passes on the user's words unchanged
 4 Each task names its files, its limits and its check. "Make better effects" is not a task. "Add a hit spark for hit, under 200 particles, shown in a capture" is
 5 Whoever made it does not judge it. Quality checks from the running build, not from a description
 6 Disagreement goes to the brief. If the brief does not settle it, the director picks the smaller option, or asks the user when it changes what players see
 7 Join one piece at a time, and run the build and the bots after each}
⟧
```
