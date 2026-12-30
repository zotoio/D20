---
generated: 2026-12-30 01:00
sourceChecksum: "1674199385"
cruxLevel: 40
beforeTokens: 1012
afterTokens: 908
reducedBy: 10%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Feel: Tuning Order and Starting Values

```crux
⟦CRUX:feel-numbers.md
Ρ{Feel: tuning order+starting values; stiff|floaty controls, weak hits, camera+shake (Rung 2: Core Loop Feel / legacy stage 4)}
P.grey{still grey; change one thing at a time; game stays playable after every step}

Γ.feedback{most frequent action first; stop when it feels good
 1. pose|squash before and after
 2. short pause on contact
 3. flash on what was hit
 4. sound
 5. sparks
 6. knock-back
 7. a number, only if the player needs it
}
Κ.sounds{five sounds: action, hit, hurt, reward, end
 jsfxr (audio-and-music) for instant zero-asset arcade presets during Core Loop Feel; vary pitch by about 5%
 deeper genre feel/camera/input: gamedev-skills/awesome-gamedev-agent-skills (without installing its router)
}
P.a11y{always include screen-shake switch; respect reduced-motion; never flash full screen more than three times a second}

Ω.checkpoint{user replays core verb; multi-select feel tweaks (+ free-text other) from their feedback; advance once controls respond cleanly, feedback hits clearly, shake/reduced-motion toggles work}

Κ.starting{starting points, not rules; put in settings file, then tune by playing; adapted from seeconever/game-studio https://github.com/seeconever/game-studio (MIT)}

Φ.movement{
 key-press reaction: visible on next frame, never above 0.1 s
 coyote time: 0.10 s
 jump buffer: 0.12 s
 falling gravity: 1.6 to 2 times rising gravity
 lane change: 0.15 to 0.20 s
 dodge: 0.35 s long, no damage in first 0.2 s
}

Φ.hits{
 pause normal hit / heavy hit: 0.05 s / 0.12 s
 screen shake: 0.2 s, fading; rotate camera slightly instead of moving it
 knock-back: most of the distance in first 0.1 s
 no damage after being hit: 0.8 s, blinking player
 boss-attack warning: 0.6 to 0.9 s; later in fight never under 0.4 s
}

Φ.camera{
 follow delay: about 0.15 s
 look ahead: 1 to 2 s of travel
 wider view at top speed: +8 to +12 degrees
 frame-rate-independent smoothing: value += (target - value) * (1 - Math.exp(-dt / delay))
}

Γ.hitpause{pause inside the simulation, not by skipping frames, so bots and replays see the same thing
  if (this.pause > 0) {
    this.pause -= dt;
    return;
  }
}

Λ.sfx{five sounds with no files; Math.random() is fine here because sound does not change the rules
  let audio: AudioContext | undefined;

  /** Call `unlockAudio` from the first key press or tap; browsers block sound before that. */
  export function unlockAudio(): void {
    audio ??= new AudioContext();
    void audio.resume();
  }

  function tone(from: number, to: number, seconds: number, type: OscillatorType = "triangle", volume = 0.2): void {
    if (!audio) return;
    const vary = 1 + (Math.random() - 0.5) * 0.1;
    const start = audio.currentTime;
    const oscillator = new OscillatorNode(audio, { type, frequency: from * vary });
    const gain = new GainNode(audio, { gain: volume });
    oscillator.frequency.exponentialRampToValueAtTime(to * vary, start + seconds);
    gain.gain.exponentialRampToValueAtTime(0.001, start + seconds);
    oscillator.connect(gain).connect(audio.destination);
    oscillator.start(start);
    oscillator.stop(start + seconds);
  }

  export const sounds = {
    action: () => tone(320, 520, 0.09),
    hit: () => tone(180, 60, 0.14, "square"),
    hurt: () => tone(140, 45, 0.3, "sawtooth"),
    reward: () => tone(660, 990, 0.12),
    end: () => tone(440, 110, 0.7),
  };
}
⟧
```
