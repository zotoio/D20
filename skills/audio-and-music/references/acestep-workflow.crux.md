---
generated: 2026-12-30 01:00
sourceChecksum: "2818583888"
cruxLevel: 40
beforeTokens: 1187
afterTokens: 1128
reducedBy: 5%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# ACE-Step 1.5 Local & API Music Workflow

```crux
⟦CRUX:acestep-workflow.md
Ρ{ACE-Step 1.5 local+API music workflow; compose instrumentals, boss themes, biome loops, stems, intro scores; cut seamless loops}

Κ.verified{
  ACE-Step/ACE-Step-1.5@2e59c9d0 MIT — recommended primary local music engine; faster; supports ACESTEP_API_KEY; MIT code & weights
  ACE-Music/ACE-Step v1@2571b814 Apache-2.0 — legacy checkpoints only
}

P.v1_forbid{
  ¬run v1 infer-api.py | trainer-api.py
  both hardcode unauthenticated 0.0.0.0:8000
  infer-api.py also accepts arbitrary output_path writes
}

Λ.client{
  hardened env-var client @ <this-skill-dir>/scripts/acestep_client.py
  loopback http://127.0.0.1:8001 default
  ¬store keys in plaintext config.json | CLI flags
  Usage: python3 <this-skill-dir>/scripts/acestep_client.py {health,generate} [options]
  (--help, generate --help)
  Env: ACESTEP_API_URL (default http://127.0.0.1:8001), ACESTEP_API_KEY
}

    python3 <this-skill-dir>/scripts/acestep_client.py health

    # CLI syntax example only — replace caption, BPM, and key with the user's own game mood
    python3 <this-skill-dir>/scripts/acestep_client.py generate \
      --caption "<mood, instrumentation, energy from the user's brief>, instrumental only" \
      --bpm 120 --key-scale "D minor" --duration 32 \
      -o assets/audio/track_raw.mp3

Λ.loop{
  bar-aligned seamless loop; equal-power crossfade; ffmpeg/ffprobe + numpy
  Usage: python3 <this-skill-dir>/scripts/loop_audio.py <input> -o <out.ogg|.mp3|.wav|.flac> (--bpm N --bars N | --length S)
  (--help for options)
  write .ogg (Ogg Vorbis) for Godot/Bevy/Unity
  write .ogg + .mp3/.m4a fallback for Safari/iOS browsers
}

    python3 <this-skill-dir>/scripts/loop_audio.py assets/audio/track_raw.mp3 \
      --bpm 120 --bars 8 --start-bars 2 --xfade 0.5 \
      -o public/assets/audio/track_loop.ogg

P.server{
  ¬run upstream run_api_server.sh as-is
  it hardcodes --host 0.0.0.0 w/o requiring auth
  it activates a hardcoded conda path
  start ACE-Step 1.5 on loopback + API key
}

    export ACESTEP_API_KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')"
    python -m acestep.api.server_cli --host 127.0.0.1 --port 8001

P.lan{
  expose ACE-Step across trusted private LAN → terminate TLS via reverse proxy
  enforce ACESTEP_API_KEY on every request
  ¬enable TensorBoard on shared networks
  start_tensorboard spawns --bind_all on port 6006
}

R.prompt_loop{
  put genre, mood, instrumentation first
  example: "Cozy acoustic tavern theme, lute, wooden flute, soft bodhran percussion, warm fireplace ambience, instrumental only, no vocals"
  always specify --bpm, --key-scale, --duration so scripts/loop_audio.py --bpm <BPM> --bars <N> cuts on exact bar boundaries
  request extra tail bars: generate 12–16 bars when needing 8-bar loop
  --start-bars 2 skips intro fade-in; leaves audio after bar 10 for equal-power crossfade tail
  adaptive stems: generate 2–3 tracks at exact same BPM and key
  e.g. Explore low intensity; Combat drums+brass
  crossfade gain nodes in Tone.js on bar boundaries: Tone.getTransport().scheduleOnce(..., "@1m")
}

Λ.remote{
  target HTTPS ACE-Step endpoint instead of local 127.0.0.1:8001
}

    export ACESTEP_API_URL="https://api.acemusic.ai"
    export ACESTEP_API_KEY="..."
    python3 <this-skill-dir>/scripts/acestep_client.py generate --caption "..." -o out.mp3

P.client_url{
  acestep_client.py rejects non-HTTPS remote URLs
  plain http:// allowed only for loopback 127.0.0.1 / localhost / ::1
  never writes credentials to disk
}

P.legacy_v1{
  prefer ACE-Step 1.5 (MIT) for all new work
  if must run existing v1 checkpoint from ACE-Music/ACE-Step (2571b814):
  ¬run infer-api.py | trainer-api.py directly
  both hardcode uvicorn.run(app, host="0.0.0.0", port=8000) w/ no authentication
  infer-api.py writes directly to caller-supplied output_path (arbitrary file write)
  keep Gradio GUI on loopback:
  python3 acestep/gui.py --server_name 127.0.0.1 --share false
  shell guard blocks --server_name 0.0.0.0 and --share
  official weights only
  v1 pipeline_ace_step.py calls torch.load without weights_only=True
  LangSegment.py unpickles a langid model
  trainer.py loads m-a-p/MERT-v1-330M with trust_remote_code=True
  ¬load untrusted third-party .pt/.ckpt files
}
⟧
```
