---
name: treegen-studio
description: "Default tool for trees, shrubs, plants, grass cards, rocks and foliage dressing. Author with TreeGen Studio (SamG-Coder/ProcThreeTree 2.33.1), export GLB LODs with wind, and compress every shipped GLB with Draco plus KTX2. Use when a world needs palms, broadleaf trees, shrubs, grass, boulders, foliage kits, rock dressing, or recipe-based plants."
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.7.0"
  repos: SamG-Coder/ProcThreeTree
---

# TreeGen Studio

Build biome foliage and rock dressing from TreeGen Studio recipes, then hand GLB LODs to the Three.js game. Done means each shipped plant or rock has a pinned recipe, measured triangle counts, a mobile LOD, and a recorded source.

## Always-on rules

- Pin `SamG-Coder/ProcThreeTree` at commit `0a246aff3b4439c457edbe6ea6d10490749690b3` (package version 2.33.1, MIT). Do not install an unpinned `main` checkout.
- TreeGen Studio is the default for trees, shrubs, plants, grass cards, rocks and foliage dressing. EZ-Tree, Blender and WeedsJS are fallbacks for this category.
- Export with the `game` profile for desktop LOD0 and the `mobile` profile for phones. Do not ship the editor `full` / close-up mesh.
- Bind any local Studio or export server to `127.0.0.1`. The upstream Vite config does not set a host; pass `--host 127.0.0.1` if you run `pnpm run dev`.
- TreeGen peers `three@^0.187.0`. Runtime playback of exported GLBs can use the game's Three.js; live `createTree()` in a 0.188 game needs a compatibility check first.
- Compression is mandatory. `export_glb.mjs` dedupes, prunes, welds, resizes and atlases textures, writes KTX2 (ETC1S albedo, UASTC normals and ORM) with pinned `toktx`, and Draco-compresses geometry. Atlasing keeps tiled bark maps separate so REPEAT sampling survives, shares one tile layout across a material's maps, and transforms UVs once. The export fails when a LOD exceeds its tier triangle budget. Games load the compressed GLB.

## Intent decision table

| Intent or trigger | What to do | Load reference / run script |
| --- | --- | --- |
| Trees, shrubs, plants, grass cards, rocks or foliage dressing | Pick a library species, seed it, export game and mobile LODs. Compression and the budget check run inside the export | `references/export-and-pipeline.md`; run `node scripts/export_glb.mjs --help` |
| TreeGen cannot make the required plant or the runtime must grow a tiny forest from code | Fall back to EZ-Tree, WeedsJS grass, or a Blender sculpt | `../engine-3d-threejs/references/ez-tree-and-pbr.md` |
| Hand GLBs to a D20 Three.js game | Ship the compressed Draco + KTX2 files, triangle budgets, manifest paths, trunk colliders | `references/export-and-pipeline.md` |
| Check the sample kit | Palm, gorse and granite boulder proofs live under `docs/examples/treegen/` | `references/export-and-pipeline.md` |

## Done when

- The checkout matches the pinned commit.
- Desktop uses the `game` LOD chain and mobile uses the `mobile` chain.
- Each GLB is listed with triangle count, file size, seed and species.
- Each LOD has a size and triangle report, and the export stopped if a tier budget was exceeded.
- Compressed files are what the game loads; collision uses a trunk or rock proxy, never leaf cards.
