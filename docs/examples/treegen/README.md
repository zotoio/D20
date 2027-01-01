# TreeGen Studio proof exports

These GLBs were baked on `zoto` from `SamG-Coder/ProcThreeTree` commit `0a246aff3b4439c457edbe6ea6d10490749690b3` (2.33.1) with `skills/treegen-studio/scripts/export_glb.mjs --samples --profile game`. Export compresses every LOD: Draco geometry, KTX2 ETC1S albedo, KTX2 UASTC normals and ORM, atlas, weld, dedupe and prune. They are plugin examples.

| Folder | Species | Seed | LOD0 / LOD2 tris | LOD0 before | LOD0 after |
| --- | --- | --- | --- | --- | --- |
| `aegis-coconut-palm/` | Coconut Palm | 7 | 9,468 / 3,832 | 3,488,180 | 1,155,844 |
| `highland-western-gorse/` | Western Gorse | 11 | 27,920 / 6,170 | 10,380,236 | 1,857,632 |
| `highland-granite-boulder/` | Granite Boulder | 3 | 2,700 / 300 | 1,974,716 | 670,036 |

| Folder | LOD1 before → after | LOD2 before → after |
| --- | --- | --- |
| `aegis-coconut-palm/` | 3,243,996 → 1,117,312 | 3,076,764 → 1,089,476 |
| `highland-western-gorse/` | 9,247,496 → 1,653,260 | 7,829,816 → 1,515,320 |
| `highland-granite-boulder/` | 1,923,152 → 663,836 | 1,902,220 → 661,052 |

Each folder also has `LOD1.glb`, `lod.json`, `recipe.json`, `stats.json` and `compression.json`. The palm includes a trunk `collision.json`.
