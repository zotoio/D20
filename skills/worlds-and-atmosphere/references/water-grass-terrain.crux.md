---
generated: 2026-12-30 01:00
sourceChecksum: "229023297"
cruxLevel: 40
beforeTokens: 1445
afterTokens: 1499
reducedBy: -4%
confidence: 96%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Water, Grass and Terrain

```crux
⟦CRUX:water-grass-terrain.md
Ρ{Water, grass, terrain; dense grass (WeedsJS), large terrain (procedural-terrains) or a sea (Ultra Water)}

Κ.grass{tested with three@0.187.0 and weedsjs 0.24.1}

R.weedsjs_install{⊛do not install weedsjs by name; it is not on the npm registry, so that name could be claimed by anyone; install the reviewed commit}

Λ.weedsjs{
  pnpm add "https://codeload.github.com/maxliebscher/WeedsJS/tar.gz/228c38099743d82a29dfde79a8aabeb1a6aa31d6"
}

R.weedsjs_types{the package has no type declarations; src/weedsjs.d.ts}

Λ.weedsjs_dts{
  declare module "weedsjs/turf" {
    import type { Camera, Group, Vector3 } from "three";
    interface TurfSample { y: number; cover: number; grow: number; dry: number }
    export function createTurf(options: { height?: number; sample(x: number, z: number, out: TurfSample): void }): {
      group: Group;
      update(camera: Camera, seconds: number, wind: Vector3): void;
      refresh(): void;
    };
  }
}

Λ.grass{src/grass.ts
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
}

R.grass{
 keep isPath true around the player's route, rewards and danger; grass must never hide what matters
 match the ground colour to the grass so the far edge disappears
 weedsjs/turf, weedsjs/rows and weedsjs/groves work with WebGLRenderer; the richer createGrass and createCrop need WebGPURenderer, which rules out postprocessing
 blades receive shadows but cast none
}

Κ.terrain{tested with three@0.185.1 and procedural-terrains@2.1.0 on an RTX 4090; needs a real GPU: a software renderer loses its graphics context; accepts only three 0.185, so scaffold with --three 0.185}

Λ.terrain_install{
  pnpm add procedural-terrains
}

Λ.terrain{src/terrain.ts
  import type * as THREE from "three";
  import { createTerrain } from "procedural-terrains";

  /** An island about one kilometre wide. Heights and sizes are in world units, used here as metres. */
  export async function createIsland(renderer: THREE.WebGLRenderer, scene: THREE.Scene, camera: THREE.Camera, seed: number) {
    const terrain = await createTerrain({
      renderer,
      configuration: {
        layout: { chunkCount: 8, chunkSize: 128 },
        source: { kind: "noise", seed, octaves: 7 },
        heightScale: 160,
        // The default of 100 suits heightScale 560. Left there, this whole island counts as sea bed and turns to sand.
        seaLevel: 12,
        terrainFormationSeaLevel: 12,
      },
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
}

R.terrain{
 it ignores scene lights and tone mapping; set your sun to match its own, and check that characters do not look pasted on
 move both sea levels when you change heightScale; they decide where sand, grass and rock begin; if the land is one flat colour, they are wrong
 thin dark cracks can show on steep slopes when the browser draws through Vulkan; they did not appear with OpenGL
 sampleHeight is an estimate; use it to place things and for walking; for physics, build a collider from heights sampled on a grid and keep that grid as the truth
 leave the terrain and its parents at the origin with no rotation or scale
 install the package; ¬clone the repository, which is 2.3 GB
 its separate Blender plugin is GPL-3.0; the npm package is MIT
}

R.sea{[IanCadle/Ultra-Water](https://github.com/IanCadle/Ultra-Water) is a demo project, ¬a package; start from it when the sea is the main thing in the game
 1. get the reviewed commit outside the game folder: git clone https://github.com/IanCadle/Ultra-Water && git -C Ultra-Water checkout 30ea65ecb0a66b137aa200d099965634bdd84d51
 2. copy src/water, src/engine and the parts of src/scene it imports; the water depends on all three; src/main.js shows the order of its steps; it also imports lil-gui for the demo's settings panel; leave that part out
 3. ⊛copy LICENSE and THIRD_PARTY_NOTICES.md too; the licence requires it
 4. use the game's own Vite 8.3.7 or later; the version in its lockfile has a known vulnerability
 5. keep the line in src/main.js that changes renderer.capabilities.maxTextures; the water reads 17 textures, one more than three.js allows by default
 6. use its image step and no other; ¬add postprocessing or three-atmosphere
 floating objects read wave height from the GPU a few frames late (src/water/WaterQuery.js); use a simple wave formula in the rules and the GPU height only for the picture, or bots and replays will disagree
 it has a lighter phone mode; the author measured about 170 to 300 frames per second on an RTX 3060; we measured 565 or more on an RTX 4090 at 1280×720 and 1920×1080, with three 0.186 and 0.188; expect far less on a laptop without its own GPU
 waves do not curl over, and boats leave no wake
}

R.pond{for a pond or a lake, use one flat plane with low roughness, baked reflections and a slowly scrolling normal map}
⟧
```
