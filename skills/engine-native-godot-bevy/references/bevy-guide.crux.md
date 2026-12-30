---
generated: 2026-12-30 01:00
sourceChecksum: "3327174104"
cruxLevel: 40
beforeTokens: 677
afterTokens: 635
reducedBy: 6%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Bevy (Rust ECS) Setup & Offscreen Capture Guide

```crux
⟦CRUX:bevy-guide.md
Ρ{Bevy Rust ECS setup + offscreen capture}

R.high{
  1. keep every bevy_* crate pinned to exact same Bevy minor version
  2. [profile.dev] opt-level = 1
     [profile.dev.package."*"] opt-level = 3
     so dev builds stay playable
  3. verify current API shapes in ~/.cargo/registry/src/.../bevy-*
     ¬guess from older releases
  4. features = ["jpeg"] on bevy if glTF textures use .jpg
     (else textures silently load white)
  5. capture headless Linux w/ dedicated offscreen binary
     RenderTarget::Image + TimeUpdateStrategy::ManualDuration
     never windowed binary under virtual X
}

Φ.cargo{
  resolve latest stable: cargo add bevy; pin exact version
  [dependencies]
  bevy = { version = "0.18.0", features = ["jpeg"] }
    # replace with version resolved by `cargo add bevy`
  [profile.dev] opt-level = 1
  [profile.dev.package."*"] opt-level = 3
}

Π.layout{
  src/main.rs — minimal entrypoint launching App from lib.rs
  src/lib.rs — single App wiring (DefaultPlugins + GamePlugin)
  src/game/ — domain plugins (player, enemies, physics, UI, audio)
  src/bin/capture.rs — dedicated deterministic offscreen capture binary
  assets/ — runtime-loaded assets only
    (screenshots + raw generation inputs outside assets/)
}

Γ.capture{
  ¬capture windowed binary under virtual X on headless Linux
    (window init can panic)
  build src/bin/capture.rs reusing GamePlugin
  1. DefaultPlugins w/
     WindowPlugin { primary_window: None, exit_condition: ExitCondition::DontExit, ..default() }
     disable WinitPlugin; add ScheduleRunnerPlugin
  2. allocate target Image via world_mut().resource_mut::<Assets<Image>>()
     BEFORE camera + OnEnter systems run
     (deferred Commands allocation → black first frames)
  3. camera → RenderTarget::Image(handle)
     TimeUpdateStrategy::ManualDuration(Duration::from_secs_f64(1.0 / 30.0))
  4. save frames via Bevy Screenshot::image(handle) observer + encode:
     cargo run --bin capture -- frames screenshots/result 300
     ffmpeg -y -framerate 30 -i screenshots/result/frame%05d.png \
       -c:v libx264 -pix_fmt yuv420p -movflags +faststart screenshots/result/video.mp4
  5. check Bevy headless_renderer + screenshot examples in installed crate
     if any type name moved in resolved Bevy minor
}
⟧
```
