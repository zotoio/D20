---
generated: 2026-12-30 01:00
sourceChecksum: "128646776"
cruxLevel: 40
beforeTokens: 503
afterTokens: 496
reducedBy: 1%
confidence: 96%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Vision and Memory

```crux
⟦CRUX:perception.md
Ρ{Vision+Memory; enemies see, lose, remember player (stealth, guards, kiting)}
Κ{combine YUKA.Vision + YUKA.MemorySystem + YUKA.StateMachine → fair+readable}

R.vision{vision.fieldOfView = Math.PI * 0.55; vision.range = 18; vision.addObstacle(wallEntity) so walls block LOS}
R.memory{memorySpan = 6 seconds; player breaks LOS behind cover → guard moves to memoryRecord.lastSensedPosition (investigate) then patrol; tense stealth+kite}
R.tell{player must tell what guard knows: show sight cone | suspicion marker | bark}

R.los{⊛yuka@0.7.8 GameEntity.lineOfSightTest() returns null → plain entity in addObstacle never blocks sight; implement on wall}

Λ.wall{
  import * as YUKA from "yuka";

  export class Wall extends YUKA.GameEntity {
    constructor(readonly geometry: YUKA.MeshGeometry) {
      super();
    }

    lineOfSightTest(ray: YUKA.Ray, intersectionPoint: YUKA.Vector3): YUKA.Vector3 | null {
      return this.geometry.intersectRay(ray, this.worldMatrix, true, intersectionPoint);
    }
  }

  export function boxWall(x: number, z: number, halfWidth: number, halfDepth: number) {
    const vertices: number[] = [];
    for (const y of [0, 3]) {
      vertices.push(-halfWidth, y, -halfDepth, halfWidth, y, -halfDepth, halfWidth, y, halfDepth, -halfWidth, y, halfDepth);
    }
    const indices = [0, 1, 5, 0, 5, 4, 1, 2, 6, 1, 6, 5, 2, 3, 7, 2, 7, 6, 3, 0, 4, 3, 4, 7];
    const wall = new Wall(new YUKA.MeshGeometry(new Float32Array(vertices), new Uint16Array(indices)));
    wall.position.set(x, 0, z);
    wall.boundingRadius = Math.hypot(halfWidth, halfDepth);
    return wall;
  }
}

R.mgr{add wall to EntityManager so world matrix is current before first sight test; Vision points along entity forward axis (+Z)}
⟧
```
