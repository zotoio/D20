---
generated: 2026-12-30 01:00
sourceChecksum: "1715312468"
cruxLevel: 40
beforeTokens: 1008
afterTokens: 1072
reducedBy: -6%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Procedural SFX with jsfxr

```crux
⟦CRUX:jsfxr-sfx.md
Ρ{procedural SFX with jsfxr; instant arcade, sci-fi, UI, or impact SFX with no audio assets}

Κ.verified{
  chr15m/jsfxr @ b7b6aa27 Unlicense; npm jsfxr@1.4.1
  zero-asset coins, lasers, jumps, hits, explosions and UI blips
  live or baked to .wav (browser, Node, or CLI)
}

R.rung2{
  start at Rung 2 (Core Loop Feel) with jsfxr + Tone.js (zero asset wait)
  five sounds cover 80% of game feel: action, hit, hurt, reward, end
}

Κ.jsfxr{
  jsfxr@1.4.1 Unlicense public domain
  0 runtime dependencies, 0 vulnerabilities
  synthesizes crisp arcade, sci-fi, UI, and impact SFX from tiny JSON or base58 recipes
  directly in the browser OR baked offline to .wav
  engines: Phaser, Three.js, Godot, Unity, Unreal, Bevy
}

    pnpm add jsfxr

Κ.presets{pickupCoin, laserShoot, explosion, powerUp, hitHurt, jump, blipSelect, synth, tone, click, random}

R.live{
  pre-render each preset once into a Web Audio AudioBuffer at startup
  OR lock a deterministic JSON/base58 recipe so the sound never changes between runs
  then vary playbackRate by ±5% on each hit so repeated actions never grate
}

    import { sfxr } from "jsfxr";

    export class SfxBank {
      private readonly buffers = new Map<string, AudioBuffer>();

      constructor(private readonly ctx: AudioContext, private readonly dest: AudioNode) {}

      /** Bake a jsfxr preset or saved JSON param object once into an AudioBuffer. */
      register(name: string, presetOrParams: string | Record<string, unknown>): void {
        const params = typeof presetOrParams === "string" ? sfxr.generate(presetOrParams) : presetOrParams;
        const samples = sfxr.toBuffer(params); // Float32-compatible PCM array
        const sampleRate = Number((params as { sample_rate?: number }).sample_rate ?? 44100);
        const buf = this.ctx.createBuffer(1, samples.length, sampleRate);
        buf.getChannelData(0).set(samples);
        this.buffers.set(name, buf);
      }

      play(name: string, gain = 0.7, pitchJitter = 0.05): void {
        const buf = this.buffers.get(name);
        if (!buf || this.ctx.state !== "running") return;
        const src = this.ctx.createBufferSource();
        const g = this.ctx.createGain();
        src.buffer = buf;
        src.playbackRate.value = 1 + (Math.random() * 2 - 1) * pitchJitter;
        g.gain.value = gain;
        src.connect(g).connect(this.dest);
        src.start();
      }
    }

R.offline{
  keep SFX deterministic in version control as small .sfxr.json files (or base58 strings)
  bake .wav files with sfxr-to-wav or a 10-line Node script
  ¬randomize SFX at boot (playtests inconsistent)
  author presets once; save parameter JSON in assets/sfx/presets.json
  bake .wav files for native engines or intro videos
}

    // scripts/bake_sfx.mjs — zero external dependencies beyond jsfxr
    import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
    import path from "node:path";
    import { sfxr } from "jsfxr";

    const presets = JSON.parse(readFileSync("assets/sfx/presets.json", "utf8"));
    mkdirSync("public/assets/sfx", { recursive: true });

    for (const [name, def] of Object.entries(presets)) {
      const params = typeof def === "string" ? sfxr.generate(def) : def;
      const wave = sfxr.toWave(params);
      writeFileSync(path.join("public/assets/sfx", `${name}.wav`), Buffer.from(wave.wav));
    }

R.cli{convert a single sfxr.me base58 preset or JSON file on stdin using the CLI shipped with jsfxr}

    cat assets/sfx/coin.sfxr.json | pnpm exec sfxr-to-wav public/assets/sfx/coin.wav

R.stage4{
  Design tip for Stage 4 feel: layer one jsfxr transient (hitHurt or click, 40–90 ms)
  with a pitched Tone.MembraneSynth sub-thump for impacts that cut through speakers on both laptops and phones
}

R.tune_key{
  Tuning cached jsfxr buffers to the track key:
  pitch-shift via playbackRate = targetHz / baseHz (details with MusicalActionSfx)
}

Ω.decomp{emulate=tsc --strict;src=ts;focus=[SfxBank.register/play,sample_rate default 44100,playbackRate ±5% jitter,ctx.state running]}
⟧
```
