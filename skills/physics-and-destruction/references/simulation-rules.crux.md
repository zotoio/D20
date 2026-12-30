---
generated: 2026-12-30 01:00
sourceChecksum: "1192158240"
cruxLevel: 40
beforeTokens: 366
afterTokens: 383
reducedBy: -5%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Core Simulation Rules

```crux
⟦CRUX:simulation-rules.md
Ρ{Core physics sim rules; wiring loop, tunneling/jitter, sensors, restart cleanup}

R.loop{physics in own fixed-timestep system src/systems/PhysicsWorld.ts; sync render meshes from rigid-body transforms in one place after stepping}

R.rules{
 ⊛clamped fixed timestep: always accumulate Math.min(deltaSeconds, 0.1) and step at fixedDt = 1 / 60; without clamping, tab switches cause spiral of death
 single transform authority: dynamic bodies write mesh.position and mesh.quaternion in one sync pass; ¬mutate a dynamic mesh directly in gameplay code
 proxy colliders only: ¬generate triangle-mesh colliders from high-poly imported GLBs or EZ-Tree canopies; use boxes, spheres, capsules, compound shapes, or convex hulls; trimesh colliders strictly for simplified static terrain/levels
 sensors require active events (Rapier): sensor collider fires zero events until .setActiveEvents(RAPIER.ActiveEvents.COLLISION_EVENTS)
 fast projectiles need CCD: enable .setCcdEnabled(true) (Rapier) or EMotionQuality_LinearCast (Jolt) selectively on bullets, pinballs, high-speed vehicles; ¬pay CCD cost on every crate
 clean restart disposal: free/remove every body, collider, and WASM pointer (especially Jolt's Jolt.destroy(obj)!) on level reset; prevent native WASM memory leaks
}
⟧
```
