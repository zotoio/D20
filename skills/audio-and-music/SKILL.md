---
name: audio-and-music
description: Build procedural Web Audio soundtracks, SFX, and adaptive game audio with Tone.js (v15+) and generate full-length custom game music tracks with ACE-Step 1.5 (local FastAPI server or API) plus seamless equal-power crossfade looping. Covers AudioContext gesture unlock, Tone.getTransport(), synth pooling and disposal, ACE-Step 1.5 hardened env-var client, loopback binding, and model/checkpoint security rules. Use for game music, SFX, adaptive audio, or seamless loop creation.
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.0.0"
  repos: Tonejs/Tone.js, ACE-Step/ACE-Step-1.5, htdt/godogen
---

# Game Audio & Music: Tone.js + ACE-Step 1.5

Use **Tone.js** (`tone@^15.1.22`, MIT) for zero-asset procedural SFX, chiptune/synth soundtracks, and adaptive beat-synced music directly in code, and **ACE-Step 1.5** (MIT) for rich AI-generated instrumentals, boss themes, and ambience loops.

## 1. Procedural Music & SFX (`Tone.js` v15+)

```bash
pnpm add tone
```

### Non-Negotiable Browser Audio Rules
1. **Unlock on first user gesture:** Browsers block `AudioContext` until a click, tap, or keydown. Call `await Tone.start()` inside your first input handler, never at top-level module load.
2. **Use `Tone.getTransport()`** (Tone v15 deprecated the legacy `Tone.Transport` singleton property).
3. **Never allocate synths inside hit/fire callbacks:** Pre-allocate a small `Tone.PolySynth` / `Tone.MembraneSynth` / `Tone.NoiseSynth` pool at startup and trigger notes with `Tone.now()`.
4. **Pause cleanly on hidden tabs** (`document.visibilitychange`) and expose a mute toggle persisted in `localStorage`.
5. **Dispose on scene teardown:** Call `.dispose()` on synths, effects, loops, and `Tone.getTransport().cancel()` so restarts never double-layer music.

```ts
import * as Tone from "tone";

export class GameAudio {
  private unlocked = false;
  private muted = false;
  private readonly master = new Tone.Gain(0.75).toDestination();
  private readonly sfx = new Tone.PolySynth(Tone.Synth, {
    oscillator: { type: "triangle" },
    envelope: { attack: 0.005, decay: 0.12, sustain: 0.05, release: 0.15 },
  }).connect(this.master);
  private readonly boom = new Tone.MembraneSynth({
    pitchDecay: 0.06,
    octaves: 5,
    envelope: { attack: 0.002, decay: 0.35, sustain: 0, release: 0.2 },
  }).connect(this.master);

  async unlock(): Promise<void> {
    if (this.unlocked) return;
    await Tone.start();
    this.unlocked = true;
  }

  setMuted(muted: boolean): void {
    this.muted = muted;
    this.master.gain.rampTo(muted ? 0 : 0.75, 0.05);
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
    this.master.dispose();
  }
}
```

## 2. AI Music Generation (`ACE-Step 1.5`)

Read `references/acestep-workflow.md` for local GPU setup, caption/BPM/key prompting, and security hardening.

Use the hardened env-var client bundled with this skill (never store API keys in plaintext `config.json` and never pass keys on CLI argv):

```bash
# Against a local loopback ACE-Step 1.5 server (default http://127.0.0.1:8001)
python3 <this-skill-dir>/scripts/acestep_client.py health

python3 <this-skill-dir>/scripts/acestep_client.py generate \
  --caption "16-bit synthwave dungeon exploration, driving bassline, crisp arpeggios, instrumental only" \
  --bpm 120 --key-scale "D minor" --duration 32 \
  -o assets/audio/dungeon_raw.mp3
```

## 3. Seamless Equal-Power Audio Loops

AI-generated tracks rarely loop cleanly at the raw end. Cut a bar-aligned seamless loop with equal-power crossfading (`ffmpeg`/`ffprobe` + `numpy` required):

```bash
python3 <this-skill-dir>/scripts/loop_audio.py assets/audio/dungeon_raw.mp3 \
  --bpm 120 --bars 8 --start-bars 2 --xfade 0.5 \
  -o public/assets/audio/dungeon_loop.ogg
```

Write `.ogg` (Ogg Vorbis) for Godot/Bevy and `.ogg` + `.mp3` fallback (or `.webm`/`.m4a`) when targeting Safari/iOS browsers.

## 4. ACE-Step 1.5 Security Guardrails (From Audit)

- **Bind loopback only (`--host 127.0.0.1`)** unless `ACESTEP_API_KEY` is explicitly set (avoid ACE-Step's `run_api_server.sh` and Docker defaults that expose `0.0.0.0` unauthenticated).
- **Secrets in env vars only:** Set `ACESTEP_API_KEY` in the environment; never write keys into `.claude/skills/acestep/scripts/config.json`.
- **Untrusted checkpoints & Hugging Face models:** ACE-Step loads models with `trust_remote_code=True` and loads LoRA training states with `weights_only=False` in `training_v2/trainer_helpers.py`. Only load official pinned ACE-Step checkpoints/revisions, never untrusted third-party `.pt` checkpoints.
- **Avoid `acestep-simplemv` upstream `render.mjs`:** Its `getAudioDuration()` interpolates file paths into `execSync` shell strings (command injection); do not use it on untrusted filenames.
- **Avoid `requirements-rocm*.txt` stale pins** (old `pillow==9.5.0` / `orjson` CVEs); install current patched dependencies in a dedicated virtualenv.
