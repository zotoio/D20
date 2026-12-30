---
generated: 2026-12-30 01:00
sourceChecksum: "3979920852"
cruxLevel: 40
beforeTokens: 1560
afterTokens: 1728
reducedBy: -11%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Tone.js Runtime: Mix Buses, FFT Reactivity and Adaptive Layers

```crux
⟦CRUX:tone-js-runtime.md
Ρ{Tone.js runtime: mix buses, FFT reactivity and adaptive layers}
R.when{setting up browser audio, mix buses, ducking, beat-reactive visuals, or an adaptive layered soundtrack}

Κ.Tone.js{
  Tonejs/Tone.js; tone@^15.1.22; v15+; MIT
  browser Web Audio: real-time procedural music, dynamic combat layering, FFT visual reactivity, ducking/mixing buses
}

    pnpm add tone

R.browser{
  1. Unlock on first user gesture: await Tone.start() inside first click/tap/keydown handler; never at top-level module load
  2. Use Tone.getTransport() (Tone v15 deprecated the legacy Tone.Transport singleton property)
  3. Never allocate synths inside hit/fire callbacks: pre-allocate a fixed synth pool and trigger with Tone.now()
  4. Pause on hidden tabs (document.visibilitychange) and persist a mute toggle in localStorage
  5. Dispose on scene teardown: .dispose() on synths, players, effects, analysers, and Tone.getTransport().cancel() so restarts never double-layer music
}

    import * as Tone from "tone";

    export class GameAudio {
      private unlocked = false;
      private muted = false;
      private readonly master = new Tone.Gain(0.8).toDestination();
      private readonly musicBus = new Tone.Gain(0.6).connect(this.master);
      private readonly sfxBus = new Tone.Gain(0.9).connect(this.master);
      private readonly fft = new Tone.Analyser("fft", 64);
      private readonly sfx = new Tone.PolySynth(Tone.Synth, {
        oscillator: { type: "triangle" },
        envelope: { attack: 0.005, decay: 0.12, sustain: 0.05, release: 0.15 },
      }).connect(this.sfxBus);
      private readonly boom = new Tone.MembraneSynth({
        pitchDecay: 0.06,
        octaves: 5,
        envelope: { attack: 0.002, decay: 0.35, sustain: 0, release: 0.2 },
      }).connect(this.sfxBus);

      constructor() {
        this.musicBus.connect(this.fft);
      }

      async unlock(): Promise<void> {
        if (this.unlocked) return;
        await Tone.start();
        this.unlocked = true;
      }

      setMuted(muted: boolean): void {
        this.muted = muted;
        this.master.gain.rampTo(muted ? 0 : 0.8, 0.05);
      }

      /** Duck music briefly during voice lines or heavy boss impacts. */
      duckMusic(durationSec = 1.2, level = 0.25): void {
        const now = Tone.now();
        this.musicBus.gain.cancelScheduledValues(now);
        this.musicBus.gain.rampTo(level, 0.08, now);
        this.musicBus.gain.rampTo(0.6, 0.35, now + durationSec);
      }

      /** Low-frequency energy [0..1] for beat-reactive lighting, bloom, or HUD pulse. */
      getBassEnergy(): number {
        if (!this.unlocked || this.muted) return 0;
        const bins = this.fft.getValue() as Float32Array;
        const db = (bins[1] + bins[2] + bins[3]) / 3;
        return Math.max(0, Math.min(1, (db + 90) / 70));
      }

      playPickup(combo = 0): void {
        if (!this.unlocked || this.muted) return;
        const notes = ["C5", "D5", "E5", "G5", "A5", "C6"];
        this.sfx.triggerAttackRelease(notes[combo % notes.length], "16n", Tone.now());
      }

      playExplosion(): void {
        if (!this.unlocked || this.muted) return;
        this.boom.triggerAttackRelease("C2", "8n", Tone.now());
      }

      dispose(): void {
        Tone.getTransport().stop();
        Tone.getTransport().cancel();
        this.sfx.dispose();
        this.boom.dispose();
        this.fft.dispose();
        this.musicBus.dispose();
        this.sfxBus.dispose();
        this.master.dispose();
      }
    }

R.adaptive_mandatory{
  Adaptive soundtrack architecture (Mandatory for Games & Intros)
  never ship a single flat static music loop
  wire game simulation state into adaptive music controller
  vertical stem layering + horizontal beat-synced transitions + live DSP modulation
}

R.stems{
  Vertical stem layering (intensity 0..1)
  generate 2–3 ACE-Step 1.5 stems (or Tone.js synth parts) at the exact same BPM and key
  e.g. explore (pads/bass), action (+drums/arps), climax (+lead/brass)
  sync them on Tone.getTransport(); smoothly ramp stem gains on gameplay state changes (setIntensity(v))
}

R.filters{
  Speed, tension & menu filters
  route musicBus through Tone.Filter(18000, "lowpass")
  sweep cutoff down to ~650 Hz when paused/in menus
  open it brightly during bursts/boosts
  scale Tone.getTransport().bpm.rampTo(baseBpm * (1 + 0.12 * speedNorm), 0.5) for racing/chase escalation
  (when using Tone.js synth/sequenced layers)
}

R.stings{
  Beat-synced horizontal transitions & stings
  quantize state changes, boss intros, level clears, and game-over stings to musical boundaries
  Tone.getTransport().scheduleOnce(() => triggerSting(), "@4n") (or "@1m")
  transitions always land on the beat
}

    export class AdaptiveSoundtrack {
      private readonly filter = new Tone.Filter(18000, "lowpass");
      private readonly gains: Record<"explore" | "action" | "climax", Tone.Gain>;
      private readonly players: Tone.Player[] = [];

      constructor(dest: Tone.ToneAudioNode, urls: Record<"explore" | "action" | "climax", string>) {
        this.filter.connect(dest);
        this.gains = {
          explore: new Tone.Gain(1).connect(this.filter),
          action: new Tone.Gain(0).connect(this.filter),
          climax: new Tone.Gain(0).connect(this.filter),
        };
        for (const [key, url] of Object.entries(urls) as Array<[keyof typeof this.gains, string]>) {
          const p = new Tone.Player({ url, loop: true }).connect(this.gains[key]).sync().start(0);
          this.players.push(p);
        }
      }

      /** Drive layers from gameplay intensity [0..1], speed [0..1], and pause state. */
      setState({ intensity, speed = 0, paused = false }: { intensity: number; speed?: number; paused?: boolean }): void {
        const t = Math.max(0, Math.min(1, intensity));
        Tone.getTransport().scheduleOnce((time) => {
          this.gains.explore.gain.rampTo(1 - t * 0.25, 0.35, time);
          this.gains.action.gain.rampTo(Math.min(1, t * 1.4), 0.35, time);
          this.gains.climax.gain.rampTo(Math.max(0, (t - 0.55) / 0.45), 0.35, time);
          const cutoff = paused ? 650 : 2800 + Math.max(t, speed) * 15200;
          this.filter.frequency.rampTo(cutoff, 0.25, time);
        }, "@4n");
      }

      dispose(): void {
        this.players.forEach((p) => p.dispose());
        Object.values(this.gains).forEach((g) => g.dispose());
        this.filter.dispose();
      }
    }

Ω.decomp{emulate=tsc --strict;src=ts;focus=[GameAudio buses/unlock/duck/FFT, AdaptiveSoundtrack stem gains+filter, Tone.getTransport, @4n quantize]}
⟧
```
