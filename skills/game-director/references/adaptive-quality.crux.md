---
generated: 2026-12-30 01:00
sourceChecksum: "4092713027"
cruxLevel: 40
beforeTokens: 1172
afterTokens: 964
reducedBy: 18%
confidence: 94%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Adaptive Quality (Capability-Based Browser Performance)

```crux
⟦CRUX:adaptive-quality.md
Ρ{capability-based browser perf; ∀ web/3D template/scaffold ships by default}
Κ{mirror @demos/quality API @ zotoio/D20-games packages/quality PR #67; ¬invent other; Three.js starter vendors src/quality/}

E.API{keep names!
 QUALITY_PRESETS="mobile"|"low"|"medium"|"high"|"ultra"
 QUALITY_OVERRIDES="auto"+∀preset
 QUALITY_OVERRIDE_LABELS="Auto / Mobile / Low / Medium / High / Ultra"
 collectDeviceSignals / collectDeviceSignalsAsync=capability probe
 extractGpuRenderer / extractGpuAdapter=WebGL UNMASKED_RENDERER_WEBGL + WebGPU adapter info
 classifyDevice / classifyGpuTier=GPU tier + recommended Auto preset
 resolveQualityPreset / probeQualityPreset=manual override always wins over Auto
 DEFAULT_BUDGETS / MOBILE_PRESET / effectivePixelRatio=per-preset DPR,post-FX,particles,shadows,draw distance,LOD,targetFps,fpsPolicy
 targetFps / fpsPolicy=live fps target+policy; mobile/low-power default quality-first; capable desktop default fps-first
 resolveFpsPolicy / fpsLadderForRefresh / FramePacer=pick policy; keep 60/40/30 only when they divide display refresh; pace frames evenly
 ResolutionGovernor=EMA+hysteresis DPR/resolution-scale governor
 QualityGovernor=quality-first: lower targetFps first; fps-first: trim DPR then post-FX,particles,shadows,draw distance,LOD
 loadQualityOverride / saveQualityOverride=persist Auto/Mobile/Low/Medium/High/Ultra
 loadSettledQuality / saveSettledQuality=persist settled Auto level per device
 VIEWMODEL_LOD=always 0; FP hands+held objects stay LOD0
 createAdaptiveQuality=template bootstrap used by Three.js starter}

Φ.storage{override=d20.quality.<gameId>.v1; settled=d20.quality.<gameId>.settled.v1; invalid→Auto}

Γ.probe{in order:
 1 GPU tier←WebGL renderer+WebGPU adapter (software|mobile|integrated|discrete)
 2 hardwareConcurrency (cores)
 3 deviceMemory
 4 screen size × DPR (screenPixelCount)
 5 touch / coarse pointer / mobile viewport
 6 battery / power-saving (getBattery, navigator.connection.saveData) where browser exposes}

R.start{desktop default Ultra; software renderers Low; phones Mobile; weak memory/cores|power-saving→step down; desktop+fine pointer stays desktop even if touchscreen}

R.governor{
 warmup grace, EMA frame time, dead-band hysteresis, hold timers, cooldown → ¬oscillate/pop
 mobile/low-power (fpsPolicy:"quality-first"): lower fps target first 60→40→30; keep only rates that divide display refresh; steady frame pacing; degrade visual (DPR,post-FX,particles,shadows,draw distance,LOD) only last resort after fps floor; ¬below starting tier unless last resort required to stay playable
 desktop/capable (fpsPolicy:"fps-first"): keep Ultra 60; trim resolution scale/DPR first; then one knob: post-FX→particles→shadows→draw distance/LOD/foliage
 recover reverse after sustained headroom: restore last-resort visual cuts then raise fps target
 ignore outlier frames (dt>0.25s)
 FP hands+held objects ignore world LOD bias; stay LOD0}

R.override{HUD: Auto / Mobile / Low / Medium / High / Ultra; manual preset always wins over Auto classification and previously settled level; Auto only mode that writes settled level}

Ω.QA{record artifacts/adaptive-quality-qa.md | evidence manifest
 low-end mobile: 390x844, DPR 3, touch, 6× CPU throttle → stable locked 30/40/60; p90 frame time within 10% of locked target; no quality drop below the starting tier
 mid-range laptop: 1920x1080, 4× CPU throttle → hold active preset target fps; ¬visible popping
 high-end: capable GPU, Ultra locked → 60 fps locked
 also: manual override changes active preset immediately + survives reload}
⟧
```
