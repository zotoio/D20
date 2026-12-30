---
generated: 2026-12-30 01:00
sourceChecksum: "1223698837"
cruxLevel: 40
beforeTokens: 501
afterTokens: 519
reducedBy: -4%
confidence: 96
---

> [!IMPORTANT]
> Generated file - do not edit!

# Local Audio Security and Privacy Guardrails

```crux
⟦CRUX:security-local-audio.md
Ρ{local audio security+privacy guardrails; installing/running local audio server or model; handling keys; loading checkpoints}

Κ{audio-specific rules from the audit}
R.shared{shared credential, spend, licence, loopback, and package-manager rules: `../game-director/references/security-and-cost.crux.md`}

P.loopback{
  bind ACE-Step 1.5 to --host 127.0.0.1 unless ACESTEP_API_KEY is explicitly set
  ¬run ACE-Step v1 infer-api.py / trainer-api.py
  hardcoded unauthenticated 0.0.0.0:8000 + arbitrary output_path write
  ¬run kokoro/demo/app.py
  hardcoded unauthenticated 0.0.0.0:40001
  ¬pass --share to Gradio UIs
}

P.secrets{
  set ACESTEP_API_KEY and HF_TOKEN via environment variables
  ¬write plaintext keys to .claude/skills/acestep/scripts/config.json
  ¬CLI --api-key
}

P.checkpoints{
  Kokoro explicitly uses torch.load(..., weights_only=True) with zero trust_remote_code
  ACE-Step 1.5/v1 use trust_remote_code=True and pickle loaders in training/v1 paths
  pin official Hugging Face revisions; cache models locally
  ¬load untrusted third-party .pt/.ckpt files
}

P.espeak{
  Kokoro optional OOD/non-English fallback invokes system espeak-ng (GPL-3.0) as external authoring tool
  generating .wav files at build/authoring time is safe for commercial games
  ¬statically link espeak-ng into a proprietary game binary
}

P.audit_js{
  jsfxr@1.4.1 has 0 dependencies and 0 advisories
  kokoro-js@1.2.1 pulls @huggingface/transformers -> onnxruntime-node (tar/sharp advisories in Node)
  prefer Python kokoro to bake static .ogg/.mp3 lines at authoring time
  OR run kokoro-js browser-only (WebGPU/WASM) with audited lockfile overrides
}

P.render_mjs{
  avoid ACE-Step upstream acestep-simplemv/scripts/render.mjs
  interpolates --audio paths into execSync (command injection)
}
⟧
```
