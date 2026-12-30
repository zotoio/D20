---
generated: 2026-12-30 01:00
sourceChecksum: "1275180149"
cruxLevel: 40
beforeTokens: 651
afterTokens: 458
reducedBy: 30%
confidence: 92
---

> [!IMPORTANT]
> Generated file - do not edit!

# Skeletal Animation Runtime Rules

```crux
⟦CRUX:animation-runtime.md
Ρ{skeletal anim runtime; gameplay clips, clones, crossfades, root motion, prop sockets}
Κ{verified=three@0.188.0}

R.discipline{
  ⊛clone: ¬gltf.scene.clone() on skinned mesh — every clone binds original skeleton!
    always SkeletonUtils.clone(gltf.scene) from three/addons/utils/SkeletonUtils.js
    + one THREE.AnimationMixer per instance
  inplace: strip Hips X/Z when physics controller drives movement (else drift from capsule);
    keep Y for vertical hops
  xfade: next.reset().fadeIn(0.15).play(); prev.fadeOut(0.15) — ¬snap clips
    attacks/dodges/death: THREE.LoopOnce + clampWhenFinished=true
  props: attach to right-hand bone
    vrm.humanoid.getNormalizedBoneNode("rightHand") | skeleton.getBoneByName(...)
    ¬chase world coords each frame
  inspect: unpaused short seq idle→run→turn→action
    catch foot sliding, inverted facing, collapsed limbs
}

Λ.CharacterAnimator{
  import * as THREE from "three"
  import * as SkeletonUtils from "three/addons/utils/SkeletonUtils.js"
  ctor(sourceScene, clips):
    root=SkeletonUtils.clone(sourceScene)
    mixer=new THREE.AnimationMixer(root)
    ∀clip→actions.set(clip.name.toLowerCase(), mixer.clipAction(clip))
  play(name, fadeSeconds=0.16, loopOnce=false):
    key=name.toLowerCase(); current===key→return; ¬next→return
    next.reset()
    next.setLoop(loopOnce?THREE.LoopOnce:THREE.LoopRepeat, loopOnce?1:Infinity)
    next.clampWhenFinished=loopOnce
    next.fadeIn(fadeSeconds).play()
    current→actions.get(current)?.fadeOut(fadeSeconds)
    current=key
  update(dt): mixer.update(dt)
}
⟧
```
