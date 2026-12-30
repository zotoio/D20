---
generated: 2026-12-30 01:00
sourceChecksum: "3251136138"
cruxLevel: 40
beforeTokens: 1281
afterTokens: 1111
reducedBy: 13%
confidence: 93%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Build Modes (Fast Track, Staged, Full Studio)

```crux
⟦CRUX:build-modes.md
Ρ{use when choosing/changing build mode, classifying complexity, or logging a mode switch}
P{∀mode passes same release gates (production-gates.crux.md); Fast Track skips stages, not quality}

E.modes{
 Fast Track (fast-track) score 0–4/18; single agent; idea→polished playable; skips grey box + early ladder rungs as separate stages; simple games, single-screen loops, one-verb arcade, compact browser
 Staged (staged) score 5–10/18; single agent (optional specialist splits after Rung 4); quick-win vertical slice then guided refinement ladder Rungs 0–8 + playtest checkpoints; medium single-player, few mechanics, 3D worlds, short campaigns
 Full Studio (full-studio) score 11–18/18; multi-agent parallel lanes (art,audio,systems,QA); multi-stage pipeline + explicit file ownership, typed event contracts, parallel lanes, approved GPU handoff; large campaigns, online multiplayer, custom rigged characters, many systems, multi-platform}

R.scope{
 "Make something quick / small / prototype"→likely Fast Track | Staged quick-win slice; still pass ∀applicable release gate
 "Polished / premium / AAA / showcase / release-ready / full game"→classify Staged|Full Studio + pass ∀release gate: visual QA (Jev gate where present), tests, Ultra 60 fps default w/ fallbacks, adaptive quality, mobile/touch, intro video + adaptive soundtrack, security scan, mechanic onboarding+help, hero-quality FP viewmodels when hands|held objects exist
 narrow edit to existing game→preserve unrelated systems; load only affected specialist skill(s); verify changed path}

Λ.classify{from plugin root; --text "<brief>" | explicit dimension scores; + --json|--table}
    node <plugin-root>/scripts/classify-build-mode.mjs --text "<brief>" --table

E.dims{max pts in ()
 Scope(3): 0 single-screen/jam/tiny loop | 1 focused multi-level|compact arena | 2 multiple biomes/zones|rich progression | 3 large expansive world|multi-game monorepo
 Mechanic count & novelty(3): 0 1 core verb familiar loop | 1 2–4 mechanics|focused novel variant | 2 5–7 interacting mechanics|complete break | 3 8+ interconnected systems, deep simulation,|hostile homage
 Asset needs(3): 0 simple 2D shapes, procedural primitives,|minimal kit | 1 custom 2D sprites/tiles|basic 3D props | 2 3D world w/ stylized models, PBR,|viewmodels | 3 custom rigged characters, hero PBR/LoRA/TRELLIS.2 models,|bespoke animation
 Audio needs(2): 0 minimal adaptive synth / jsfxr feedback | 1 track-seeded adaptive MusicSeed soundtrack + musical SFX | 2 full 4-pillar stack (Tone.js + ACE-Step + jsfxr + Kokoro voice/lip-sync) | 3 —
 Multiplayer(3): 0 single-player only | 1 local pass-and-play|shared-screen | 2 peer/co-op session|simple lobby | 3 authoritative online multiplayer (Colyseus / netcode / matchmaking)
 Campaign length(2): 0 endless, score-attack,|single short session (<10 min) | 1 short handcrafted campaign|multi-stage run (10–60 min) | 2 long multi-chapter campaign, quests, saves,|meta-progression (>1 hr) | 3 —
 Platform targets(2): 0 browser only (desktop+responsive mobile web) | 1 browser + one packaged target (Tauri|Capacitor) | 2 multi-platform (web+desktop+mobile/native engine) | 3 —}

Φ.thresholds{total/18: 0–4→Fast Track · 5–10→Staged · 11–18→Full Studio}

R.choice{
 confirm mode w/ multiple-choice: recommended first marked (Recommended), then other two modes, + optional free-text other
 show mode note at inception start, orchestration start, stage transitions, escalation:
  Build mode: <Chosen Mode> (available: Fast Track | Staged | Full Studio). Why: <short score/reason>. Switch anytime: say 'switch to <Other Mode 1>' or 'switch to <Other Mode 2>'.
 record design/game-brief.md + artifacts/game-progress.md as build_mode, mode_reason, mode_switch_history; spec-system handoffs: same fields in inception template}

R.switch{scope/complexity grows|shrinks→recommend switch + log}
    node <plugin-root>/scripts/classify-build-mode.mjs --switch --from <old> --to <new> --reason "<why>"

R.roles{studio-roles.crux.md owns who/what per mode; Fast Track: one agent end-to-end; Staged: one agent through Rung 4 then optional specialist splits; Full Studio: parallel lanes + file ownership}
⟧
```
