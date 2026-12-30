---
generated: 2026-12-30 01:00
sourceChecksum: "3161379789"
cruxLevel: 40
beforeTokens: 398
afterTokens: 361
reducedBy: 9%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Paid Asset APIs: Cost and Secrets

```crux
⟦CRUX:paid-asset-apis.md
Ρ{paid asset APIs: cost and secrets}
Κ{use=paid API: OpenAI GPT-Image, Gemini Image/TTS/Lyria, Tripo 3D, ElevenLabs}

R.see{provider tables, batch pricing, Tripo 3D checkpointing, env vars: providers-and-blender.crux.md
  studio spend+credential rules: ../../game-director/references/security-and-cost.crux.md}

R.before{state per-asset + total estimated cost; get user yes before first paid API request
  free/local | missing keys → local tools, Blender bpy, or procedural Canvas/Three.js kits
  check keys ¬expose values: ../game-director/scripts/probe_credentials.mjs}

P.sec{⊛ env vars only, NEVER --api-key on CLI argv (leaks in ps + shell history)
  never ask user to paste a secret into chat
  HTTPS-only downloads; validate every provider URL uses https://
  sanitize every server-returned task_id or key before output path
    (path.resolve().relative_to(out_dir))
  never auto-source ~/.bashrc / ~/.zshrc inside agent scripts in untrusted workspaces
    use explicit env vars from user shell or secrets manager
  checkpoints for multi-stage 3D: record task IDs (never API keys or signed URLs)
    inspect base GLB before spending credits on rigging or retargeting}
⟧
```
