---
generated: 2026-12-30 01:00
sourceChecksum: "1049000323"
cruxLevel: 40
beforeTokens: 1449
afterTokens: 1441
reducedBy: 1%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Kokoro Voice Acting, Narration and Lip-Sync

```crux
⟦CRUX:kokoro-voice-lipsync.md
Ρ{Kokoro voice acting, narration and lip-sync; NPC barks, narration, voice lines, mouth animation}

Κ.verified{
  hexgrad/kokoro @ dfb907a0 Apache-2.0 code & weights
  PyPI kokoro@0.9.4; npm kokoro-js@1.2.1
  local Python 24 kHz WAV (preferred) OR WebGPU/WASM
}

Κ.Kokoro-82M{
  hexgrad/kokoro; Apache-2.0 for both code and weights
  82M parameters; 24 kHz mono WAV
  local CPU or GPU; near-instant synthesis
  54 voices; 8 languages
  a American English, b British English, e Spanish, f French, h Hindi, i Italian, j Japanese, p Portuguese, z Mandarin
}

R.recommended{
  local Python authoring-time WAV generation
  clean torch.load(..., weights_only=True)
  zero cloud cost; zero runtime download for players
}

    # Dedicated venv outside the game repo
    uv venv -p 3.11 && source .venv/bin/activate
    uv pip install "kokoro==0.9.4" soundfile

    # Single voice line via CLI
    python3 -m kokoro -l a -v af_heart -t "The gate opens at dawn. Hold the bridge!" -o assets/voice/intro_line.wav

R.batch{
  kokoro (0.9.4) loads weights with torch.load(..., weights_only=True)
  requires no API keys or cloud telemetry
  first run downloads hexgrad/Kokoro-82M from Hugging Face into local cache (HF_HOME)
  afterwards pass HF_HUB_OFFLINE=1 for deterministic offline builds
}

    # scripts/bake_voices.py — run inside your local kokoro Python venv
    from pathlib import Path
    import json
    import numpy as np
    import soundfile as sf
    from kokoro import KPipeline

    # Language codes: 'a'=US English, 'b'=UK English, 'e'=Spanish, 'f'=French,
    # 'h'=Hindi, 'i'=Italian, 'j'=Japanese, 'p'=Portuguese, 'z'=Mandarin
    pipe = KPipeline(lang_code="a")

    # Voice blending example pair: af_heart + bm_george
    # Optional: blend two voice tensors for a unique narrator or boss voice
    # v1 = pipe.load_voice("am_fenrir"); v2 = pipe.load_voice("bm_george")
    # custom_voice = 0.65 * v1 + 0.35 * v2

    lines = json.loads(Path("assets/voice/dialogue.json").read_text())
    out_dir = Path("public/assets/voice")
    out_dir.mkdir(parents=True, exist_ok=True)

    for entry in lines:
        chunks = [audio for _, _, audio in pipe(entry["text"], voice=entry["voice"], speed=entry.get("speed", 1.0))]
        wav = np.concatenate(chunks)
        sf.write(out_dir / f'{entry["id"]}.wav', wav, 24000)

Κ.voices{
  all 54 voice IDs live in hexgrad/Kokoro-82M
  Narrator / Intro Trailer: bm_george (warm UK male), bf_emma (crisp UK female), am_fenrir (dramatic US male), af_heart (clear expressive US female)
  NPC Barks / Guides: af_bella, af_nova, am_michael, am_puck, bf_alice, bm_fable
}

R.compress{
  compress baked 24 kHz .wav dialogue to .ogg (and .mp3 for Safari) before bundling into web/mobile builds
}

    ffmpeg -y -i public/assets/voice/intro_01.wav -af "loudnorm=I=-16:TP=-1.5:LRA=11" -c:a libvorbis -q:a 4 public/assets/voice/intro_01.ogg

R.kokoro_js{
  only use kokoro-js@1.2.1 when a game genuinely needs dynamic runtime TTS
  e.g. player-typed names or procedural dialogue; cannot pre-bake lines
  prefer browser WebGPU / WASM (dtype: "q8" or "q4") with self-hosted ONNX weights
  ¬ship kokoro-js on a Node server unless necessary
  Node: kokoro-js pulls @huggingface/transformers@^3.5.1 -> onnxruntime-node (tar/sharp transitive advisories)
  audit with pnpm audit and apply pnpm.overrides if used server-side
}

P.espeak{
  English G2P (misaki[en]) handles common English words natively
  falls back to system espeak-ng (GPL-3.0) for out-of-vocabulary words and several non-English languages
  Open Game Studio runs Kokoro as a standalone authoring tool that emits .wav/.ogg audio files
  espeak-ng GPL-3.0 does not cover the rendered voice audio shipped in the game
  ¬statically link or bundle espeak-ng into a proprietary game executable
}

Γ.lipsync_2d{
  Rigby2D jaisurya-dev-art/rigby2d
  natively aligns audio tracks to 2D mouth viseme slot keys
  sandboxed stdio MCP: rigby2d-mcp --root <project-dir>
  1. generate character dialogue as 24 kHz mono .wav with Kokoro-82M
  2. call Rigby2D add_audio_track with the .wav path inside --root
  3. call Rigby2D lip_sync passing either exact script text (loudness + text phoneme alignment),
     a Rhubarb Lip Sync JSON cue file, a Papagayo/Moho .dat file, or on-device Whisper alignment
  4. export animated Rigby2D skeleton to game runtime
     Phaser 4, PixiJS 8, Godot 4, Unity, Defold, JS, or Rust
     mouth keyframes stay synchronized with baked .ogg/.wav
}

Γ.lipsync_3d{
  3D VRM avatars @pixiv/three-vrm
  connect playing voice AudioBufferSourceNode (or Tone.Player) through AnalyserNode
  drive VRM mouth blendshapes smoothly each frame
}

    export function updateVrmLipSync(vrm: { expressionManager?: { setValue(k: string, v: number): void } }, analyser: AnalyserNode, timeBuf: Float32Array): void {
      analyser.getFloatTimeDomainData(timeBuf);
      let sum = 0;
      for (let i = 0; i < timeBuf.length; i++) sum += timeBuf[i] * timeBuf[i];
      const rms = Math.sqrt(sum / timeBuf.length);
      const open = Math.min(1, rms * 6.5);
      vrm.expressionManager?.setValue("aa", open);
      vrm.expressionManager?.setValue("oh", open * 0.3);
    }

R.cutscene{
  authored cutscenes and intro trailers: pair Kokoro WAV output with pre-baked Rhubarb cue timestamps (A..H/X)
  mapped to VRM aa, ih, ou, ee, oh expressions for crisp vowel shapes
}

Ω.decomp{emulate=tsc --strict;src=ts;focus=[updateVrmLipSync RMS*6.5, aa/oh blendshapes, optional expressionManager]}
⟧
```
