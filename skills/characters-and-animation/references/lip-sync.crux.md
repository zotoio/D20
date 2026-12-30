---
generated: 2026-12-30 01:00
sourceChecksum: "2190449428"
cruxLevel: 40
beforeTokens: 205
afterTokens: 222
reducedBy: -8%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Lip-Sync Handoff

```crux
⟦CRUX:lip-sync.md
Ρ{lip-sync handoff; 2D Rigby2D mouth | 3D VRM avatar mouth}

P.handoff{
  voice gen + runtime code → audio-and-music skill
  ../audio-and-music/references/sfx-and-voice-pipeline.crux.md
  (Kokoro-82M, Rigby2D tool steps, updateVrmLipSync)
}

R.2d{
  Kokoro-82M → 24 kHz .wav dialogue → save into --root folder
  » Rigby2D add_audio_track + lip_sync
    (loudness/text alignment, Rhubarb cues, Papagayo/Moho .dat, on-device Whisper)
  » auto-key mouth visemes » export Phaser 4 / Godot 4 / Unity
}

R.3d{
  vrm.expressionManager.setValue("aa"|"ih"|"ou"|"ee"|"oh", weight)
  ← lightweight AnalyserNode envelope | pre-baked phoneme cue JSON
}
⟧
```
