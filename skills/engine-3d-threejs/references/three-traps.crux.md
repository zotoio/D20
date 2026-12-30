---
generated: 2026-12-30 01:00
sourceChecksum: "435280784"
cruxLevel: 40
beforeTokens: 476
afterTokens: 482
reducedBy: -1%
confidence: 96
---

> [!IMPORTANT]
> Generated file - do not edit!

# Silent-Failure Three.js Traps

```crux
⟦CRUX:three-traps.md
Ρ{Silent-failure Three.js traps; washed-out|black materials, missing shadows, broken clones, WebGPU no-ops, restart leaks, stuttering captures}
R.api{check node_modules/three/src and node_modules/three/examples/jsm when unsure of an API on the installed release}

P.traps{
 Color space: manually created|loaded color textures default to THREE.NoColorSpace; set texture.colorSpace = THREE.SRGBColorSpace on albedo/UI/sky maps (never on normal/roughness/metalness/AO maps). GLTFLoader tags its own albedo maps
 Physical light decay: Point and spot lights use inverse-square falloff (decay = 2). Calibrate intensities; enable renderer.toneMapping = THREE.ACESFilmicToneMapping + environment map (PMREMGenerator + RoomEnvironment|HDRI) so PBR metals do not render black
 Shadow camera frustum: DirectionalLight shadow cameras default to ±5 world units. Fit left/right/top/bottom/near/far to the active play area (or track the player); tune shadow.bias / shadow.normalBias to avoid peter-panning|shadow acne
 Cloning rigged GLBs: mesh.clone() breaks skeleton bindings; always use SkeletonUtils.clone(gltf.scene) from three/addons/utils/SkeletonUtils.js
 WebGPU fallback: WebGPURenderer (three/webgpu) silently falls back to WebGL2 when no WebGPU adapter is available. Check renderer.backend.isWebGPUBackend before assuming WebGPU-only TSL features are active
 Memory leaks on restart: traverse removed objects; call .geometry.dispose(), .material.dispose(), and texture .dispose() via a shared disposal helper
 Capture determinism: capture mode (?capture=1) → stop setAnimationLoop and expose a fixed 1/30|1/60 step hook so headless screenshot sequences never stutter
}
⟧
```
