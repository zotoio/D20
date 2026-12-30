---
generated: 2026-12-30 01:00
sourceChecksum: "150433385"
cruxLevel: 40
beforeTokens: 286
afterTokens: 341
reducedBy: -19%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Self-Hosted Model Files

```crux
⟦CRUX:model-setup.md
Ρ{Self-hosted MediaPipe model files; installing MediaPipe or hosting wasm and model files}

Λ.install{
  pnpm add @mediapipe/tasks-vision
}

Λ.script{script lives in this skill's folder
  node scripts/setup_mediapipe.mjs --project <game-dir>          # copy wasm, download and verify the hand model
  node scripts/setup_mediapipe.mjs --project <game-dir> --check  # verify only
  node scripts/setup_mediapipe.mjs --help
}

Λ.by_hand{
  mkdir -p public/mediapipe
  cp -r node_modules/@mediapipe/tasks-vision/wasm public/mediapipe/wasm
  curl -o public/mediapipe/hand_landmarker.task https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
}

R.model{the model is 7.8 MB with SHA-256 fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1; check it after downloading}

R.host{
 host the files yourself; a CDN link can change, and it would break the connect-src 'self' policy
 the wasm folder adds 14 to 18 MB per variant, so load it only when the player turns gestures on
 cameras need https:// or localhost; keep the dev server on 127.0.0.1
}
⟧
```
