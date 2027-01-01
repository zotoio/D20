---
name: treegen-studio
description: "Author procedural trees, shrubs, rocks and terrain dressing with TreeGen Studio (SamG-Coder/ProcThreeTree 2.33.1) and export GLB LODs with wind for Three.js games. Use when a world needs palms, broadleaf trees, highland shrubs, boulders, foliage kits, rock dressing, recipe-based plants, or a GLB hand-off into a game asset manifest with Draco or KTX2 compression."
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.6.1"
  repos: SamG-Coder/ProcThreeTree
---

# TreeGen Studio

Build biome foliage and rock dressing from TreeGen Studio recipes, then hand GLB LODs to the Three.js game. Done means each shipped plant or rock has a pinned recipe, measured triangle counts, a mobile LOD, and a recorded source.

## Always-on rules

- Pin `SamG-Coder/ProcThreeTree` at commit `0a246aff3b4439c457edbe6ea6d10490749690b3` (package version 2.33.1, MIT). Do not install an unpinned `main` checkout.
- Keep EZ-Tree for small runtime forests. Use TreeGen when the game needs a library species, a rock, a shrub, or an authored GLB kit.
- Export with the `game` profile for desktop LOD0 and the `mobile` profile for phones. Do not ship the editor `full` / close-up mesh.
- Bind any local Studio or export server to `127.0.0.1`. The upstream Vite config does not set a host; pass `--host 127.0.0.1` if you run `pnpm run dev`.
- TreeGen peers `three@^0.187.0`. Runtime playback of exported GLBs can use the game's Three.js; live `createTree()` in a 0.188 game needs a compatibility check first.
- After export, compress with Draco for meshes and KTX2 for textures, then register the files in the game's Three.js asset manifest. Keep the uncompressed GLB as the authoring source.

## Intent decision table

| Intent or trigger | What to do | Load reference / run script |
| --- | --- | --- |
| Palms, broadleaf trees, shrubs, rocks or terrain dressing | Pick a library species, seed it, export game and mobile LODs | `references/export-and-pipeline.md`; run `node scripts/export_glb.mjs --help` |
| Need a small runtime forest instead of authored GLBs | Prefer EZ-Tree unless a named species or rock is required | `../engine-3d-threejs/references/ez-tree-and-pbr.md` |
| Hand GLBs to a D20 Three.js game | Draco + KTX2, triangle budgets, manifest paths, trunk colliders | `references/export-and-pipeline.md` |
| Check the sample kit | Palm, gorse and granite boulder proofs live under `docs/examples/treegen/` | `references/export-and-pipeline.md` |

## Done when

- The checkout matches the pinned commit.
- Desktop uses the `game` LOD chain and mobile uses the `mobile` chain.
- Each GLB is listed with triangle count, file size, seed and species.
- Compressed files are what the game loads; collision uses a trunk or rock proxy, never leaf cards.
