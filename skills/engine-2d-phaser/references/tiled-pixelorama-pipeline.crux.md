---
generated: 2026-12-30 01:00
sourceChecksum: "2461417070"
cruxLevel: 40
beforeTokens: 1268
afterTokens: 1061
reducedBy: 16%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Tiled & Pixelorama Headless Asset Pipeline

```crux
⟦CRUX:tiled-pixelorama-pipeline.md
Ρ{Tiled + Pixelorama headless asset pipeline → Phaser 4}

R.layout{
  editable art/map sources in art-src/ (outside public/)
  export runtime JSON + PNG into public/assets/
}

R.phaser{
  Tiled → Phaser 4: export Tiled JSON (.tmj / .json)
    embedded tilesets | relative image paths
    this.load.tilemapTiledJSON("level1", "assets/maps/level1.json")
    collision: custom boolean collides: true
      layer.setCollisionByProperty({ collides: true })
  Pixelorama → Phaser 4: keep .pxo outside public/
    export deterministic PNG spritesheets + JSON via Pixelorama headless CLI
  pixelfx can render effects to spritesheets for Phaser (see vfx-and-particles)
  generated maps: procedural-levels solver → grid of tile names
    map each → tile number; this.make.tilemap({ data, tileWidth, tileHeight })
  start grey: this.add.rectangle(...) in role colours
    until fun check in greybox-and-feel passes
}

E.tiled{mapeditor/tiled v1.12+}

Λ.tiled.cli{
  tiled --export-map json --embed-tilesets art-src/maps/level-01.tmx public/assets/maps/level-01.json
  tiled --export-tileset json art-src/maps/dungeon.tsx public/assets/maps/dungeon.json
}

Λ.tiled.load{
  preload:
    this.load.image("tiles", "assets/maps/dungeon-tiles.png")
    this.load.tilemapTiledJSON("level1", "assets/maps/level-01.json")
  create:
    map=this.make.tilemap({ key: "level1" })
    tileset=map.addTilesetImage("dungeon", "tiles", 16, 16, 1, 2)
    ¬tileset → throw new Error("Tileset name must match Tiled tileset name")
    ground=map.createLayer("Ground", tileset, 0, 0)
    walls=map.createLayer("Walls", tileset, 0, 0)
    walls?.setCollisionByProperty({ collides: true })
    spawns=map.getObjectLayer("Spawns")?.objects ?? []
    ∀obj type==="player" → this.spawnPlayer(obj.x ?? 0, obj.y ?? 0)
}

P.tiled.sec{
  JS scripting API (Process, TextFile, XMLHttpRequest) unsandboxed by design
  keep project extensions disabled when opening 3rd-party .tiled-project
    (Tiled disables them by default for untrusted projects)
    never enable w/o auditing every .js script first
  never trust custom commands embedded in 3rd-party Tiled project files
}

P.tiled.licence{
  editor + plugins GPL-2.0-or-later (libtiled BSD-2-Clause)
  exporting JSON/TMX maps you drew puts no GPL requirement on your game
  ¬link GPL Tiled editor code into a non-GPL binary
}

E.pixelorama{Orama-Interactive/Pixelorama v1.2+}

Λ.pixelorama.cli{
  ⊛ -- separator between Godot system options and Pixelorama CLI options
  pixelorama --headless --quit -- \
    --export --spritesheet --json \
    -o public/assets/sprites/hero.png \
    art-src/sprites/hero.pxo
  pixelorama --headless --quit -- \
    --export --spritesheet --tag "run" --scale 2 \
    -o public/assets/sprites/hero-run.png \
    art-src/sprites/hero.pxo
  pixelorama --headless --quit -- \
    --export --spritesheet --sheet_tags_as_separate_files \
    -o public/assets/sprites/hero.png \
    art-src/sprites/hero.pxo
}

Λ.pixelorama.load{
  preload: this.load.spritesheet("hero", "assets/sprites/hero.png",
    { frameWidth: 32, frameHeight: 32 })
  create: this.anims.create({
    key: "hero-run",
    frames: this.anims.generateFrameNumbers("hero", { start: 0, end: 5 }),
    frameRate: 10, repeat: -1 })
}

⊛P.pixelorama.sec{
  only open .pxo / .kra from trusted authors
  Pixelorama on Godot 4 calls str_to_var() on parsed .pxo (data.json) + .kra fields
    + get_var(true) on local clipboard file
  Godot 4 str_to_var() can instantiate Object(GDScript, ...) on parse
    never open untrusted 3rd-party .pxo or .kra in Pixelorama
  never install unreviewed Pixelorama extensions
    only enable extensions whose .pck / GDScript source you trust
    (.pck packs run arbitrary GDScript w/ full local Godot process privileges)
  ¬3rd-party unpatched MCP wrappers
    prefer Pixelorama built-in --headless CLI over unreviewed 3rd-party MCP
    (CVE-2026-147567 affected an external Pixelorama MCP wrapper via path traversal)
}
⟧
```
