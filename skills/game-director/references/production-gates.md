# Production Stages & Rigor Tiers

Scale ceremony to the user's request. Never force enterprise documentation onto a weekend prototype, and never skip verification on a release-ready build.

## Rigor Tiers

| Tier | When to Use | Required Artifacts | Verification Gate |
| --- | --- | --- | --- |
| **Minimal** (default for quick ideas) | "make me a game", spikes, jams, prototypes | `design/game-brief.md` (1 page) + playable build | Production build succeeds + non-blank active-play capture + zero console/page errors |
| **Standard** | Multi-level games, upgrades, "polished" builds | Brief + `artifacts/game-progress.md` + asset manifest (`README.md`) | Desktop + mobile captures, real input loop (play → score/damage → fail → retry), visual scorecard check |
| **Full** | "AAA / showcase / release-ready", multiplayer, store packaging | Brief + architecture notes + asset manifest + `artifacts/final-evidence.md` | Manifested multi-state captures, motion sequence for animations/VFX, scripted playtest bot metrics, security & packaging checklist |

## 7-Stage Lifecycle (For Multi-Session Projects)

1. **Concept:** One-page `design/game-brief.md` approved.
2. **Systems Design:** Core loop, entities, economy/progression, and data contracts defined.
3. **Technical Setup:** Engine, bundler, physics, audio, and headless verification harness wired and compiling cleanly.
4. **Pre-Production (Vertical Slice):** One complete representative encounter with real controls, real physics/AI, target camera, and placeholder-free hero readability.
5. **Production:** Content expansion (levels, enemies, audio tracks, multiplayer rooms) one feature at a time.
6. **Polish:** Visual scorecard pass, `three.quarks` VFX timing, Tone.js/ACE-Step audio mix, frame-time profiling, responsive HUD/touch polish.
7. **Release:** Security checklist, strict CSP/capabilities, debug UI stripped/gated, desktop/mobile packaging, dry-run publish preview, human sign-off.

## Collaboration Protocol (Vendor-Neutral)

- Make routine technical decisions directly; ask the user when a choice changes player-visible design, spending money, or publishing externally.
- When delegating independent modules (e.g., UI overlay + audio engine while lead wires core gameplay), give each worker explicit file ownership, typed event contracts, and acceptance checks; consolidate into one final verification pass.
- Treat user corrections as updates to pending work — preserve already verified assets and passing systems rather than discarding good work.
