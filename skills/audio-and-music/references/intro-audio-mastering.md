# Intro Video Audio Mastering

Use when: scoring and mixing the soundtrack of a `zoto`-rendered intro video.

Every game **and** its `zoto`-rendered intro video must feature an **adaptive soundtrack** — never silent and never a flat static loop (video capture, loudness and mux procedure: `../package-and-ship/references/intro-video.md`). Build the intro audio dynamically across the video's beats:
- **0–3 s (World Hook):** Atmospheric low-intensity stem (`explore`), gentle fade-in, subtle low-pass filter opening into the reveal.
- **3–12 s (Action Escalation):** Crossfade in the high-energy stem (`action`/`climax`) synchronized on the cut/action beat, ducking smoothly under `Kokoro-82M` narration and punctuating impacts with timed `jsfxr` stings.
- **12–18 s (Payoff & Title Sting):** Drop the bed cleanly into a resonant musical resolution + `jsfxr` title sting, loudness-normalized to `-14 LUFS`.

```bash
# Dynamically transition explore -> action stems on beat (3.0s), duck under Kokoro narration,
# layer timed jsfxr stings, normalize to -14 LUFS, and mux with the zoto GPU video capture:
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
    [3:a]adelay=800|800,volume=1.0[vo]; \
    [4:a]adelay=11200|11200,volume=0.9[sting]; \
    [bgm][vo]sidechaincompress=threshold=0.04:ratio=6:attack=25:release=250[ducked]; \
    [ducked][vo][sting]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]" \
  -map 0:v:0 -map "[aout]" \
  -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart \
  -c:a aac -b:a 192k \
  public/assets/intro.mp4

# Verify non-silent audio stream exists (mean_volume must NOT be -91 dB / silent):
ffprobe -v error -select_streams a -show_entries stream=codec_name,sample_rate,channels -of compact public/assets/intro.mp4
ffmpeg -i public/assets/intro.mp4 -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume"
```
