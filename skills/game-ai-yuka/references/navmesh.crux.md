---
generated: 2026-12-30 01:00
sourceChecksum: "1075934180"
cruxLevel: 40
beforeTokens: 256
afterTokens: 297
reducedBy: -16%
confidence: 96%
---

> [!IMPORTANT]
> Generated file - do not edit!

# NavMesh Pathfinding

```crux
⟦CRUX:navmesh.md
Ρ{NavMesh pathfinding; agents route around level geometry}

Γ.path{
 1. export low-poly walkable floor mesh as GLB from Blender | build YUKA.Polygon regions in code
 2. load once: new YUKA.NavMeshLoader().load("assets/nav/arena-navmesh.glb")
 3. query navMesh.findPath(from, to) at most 2–4 times/sec per agent, staggered across frames; ¬every tick
 4. feed result into FollowPathBehavior
}

Λ.load{
  import * as YUKA from "yuka";

  export async function loadArena() {
    return new YUKA.NavMeshLoader().load("assets/nav/arena-navmesh.glb");
  }

  export function repath(navMesh: YUKA.NavMesh, agent: YUKA.Vehicle, follow: YUKA.FollowPathBehavior, goal: YUKA.Vector3) {
    const route = navMesh.findPath(agent.position, goal);
    if (route.length === 0) return;
    follow.path.clear();
    for (const point of route) follow.path.add(point);
  }
}

R.stagger{per-agent timer e.g. nextPathAt = now + 0.3 + (agentIndex % 10) * 0.02}
⟧
```
