---
generated: 2026-12-30 01:00
sourceChecksum: "3565718537"
cruxLevel: 40
beforeTokens: 1042
afterTokens: 888
reducedBy: 15%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Phaser 4 Traps & v3 → v4 Migration Quick Reference

```crux
⟦CRUX:phaser4-traps.md
Ρ{Phaser 4 traps + v3→v4 migration}
Κ{verified=phaser@4.3.0 (phaserjs/phaser commit f23171b8)}

R.core{
  1. removed v3 APIs → table below
  2. default canvas 1024x768 (¬800x600)
     always position relative to this.scale.width + this.scale.height
     configure Phaser.Scale.FIT | RESIZE explicitly
  3. pixel-art: pixelArt: true (or antialias: false, roundPixels: true)
     because roundPixels defaults to false
  4. guard WebGL-only: Phaser.AUTO falls back to Canvas if WebGL fails
     check this.renderer.type === Phaser.WEBGL before
       enableFilters(), setLighting(true), Shader, Mesh2D, TilemapGPULayer
  5. typed event constants
     (Phaser.Input.Events.POINTER_DOWN, Phaser.Scenes.Events.SHUTDOWN)
     never raw typo-prone strings
  6. clean long-lived listeners on SHUTDOWN
     (this.scale, this.registry, this.game.events, this.sound)
     because DESTROY does not fire on scene restart
}

Λ.listener.pattern{
  PlayScene extends Phaser.Scene; super("Play")
  create:
    onResize=()=>this.layoutHud()
    this.scale.on(Phaser.Scale.Events.RESIZE, onResize)
    this.events.once(Phaser.Scenes.Events.SHUTDOWN, ()=>{
      this.scale.off(Phaser.Scale.Events.RESIZE, onResize)
    })
  layoutHud: const {width,height}=this.scale; position relative to width/height
}

Π.v3→v4{
  sprite.preFX.addGlow() / postFX / Phaser.FX
    → if (this.renderer.type === Phaser.WEBGL) {
        sprite.enableFilters(); sprite.filters.internal.addGlow(0xffff00); }
      (use filters.internal | filters.external)
  sprite.setTintFill(0xffffff) (only logs error in v4)
    → sprite.setTint(0xffffff).setTintMode(Phaser.TintModes.FILL)
  new Phaser.Geom.Point(x, y) → new Phaser.Math.Vector2(x, y)
  Phaser.Math.PI2 → Phaser.Math.TAU (2 * Math.PI)
  Phaser.Math.TAU (was PI / 2 in v3) → Phaser.Math.PI_OVER_2
  sprite.setPipeline('Light2D') → sprite.setLighting(true)
  BitmapMask / sprite.createBitmapMask() / setMask()
    → Filter Mask (obj.enableFilters(); obj.filters.external.addMask(...))
      GeometryMask is Canvas-only
  this.add.mesh(...) / this.add.plane(...) → Mesh2D (2D) | World3D (3D)
  new Phaser.Structs.Set() → native new Set()
}

P.runtime{
  default dims 1024x768: always read this.scale.width / this.scale.height
  filters on Canvas: enableFilters() is no-op; obj.filters === null
    guard this.renderer.type === Phaser.WEBGL + null-check obj.filters
  scene restart leaks: listeners on this.scale, this.game.events,
    this.registry, this.sound survive this.scene.restart()
    remove in this.events.once(Phaser.Scenes.Events.SHUTDOWN, ...)
  custom Game Objects: scene.add.existing(this)
    (+ scene.physics.add.existing(this) if Arcade Physics) in constructor
  2D physics:
    Arcade Physics for platformers, top-down, shmup AABB/circle
      (fast, predictable, zero WASM)
    Rapier 2D (@dimforge/rapier2d-compat — see physics-and-destruction)
      for polygon colliders, joints, stacked rigid bodies, CCD
  tile bleed on sub-pixel cameras: extrude tileset PNGs 1–2 px
    (or pixelArt: true + roundPixels: true + tileMargin/tileSpacing
     to addTilesetImage)
  mobile touch: this.input.addPointer(2) for multi-touch
    (virtual d-pad + action button)
    disable browser gesture scroll: touch-action: none on canvas container
}
⟧
```
