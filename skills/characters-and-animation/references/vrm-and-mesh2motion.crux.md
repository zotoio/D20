---
generated: 2026-12-30 01:00
sourceChecksum: "3123234284"
cruxLevel: 40
beforeTokens: 897
afterTokens: 720
reducedBy: 20%
confidence: 93
---

> [!IMPORTANT]
> Generated file - do not edit!

# Mesh2Motion & `three-vrm` Pipelines

```crux
⟦CRUX:vrm-and-mesh2motion.md
Ρ{Mesh2Motion rig/retarget GLB + three-vrm VRM avatars}
Κ{verified=three@0.188.0, @pixiv/three-vrm@3.7.0}

E.mesh2motion{
  MIT platform + CC0 skeletons & 170+ anims
  human, quadruped, bird, dragon, shark, spider, etc.
  rigs + retargets GLBs
}
E.three-vrm{
  @pixiv/three-vrm @^3.7.0 MIT
  spring-bone hair/clothing physics, facial expressions, eye lookAt
}

Γ.mesh2motion{
  1. clean T-pose | A-pose GLB (Blender, procedural, ai-asset-pipeline)
  2. load GLB in Mesh2Motion
     app.mesh2motion.org | self-hosted pnpm install && pnpm run dev
     from Mesh2Motion/mesh2motion-app
  3. fit skeleton preset
     human|fox|horse|bird|dragon|shark|snake|spider|kaiju
     preview weight skinning; pick clips from 170+ CC0
     (idle, walk, run, jump, attack, hit, die); export single combined GLB
  4. place .glb in public/assets/models/
     record real-world height in meters in asset manifest (e.g. 1.8m tall)
  5. ⊛ self-host XSS: src/lib/UI.ts assigns raw bone names to .innerHTML
     (show_selected_bone_overlay) → DOM XSS if untrusted 3rd-party GLB/FBX
     on shared origin
     run Mesh2Motion locally on 127.0.0.1 (or patch .innerHTML → .textContent)
     open only trusted models
}

Λ.vrm.load{
  pnpm add @pixiv/three-vrm
  register VRMLoaderPlugin on Three.js GLTFLoader
  optimize joint matrices; call vrm.update(delta) every frame
    so spring bones (hair/skirts), expressions, lookAt animate smoothly

  loadVrmAvatar(url, scene)→VRM:
    loader=new GLTFLoader()
    loader.register((parser)=>new VRMLoaderPlugin(parser))
    gltf=await loader.loadAsync(url)
    vrm=gltf.userData.vrm as VRM
    VRMUtils.removeUnnecessaryVertices(gltf.scene)
    VRMUtils.combineSkeletons(gltf.scene)
    vrm.scene.traverse: Mesh → frustumCulled=false
    VRM 0.x faces -Z; VRMUtils.rotateVRM0(vrm) to match +Z forward if needed
    scene.add(vrm.scene); return vrm
}

Λ.vrm.runtime{
  frame: vrm.update(dt)  # spring bones, constraints, lookAt, expressions
  blink/face: vrm.expressionManager?.setValue("happy", 0.8)
              vrm.expressionManager?.setValue("blink", blinkWeight)
  weapon: hand=vrm.humanoid.getNormalizedBoneNode("rightHand")
    if hand: swordMesh.position.set(0, -0.05, 0.04); hand.add(swordMesh)
}

P.licence+safety{
  Mesh2Motion assets (models, rigs, 170+ anims) = CC0-1.0
    commercial OK w/o attribution; editor code MIT
  VRM avatars carry per-model VRM license metadata (vrm.meta)
    inspect + honor commercial/redistribution rights before shipping 3rd-party .vrm
  validate loaded .glb/.vrm scale + origin (Box3().setFromObject(root))
    so feet rest cleanly on y=0
}
⟧
```
