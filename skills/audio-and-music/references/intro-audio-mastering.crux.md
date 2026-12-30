---
generated: 2026-12-30 01:00
sourceChecksum: "223744803"
cruxLevel: 40
beforeTokens: 383
afterTokens: 419
reducedBy: -9%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Intro Video Audio Mastering

```crux
⟦CRUX:intro-audio-mastering.md
Ρ{score+mix soundtrack of zoto-rendered intro video}

R.adaptive{
  every game AND its zoto-rendered intro video must feature adaptive soundtrack
  ¬silent; ¬flat static loop
  video capture, loudness and mux procedure: `../package-and-ship/references/intro-video.crux.md`
}

Π.beats{
  0–3 s World Hook: atmospheric low-intensity stem (explore); gentle fade-in; subtle low-pass filter opening into the reveal
  3–12 s Action Escalation: crossfade in high-energy stem (action/climax) synchronized on the cut/action beat
  duck smoothly under Kokoro-82M narration; punctuate impacts with timed jsfxr stings
  12–18 s Payoff & Title Sting: drop the bed cleanly into resonant musical resolution + jsfxr title sting
  loudness-normalized to -14 LUFS
}

R.mix{
  mix stems, narration and stings with the asplit command in `../package-and-ship/references/intro-video.crux.md`
  keeps narration on both the output and the ducking key
  a filter label can only do that with asplit
  keep its delays in step with the beats above
}

Λ.verify_nonsilent{
  mean_volume must NOT be -91 dB / silent
}

    # Verify non-silent audio stream exists (mean_volume must NOT be -91 dB / silent):
    ffprobe -v error -select_streams a -show_entries stream=codec_name,sample_rate,channels -of compact public/assets/intro.mp4
    ffmpeg -i public/assets/intro.mp4 -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume"
⟧
```
