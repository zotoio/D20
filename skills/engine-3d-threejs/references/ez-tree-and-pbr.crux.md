---
generated: 2026-12-30 01:00
sourceChecksum: "2287296178"
cruxLevel: 40
beforeTokens: 1125
afterTokens: 1118
reducedBy: 1%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# EZ-Tree Foliage, PBR Lighting & Shader Recipes

```crux
⟦CRUX:ez-tree-and-pbr.md
Ρ{EZ-Tree foliage, PBR lighting+shader recipes; procedural trees|forests, PBR lighting, HDR post}
Κ{verified against three@0.188.0 and @dgreenheck/ez-tree@1.1.0}

Λ.quick{
  import { Tree } from "@dgreenheck/ez-tree";

  const tree = new Tree();
  tree.loadPreset("Ash Medium");
  tree.options.seed = 42;
  tree.generateLODs(); // automatic THREE.LOD switching at 100 and 250 units
  scene.add(tree);

  // In animation loop:
  tree.update(elapsedSeconds); // wind sway shared across all LOD levels
}
R.forest{50+ trees: tree.createGeometry(detail) once per tree archetype → raw { branches, leaves } BufferGeometry pairs; render w/ THREE.InstancedMesh}
P.renderer{EZ-Tree changes built-in materials w/ onBeforeCompile → use w/ WebGLRenderer; sky, water, grass, terrain, reflections, post-processing → load worlds-and-atmosphere}

Λ.hero{single hero tree w/ LODs and wind
  import * as THREE from "three";
  import { Tree } from "@dgreenheck/ez-tree";

  export function createHeroTree(seed: number, preset = "Oak Medium"): Tree {
    const tree = new Tree();
    tree.loadPreset(preset);
    tree.options.seed = seed;
    tree.generateLODs([
      { distance: 0, detail: {} },
      {
        distance: 60,
        hysteresis: 0.05,
        detail: {
          sectionStride: 2,
          segmentFactor: 0.75,
          leafStride: 2,
          leafScale: 1.35,
          billboard: "single",
        },
      },
      {
        distance: 150,
        hysteresis: 0.05,
        detail: {
          sectionStride: 4,
          segmentFactor: 0.5,
          leafStride: 4,
          leafScale: 1.8,
          billboard: "single",
        },
      },
    ]);
    tree.traverse((obj) => {
      if (obj instanceof THREE.Mesh) {
        obj.castShadow = true;
        obj.receiveShadow = true;
      }
    });
    return tree;
  }
}

Γ.instance{forest instancing; keep draw calls under budget
 tree.createGeometry(detail) extracts { branches, leaves } from 2–3 seeded variants; scatter w/ THREE.InstancedMesh (one pair per variant) instead of adding 100 separate Tree objects
 cylinder physics collider (Rapier|Jolt) matching only trunk radius/height — never collide against branch/leaf geometry
 tree.generate() after tree.generateLODs() tears down the LOD group and restores a single full-detail mesh pair
}

Λ.lighting{3-part lighting rig; avoids flat grey|pitch-black metals
  import * as THREE from "three";
  import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";

  export function setupLighting(renderer: THREE.WebGLRenderer, scene: THREE.Scene) {
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.05;
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;

    const pmrem = new THREE.PMREMGenerator(renderer);
    const envTex = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
    scene.environment = envTex;
    scene.environmentIntensity = 0.65;
    pmrem.dispose();

    const hemi = new THREE.HemisphereLight(0xcfe8ff, 0x3b332b, 0.75);
    scene.add(hemi);

    const sun = new THREE.DirectionalLight(0xfff1d6, 2.4);
    sun.position.set(22, 34, 18);
    sun.castShadow = true;
    sun.shadow.mapSize.set(2048, 2048);
    sun.shadow.camera.near = 2;
    sun.shadow.camera.far = 110;
    const span = 28;
    sun.shadow.camera.left = -span;
    sun.shadow.camera.right = span;
    sun.shadow.camera.top = span;
    sun.shadow.camera.bottom = -span;
    sun.shadow.bias = -0.0004;
    sun.shadow.normalBias = 0.02;
    scene.add(sun);

    return { sun, hemi, envTex };
  }
}

Ω.hdr{
 guard custom fragment shaders against NaN/Inf (max(x, 0.0), avoid normalize(vec3(0.0)), clamp specular powers) — a single NaN pixel propagates across an HDR bloom pyramid and turns the whole screen black
 selective bloom w/ luminance threshold > 1.0 and emissiveIntensity: 1.8–3.0 on glowing accents only; base surfaces under 1.0 so UI and terrain stay crisp
 < 120 draw calls desktop (< 60 mobile); < 300k visible triangles desktop (< 100k mobile); renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))
 upper limits for scenes w/ grass|water: worlds-and-atmosphere skill
}
⟧
```
