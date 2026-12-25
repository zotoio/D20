# Water, Grass and Terrain

## Grass and Plants: WeedsJS

Tested with `three@0.187.0` and `weedsjs` 0.24.1.

**Do not install `weedsjs` by name.** It is not on the npm registry, so that name could be claimed by anyone. Install the reviewed commit:

```bash
pnpm add "https://codeload.github.com/maxliebscher/WeedsJS/tar.gz/228c38099743d82a29dfde79a8aabeb1a6aa31d6"
```

The package has no type declarations. `src/weedsjs.d.ts`:

```ts
declare module "weedsjs/turf" {
  import type { Camera, Group, Vector3 } from "three";
  interface TurfSample { y: number; cover: number; grow: number; dry: number }
  export function createTurf(options: { height?: number; sample(x: number, z: number, out: TurfSample): void }): {
    group: Group;
    update(camera: Camera, seconds: number, wind: Vector3): void;
    refresh(): void;
  };
}
```

`src/grass.ts`:

```ts
import * as THREE from "three";
import { createTurf } from "weedsjs/turf";

/** Dense grass on the classic WebGLRenderer. `cover: 0` keeps paths, and everything the player must read, bare. */
export function createGrass(scene: THREE.Scene, heightAt: (x: number, z: number) => number, isPath: (x: number, z: number) => boolean) {
  const turf = createTurf({
    height: 0.35,
    sample(x, z, out) {
      out.y = heightAt(x, z);
      out.cover = isPath(x, z) ? 0 : 1;
      out.grow = 0.6;
      out.dry = 0.2;
    },
  });
  scene.add(turf.group);
  const wind = new THREE.Vector3(0.6, 0, 0.2);
  return { update: (camera: THREE.Camera, seconds: number) => turf.update(camera, seconds, wind) };
}
```

- Keep `isPath` true around the player's route, rewards and danger. Grass must never hide what matters.
- Match the ground colour to the grass so the far edge disappears.
- `weedsjs/turf`, `weedsjs/rows` and `weedsjs/groves` work with `WebGLRenderer`. The richer `createGrass` and `createCrop` need `WebGPURenderer`, which rules out `postprocessing`.
- Blades receive shadows but cast none.

## Terrain: procedural-terrains

Type-checked with `three@0.185.1` and `procedural-terrains@2.1.0`, and the height lookup was run. The picture was not checked: its shader was too heavy for the software renderer on the test machine, which lost its graphics context. Treat a real GPU as required. It accepts only three 0.185, so scaffold with `--three 0.185`.

```bash
pnpm add procedural-terrains
```

`src/terrain.ts`:

```ts
import type * as THREE from "three";
import { createTerrain } from "procedural-terrains";

/** An island about one kilometre wide. Heights and sizes are in world units, used here as metres. */
export async function createIsland(renderer: THREE.WebGLRenderer, scene: THREE.Scene, camera: THREE.Camera, seed: number) {
  const terrain = await createTerrain({
    renderer,
    configuration: { layout: { chunkCount: 8, chunkSize: 128 }, source: { kind: "noise", seed, octaves: 7 }, heightScale: 160 },
  });
  scene.add(terrain.object);
  await terrain.prepare(camera);
  return {
    /** Null outside the island. */
    heightAt: (x: number, z: number) => terrain.sampleHeight(x, z),
    update: (dt: number) => terrain.update(dt, { camera }),
    dispose: () => terrain.dispose(),
  };
}
```

- **It ignores scene lights and tone mapping.** Set your sun to match its own, and check that characters do not look pasted on.
- `sampleHeight` is an estimate. Use it to place things and for walking; for physics, build a collider from heights sampled on a grid and keep that grid as the truth.
- Leave the terrain and its parents at the origin with no rotation or scale.
- Install the package. Do not clone the repository, which is 2.3 GB.
- Its separate Blender plugin is GPL-3.0; the npm package is MIT.

## Sea: Ultra Water

[IanCadle/Ultra-Water](https://github.com/IanCadle/Ultra-Water) is a demo project, not a package. Start from it when the sea is the main thing in the game.

1. Get the reviewed commit outside the game folder: `git clone https://github.com/IanCadle/Ultra-Water && git -C Ultra-Water checkout 30ea65ecb0a66b137aa200d099965634bdd84d51`.
2. Copy `src/water`, `src/engine` and the parts of `src/scene` it imports. The water depends on all three. `src/main.js` shows the order of its steps.
3. **Copy `LICENSE` and `THIRD_PARTY_NOTICES.md` too.** The licence requires it.
4. Use the game's own Vite 8.3.7 or later. The version in its lockfile has a known vulnerability.
5. Use its image step and no other. Do not add `postprocessing` or `three-atmosphere`.

- Floating objects read wave height from the GPU a few frames late (`src/water/WaterQuery.js`). Use a simple wave formula in the rules and the GPU height only for the picture, or bots and replays will disagree.
- It has a lighter phone mode. The author measured about 170 to 300 frames per second on an RTX 3060; expect far less on a laptop without its own GPU.
- Waves do not curl over, and boats leave no wake.

**For a pond or a lake,** use one flat plane with low roughness, baked reflections and a slowly scrolling normal map.
