---
generated: 2026-12-30 01:00
sourceChecksum: "1308246655"
cruxLevel: 40
beforeTokens: 435
afterTokens: 428
reducedBy: 2%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Bundled Tile Solver

```crux
⟦CRUX:tile-solver.md
Ρ{bundled tile solver; rooms, corridors, caves, streets from seed; exit reachability}

Κ{
  tiles described by what is on each edge
  two tiles can touch when shared edge has same label
  solver fills grid » walks start→exit
  rejects any level where most walkable tiles are cut off
  assets/tile-solver.mjs
  assets/example-tiles.json = reference case study / technical fixture only
    write tiles for the user's own game
}

Λ.runtime{
  copy assets/tile-solver.mjs into the game for run time
  no dependencies; works in the browser
  import { generateLevel } from "./tile-solver.mjs";
  const level = generateLevel(tileset, { width: 24, height: 10, seed: 7 });
  # level.start, level.exit, level.walkLength,
  # level.cells[y * level.width + x] = { name, turn }
}

Φ.tileset{
  sockets: edge labels in order north, east, south, west
  turns: quarter turns allowed: 1, 2, or 4
  open: labels a player can walk through
  edge: label every outer border must have
  weight: more|less common
  more junctions → more loops; more dead ends → more secrets
}

R.seeds{
  same seed → same level
  show seed on results screen so players can share it
  no playable level → throws + says whether tiles clashed | areas cut off
    ⊛ do not catch this and use a broken level
}

Λ.script{
  node <this-skill-dir>/scripts/generate_level.mjs <this-skill-dir>/assets/example-tiles.json --width 24 --height 10 --seed 7 --preview
  run with --help for options and exit codes
}
⟧
```
