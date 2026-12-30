---
generated: 2026-12-30 01:00
sourceChecksum: "3350986145"
cruxLevel: 40
beforeTokens: 1801
afterTokens: 1711
reducedBy: 5%
confidence: 93%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Quick Win First, Then the Guided Refinement Ladder

```crux
⟦CRUX:refinement-ladder.md
Ρ{use when moving a game from the first playable slice toward a finished build, or running a playtest checkpoint}
P{game stays playable after every single step; sequence every standing quality bar (Ultra 60 fps fallbacks, adaptive soundtrack, intro video, security scanning, no Docker Hub publish) along the ladder instead of front-loading them ahead of playability}

E.rungs{Rung (Legacy Stage) | Build Focus | Checkpoint | Done | Skills
 0 Idea Elicitation (Stage 1: Pitch) | capture the user's own idea; never offer canned game concepts|fixed genre menus; if blank→discover from their words via multi-select questions + free-text other | reflect back the user's own sentence + check intent (multi-select tweaks + other grounded in what they said) | one-sentence pitch in user's words + one verb, one goal, one feedback moment recorded in design/game-brief.md | this skill, elicitation.crux.md
 1 Quick-Win Vertical Slice (Stage 2: Grey box) | ship smallest playable browser core loop in flat grey shapes (real scale, seeded rules separate from visuals, one-key restart); replace any structural template rules immediately | Try it now: share local URL, controls, and one-line objective; Stop: let the user play | loads cleanly in browser, playable start→goal/fail→restart in < 1 s, zero console errors, user saw the "try it now" moment | greybox-and-feel
 2 Core Loop Feel (Stage 4: Feel) | tune primary verb first: input latency, squash/anticipation, hitstop, flash, camera response, starter zero-asset jsfxr SFX (action, hit, hurt, reward, end) | short playtest: multi-select refinement questions (+ free-text other) derived from what felt snappy vs stiff in their run | core verb feels crisp, shake toggle & reduced-motion respected, game still playable after every tweak | greybox-and-feel, audio-and-music
 3 Objectives & Clarity (Stage 3: Fun check) | first-30s readability, telegraphs, risk/reward choices, win/loss feedback, optional fairness bots over 40 seeds (run_bots.mjs) | playtest & fun check (play three quick rounds): ask did you want a fourth? + multi-select clarity tweaks (+ other); Only the user passes fun check | goal/danger legible on sight, fast retry, bots pass fairness (if applicable), user confirms fun check (or marked not confirmed) | greybox-and-feel
 4 Content & Levels (Stage 6a) | expand escalation, encounters/AI, handcrafted opening beat, optional seeded level generation (procedural-levels), extract shared packages/* when building multiple games | play a short progression arc; multi-select choices (+ other) on pacing, variety, and difficulty curve derived from play | cohesive multi-beat session w/ escalating choices and verified reachable objectives | procedural-levels, game-ai-yuka, physics-and-destruction
 5 Art Direction & Audio (Stages 5, 6b & 7) | lock lighting/sky/color plan on grey boxes first (stop for mood check), then replace boxes w/ real silhouettes/assets/VFX and wire the full track-seeded adaptive soundtrack (MusicSeed) | inspect live look & mix; multi-select mood/silhouette/audio refinements (+ other) grounded in the live build | mood, distinct silhouettes, VFX readability, and adaptive MusicSeed soundtrack respond to player actions (never silent/flat loop) | worlds-and-atmosphere, characters-and-animation, vfx-and-particles, ai-asset-pipeline, audio-and-music
 6 UX, Onboarding & Mobile (Stages 7b–8a) | Interactive show-how onboarding per mechanic when introduced/unlocked (advances on real input, skippable, re-offers on struggle); persistent Help Codex on desktop/touch/gamepad (@demos/guidance in zotoio/D20-games packages/guidance); cohesive HUD; responsive desktop (1280x720) + mobile (390x844); safe-area insets; touch controls; pause/mute/accessibility toggles | test on desktop + narrow viewport (plus touch/gamepad help access); multi-select UX/control refinements (+ other) | zero clipped/overlapping HUD; every mechanic has interactive show-how + help codex entry; touch/keyboard/gamepad parity | engine-2d-phaser, engine-3d-threejs, gesture-controls, package-and-ship
 7 Polish & Perf (Stage 8b) | Ultra 60 fps default w/ graceful fallbacks + adaptive quality (@demos/quality: capability Auto preset, quality-first fps lock on mobile, hysteresis governor, persisted settled level, Auto/Mobile/Low/Medium/High/Ultra override); visual scorecard (>= 2.3, min 2); Jev visual-QA (d20-visual-qa); playtest rounds (playtest_rounds.mjs) | review captures, contact sheet & frame times; multi-select top-defect priorities (+ other) | zero console/page/404 errors; no memory leaks over restarts; adaptive-quality QA matrix recorded (mobile 6× locked 30/40/60 with p90 within 10% and no quality drop below the starting tier / laptop 4× / Ultra 60); fallback verified; final playtest round clean | package-and-ship, ai-asset-pipeline
 8 Intro Video, Security & Release (Stage 8c) | creative zoto GPU-rendered intro video (10–25 s) w/ adaptive soundtrack & poster fallback in README.md; security scans (scan-secrets, scan:agent-surface, dependency audit); strict CSP/loopback; Tauri/Capacitor/butler --dry-run; No Docker Hub publish | watch intro & review security + dry-run summary; multi-select ship-target choices (+ other); Explicit user approval before any live publish | intro embedded w/ active audio verified; security scans clean; dry-run passes; zero unauthorized live publishes|Docker Hub pushes | package-and-ship, audio-and-music}

R.checkpoints{
 at each rung's checkpoint→give user the playable link|build, the controls, a crisp summary of what changed, multi-select refinement questions (+ optional free-text other) grounded in that build, and the done check; end the turn and wait; record choices in artifacts/game-progress.md
 only the user can pass the fun check (Rung 3); bots prove a game is fair, not fun
 if user asked to finish w/o stopping, or nobody can answer→carry on while keeping the game playable at every step; mark each skipped stop as not confirmed in the progress file and in the final report
 ¬start paid|slow asset jobs (or heavy Stage 5/8 work) before the quick win is playable and the fun check passes
 skip rungs that do not apply (e.g. a narrow edit to an existing game needs none of them); say what you skipped
 commit after each working step, so a bad idea is easy to undo}

R.pack{packaging (Tauri, Capacitor) and publishing (butler --dry-run first; never Docker Hub) come at Rung 8, and only when requested; start with ../package-and-ship/SKILL.md
 larger jobs: studio-roles.crux.md says who owns what when work is split between agents}
⟧
```
