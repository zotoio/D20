---
generated: 2026-12-30 01:00
sourceChecksum: "1173271550"
cruxLevel: 40
beforeTokens: 1267
afterTokens: 1213
reducedBy: 4%
confidence: 93%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Novelty Steering — Landscape, Tropes, and Breaks

```crux
⟦CRUX:novelty-and-tropes.md
P.standing{always steer toward a novel variant or a complete break from existing games and pop culture; genre labels are scaffolding, not a license to clone}
Ρ{use during the one-round brief and whenever skill chains / the 1024-node design graph pick a branch; user Avoid list + explicit homage requests override — otherwise novelty wins}

Κ.landscape{design-motivated snapshot ¬checklist taxonomy; contemporary play clusters keep shifting; treat roguelike / cozy / souls-like / survivors-like as marketing shorthand ¬design destiny
 Cluster | Saturated expectation | Novelty pressure
 Prepare-to-die / run-based failure | Procgen + permadeath checklist | Ask why death is meaningful; invent a different consequence grammar
 Cozy / farming / life-sim | Soft palette, endless productivity loops | Subvert comfort (perverse rest, hostile calm) or make care the scarce resource
 Survivors / horde auto-shooter | XP gems, timed clock, weapon draft | Change the verb (attract, negotiate, conduct, bury) not just skins
 Soulslike / parry-telegraph action | Bonfires, stamina, elite POIs | Invert information: player telegraphs; world misreads
 Deckbuilder / roguelite builds | Draft → synergy → boss | Make the deck a place, a body, or a lie the UI tells
 Open-world / isekai power fantasy | Map icons, power fantasy arrival | Deny the map; make basic locomotion the fantasy (or the joke)
 Live-service / FOMO loop | Daily login, battle pass | Single-session completeness; no empty calendars
 AAA silhouette look | Purple glow, loot rarity rainbow | Commit to one weird optical rule and refuse the rest}

Κ.academic{2025–26: genre better described by developer questions (e.g. "how can death be meaningful?") than Berlin-style feature lists; mashups + anti-tropes (UI-editing fights, perverse cozy, control schemas that interrogate challenge)=healthy frontier; clone sandwiches are not}

R.tropes{high-frequency; challenge ¬ban blindly; when pitch leans on these→name the trope and break|invert unless user insisted:
 1 Chosen-one / basement-to-hero isekai wish fulfillment
 2 Loot rarity rainbow + identical silhouettes recolored
 3 XP gem magnet + timed horde clock as the only pressure
 4 "Craft 12 wood → upgrade bench" as the only cozy loop
 5 Mini-map icon tourism as exploration
 6 Parry frames as the sole skill expression
 7 Roguelite meta-XP that makes run one obsolete
 8 Battle-pass / daily login as retention
 9 Pop-culture costume swap (same loop, IP paint)
 10 Silent protagonist + lore tablets instead of playable theme
 11 Tutorial that explains systems the first 30s should teach by doing
 12 Evil corporation / dark fantasy kingdom with no specific culture}

E.paths{pick one per game
 Novel variant: keep one genre verb; change the fantasy, economy, or failure grammar; brief must state which staple stays, which two are inverted
 Complete break: refuse the cluster's expected win condition; brief must state what players think this is vs what it actually is
 Hostile homage: looks familiar for 10s, then reveals a different contract; brief must state the fake genre and the true one}

P.IP{
 ¬recreate named franchises, mascots, or "X but with Y skin"
 if user names a reference→extract the mechanical feeling ("tight air control", "build identity each run") + invent a new fiction + verb set
 aesthetic defaults (neon synth, pixel crisp, lowpoly stylized) are tools — pair them with an unexpected gameplay×feature cell on the design graph}

R.elicit{
 ¬present pre-baked|canned pitches as starter options; if user's idea still open-ended:
 first elicit what the user cares about (mood, feeling, memory, reference, or constraint) in their own words
 when using multiple-choice questions (multi-select allowed + optional free-text other)→generate every option from what the user already said, never from a fixed genre/idea list
 once user states own idea→ask at most one novelty probe: "What should feel unfamiliar in the first 30 seconds — controls, goal, or tone?"}

R.brief{record in design/game-brief.md:
 Novelty path: variant | break | hostile homage
 Trope debts: list any staples kept on purpose
 Breaks: list staples inverted or removed}

Γ.chains{runtime helpers @ plugin-root scripts/skill-chains/novelty-steer.mjs:
 flag clone-risk language in intent
 bias graph walks toward fractal (surprising) neighbors over saturated default cells
 feed Jev with anti-trope state + novelty Score / clone-risk Noul
 if novelty Score is low | clone-risk Noul is high→escalate qualitative review (high-end) | re-walk the graph; ¬proceed to art spend}
⟧
```
