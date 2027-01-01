# TreeGen export and D20 pipeline hand-off

Use when: exporting a TreeGen plant or rock, or putting that GLB into a Three.js game.

Verified against `SamG-Coder/ProcThreeTree` commit `0a246aff3b4439c457edbe6ea6d10490749690b3` (2.33.1) on `zoto`.

## Pin and checkout

TreeGen is an authoring tool, not a game runtime dependency. Do not vendor the repository into the plugin.

```bash
git clone https://github.com/SamG-Coder/ProcThreeTree.git
git -C ProcThreeTree checkout --detach 0a246aff3b4439c457edbe6ea6d10490749690b3
pnpm --dir ProcThreeTree import
pnpm --dir ProcThreeTree install --frozen-lockfile
```

The npm package name is `threejs-tree-gen`. It is **not** published to the npm registry. Install from the pinned GitHub release tarball only if a game must generate trees at runtime:

```bash
pnpm add three@0.187.0 https://github.com/SamG-Coder/ProcThreeTree/releases/download/v2.33.1/threejs-tree-gen-2.33.1.tgz
```

Prefer baked GLBs for shipping. Runtime generation is for lookdev.

If you open Studio locally:

```bash
pnpm --dir ProcThreeTree run dev -- --host 127.0.0.1
```

## Headless GLB export with LODs and wind

`scripts/ptt.js` writes TreeGen's `.ptt` recipe pack. GLB export needs a browser canvas because the editor converts bark and leaf maps before `GLTFExporter`. Use the plugin helper:

```bash
node <this-skill-dir>/scripts/export_glb.mjs --species "Coconut Palm" --seed 7 --profile game --out ./foliage
node <this-skill-dir>/scripts/export_glb.mjs --species "Granite Boulder" --seed 3 --rock --profile mobile --out ./rocks
node <this-skill-dir>/scripts/export_glb.mjs --samples --out docs/examples/treegen
```

The helper clones the pin into `~/.cache/d20-treegen`, serves it on `127.0.0.1`, and writes:

- `LOD0.glb`, `LOD1.glb`, `LOD2.glb` from `lodBundle()` (`format: "glb"`, `system: "none"`)
- `lod.json` with switch distances
- `recipe.json` so the plant stays editable
- `collision.json` with a trunk proxy when the species supports it
- `preview.png` and `stats.json`

Wind stays on the live mesh through `tree.updateWind(elapsedSeconds, strength)`. Exported GLBs keep the wind attributes TreeGen writes; drive them with the matching Three.js wind helper from the pinned tree, or play a skeletal wind loop from Studio's rig export.

LOD factors at this pin:

| Profile | LOD0 factor | Floor |
| --- | --- | --- |
| `full` | 1.0 | none |
| `game` | 0.12 | 0.012 |
| `mobile` | 0.028 | 0.003 |

## Triangle budgets

Match `worlds-and-atmosphere` frame budgets: desktop aims at 300k triangles on screen, phones at 100k. Per dressed asset:

| Tier | Trees / palms LOD0 | Shrubs LOD0 | Rocks LOD0 | Far LOD |
| --- | --- | --- | --- | --- |
| Ultra / High | ≤ 30,000 | ≤ 30,000 | ≤ 5,000 | LOD1 |
| Medium / Low | ≤ 12,000 | ≤ 12,000 | ≤ 2,500 | LOD2 |
| Mobile | ≤ 6,000 | ≤ 10,000 | ≤ 1,000 | mobile LOD2 |

Hero close-ups can keep a `game` LOD0. Repeated scatter uses LOD2 or the mobile chain. Instance repeats; do not place 50 unique 10 MB GLBs.

Proof exports on `zoto` (`game` profile, 512 px maps):

| Asset | Species | LOD0 tris | LOD2 tris | LOD0 size |
| --- | --- | --- | --- | --- |
| Aegis coconut palm | Coconut Palm seed 7 | 9,468 | 3,832 | 3.49 MB |
| Highland gorse | Western Gorse seed 11 | 27,920 | 6,170 | 10.38 MB |
| Highland granite | Granite Boulder seed 3 | 2,700 | 300 | 1.97 MB |

Mobile profile LOD0 for the same seeds: palm 5,168 / gorse 9,264 / boulder 588.

Gorse `game` LOD0 is inside the 30k hero budget and over the 12k medium budget; scatter the mobile chain or LOD2.

## Compression and the Three.js manifest

Compression is mandatory and runs inside `export_glb.mjs`. The helper calls `scripts/compress_glb.mjs`, which:

1. Deduplicates, prunes and welds.
2. Resizes textures to the tier budget: 512 px for `game`, 256 px for `mobile`.
3. Atlases textures that share a slot.
4. Writes KTX2 with pinned `toktx` 4.4.2. Albedo uses ETC1S. Normals and ORM use UASTC.
5. Compresses geometry with Draco. D20 games already enable Draco through `configureGlbDecoders({ dracoDecoderPath })`. KTX2 needs `KTX2Loader` and the Basis transcoder on the same origin as the game.

The toolchain is pinned in `toolchain/package.json` and `toolchain/pnpm-lock.yaml`: `@gltf-transform/core`, `@gltf-transform/extensions` and `@gltf-transform/functions` 4.5.1, `draco3dgltf` 1.5.7, `pngjs` 7.0.0. `toktx` comes from the KTX-Software 4.4.2 linux tarball, checked against sha256 `a8781bad05f9624edbf910b7f258cd0a4ba7d3e63b49ecc0a0ab440bf6a0a245`.

Each LOD writes before/after bytes and triangle counts into `stats.json` and `compression.json`. The export exits non-zero when a LOD exceeds the tier triangle budget in the table above.

Keep KTX2 / Basis and Draco decoders on the same origin as the game. Do not fetch them from a public CDN at runtime.

Register each compressed file in the game asset manifest, for example:

```json
{
  "id": "aegis-coconut-palm",
  "url": "assets/foliage/aegis-coconut-palm.lod0.drc.glb",
  "lods": [
    "assets/foliage/aegis-coconut-palm.lod0.drc.glb",
    "assets/foliage/aegis-coconut-palm.lod1.drc.glb",
    "assets/foliage/aegis-coconut-palm.lod2.drc.glb"
  ],
  "collision": "trunk",
  "source": "SamG-Coder/ProcThreeTree@0a246aff Coconut Palm seed 7"
}
```

Load with `GLTFLoader`, enable vertex colours, and set foliage materials to alpha test. Parent LOD meshes under one group and switch from `lod.json` screen height. Trunk or rock proxies go to Rapier or Jolt; never collide against leaf cards.

Ship the compressed GLB. Keep the recipe so the plant can be re-exported.
