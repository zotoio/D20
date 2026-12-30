---
generated: 2026-12-30 01:00
sourceChecksum: "625429334"
cruxLevel: 40
beforeTokens: 1533
afterTokens: 1347
reducedBy: 12%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# `zoto` Intro Video and Adaptive Soundtrack Mastering

```crux
⟦CRUX:intro-video.md
Ρ{zoto intro video+adaptive soundtrack; produce, score, verify, embed (Rung 8 / legacy Stage 8)}
Κ{script paths relative to package-and-ship; run cmds from game project+prefix that folder}

P.studio{
 ⊛ all games must have creative and engaging intro videos, rendered on zoto
 ⊛ all intros and games must have an adaptive soundtrack
 ∀finished game: short high-craft intro; never silent software-rendered clip; never static title screen; never flat static music loop
 ¬start during quick-win slice
}

Γ.gpu{real GPU hardware (zoto RTX 4090); GPU-accelerated; never SwiftShader|CPU fallback
 Browser (Three.js / Phaser 4): choreographed camera+gameplay vs http://127.0.0.1:5188 w/ hardware GPU Chromium (--enable-gpu, real WebGL2/WebGPU), or headed GPU window w/ ffmpeg (x11grab / NVENC h264_nvenc). scripts/capture_webgl_60fps.mjs: deterministic 1080p60 w/ --headed, --choreography, --nvenc
 Godot 4: godot --write-movie artifacts/intro_raw.avi --fixed-fps 60 | hardware display capture on zoto
 Bevy / Unity / Unreal: offscreen|sequencer frames at 60 fps on zoto; encode w/ ffmpeg
}

Γ.trailer{10–25 seconds; 1280x720|1920x1080; 30–60 fps
 0–3 s Hook & World: dramatic camera sweep|atmospheric establishing beat; low-intensity explore stem, gentle fade-in, subtle low-pass opening into the reveal
 3–12 s Core Action & Juice: choreographed real gameplay (signature verb, enemy pressure, hits/VFX, escalating stakes); crossfade to high-energy action/climax stem on cut|action beat; duck under narration; timed jsfxr stings
 12–18 s Payoff & Title Sting: clean climax into readable game title+tagline; drop bed into resonant musical resolution + jsfxr title sting
}

Γ.audio{adaptive soundtrack + real mixed audio mandatory; never silent; never flat static loop
 master from audio-and-music: BPM/key-locked ACE-Step / Tone.js stems (atmospheric opening → action escalation, speed/intensity beats, title resolution), ducked under Kokoro-82M narration, punctuated by jsfxr impact/UI stings
 keep track MusicSeed
 loudness-normalize -14 LUFS; encode H.264 yuv420p + AAC w/ -movflags +faststart
 mix stems, narration, stings onto GPU capture (adjust delays to cut points):

  # explore -> action on beat (3.0s), duck under Kokoro narration, timed jsfxr sting, -14 LUFS.
  # asplit: a filter label can be consumed once. apad: stops the sidechain cutting the bed when narration ends.
  ffmpeg -y \
    -i artifacts/intro_raw_gpu.mp4 \
    -i assets/audio/stem_explore.ogg \
    -i assets/audio/stem_action.ogg \
    -i assets/voice/intro_vo.wav \
    -i assets/sfx/title_sting.wav \
    -filter_complex "\
      [1:a]volume=0.40,afade=t=in:st=0:d=0.6,afade=t=out:st=13.5:d=1.5[s1]; \
      [2:a]volume=0.45,afade=t=in:st=3.0:d=1.0,afade=t=out:st=13.5:d=1.5[s2]; \
      [s1][s2]amix=inputs=2:normalize=0[bgm]; \
      [3:a]adelay=800|800,volume=1.0,asplit=2[vo][vokey]; \
      [4:a]adelay=11200|11200,volume=0.9[sting]; \
      [vokey]apad[key]; \
      [bgm][key]sidechaincompress=threshold=0.04:ratio=6:attack=25:release=250[ducked]; \
      [ducked][vo][sting]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]" \
    -map 0:v:0 -map "[aout]" \
    -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart \
    -c:a aac -b:a 192k -ar 48000 \
    public/assets/intro.mp4

 if audio already mixed into one file: intro_video.mjs master applies loudness target and encoding settings
}

Ω.verify{active non-silent audio track; mean_volume of -91 dB is digital silence
  ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate -of compact public/assets/intro.mp4
  ffmpeg -i public/assets/intro.mp4 -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume"
 intro_video.mjs check runs both; exits 1 on missing|silent track
 watch the video; run Jev gameplay visual-QA gate on its keyframes
}

Γ.poster{peak visual frame; never frame 0 if video fades in from black
  ffmpeg -y -ss 00:00:06 -i public/assets/intro.mp4 -frames:v 1 -q:v 2 public/assets/intro-poster.png
}

Γ.readme{embed in game README.md; clickable poster fallback keeps preview on GitHub even where inline <video> tags don't autoplay

  ## Intro Video

  [![Watch the intro video](public/assets/intro-poster.png)](public/assets/intro.mp4)

  <video src="public/assets/intro.mp4" poster="public/assets/intro-poster.png" controls playsinline width="100%"></video>

 GitHub-hosted releases|PRs where raw repo MP4 needs external hosting|GitHub user-attachment drag-and-drop: keep clickable poster linked to hosted video URL; commit poster PNG
}

Γ.attract{optional in-game attract/intro: play public/assets/intro.mp4 (or live scripted camera attract w/ same adaptive audio cues) on title screen; instant skip on any key, click|tap; mute toggle}

Λ.intro{
  node scripts/intro_video.mjs check <mp4>
  node scripts/intro_video.mjs poster <mp4> [--at 00:00:06] [--out <png>]
  node scripts/intro_video.mjs master <input> --out <mp4> [--lufs -14]
  node scripts/intro_video.mjs readme-embed --video <path> --poster <path>
  node scripts/intro_video.mjs --help
 needs ffmpeg and ffprobe
}
⟧
```
