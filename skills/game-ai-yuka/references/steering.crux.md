---
generated: 2026-12-30 01:00
sourceChecksum: "619287098"
cruxLevel: 40
beforeTokens: 588
afterTokens: 546
reducedBy: 7%
confidence: 96%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Steering Behaviours

```crux
⟦CRUX:steering.md
Ρ{Steering; chase, flee, wander, patrol, avoid walls, flock, follow}

R.add{vehicle.steering.add(behavior); set behavior.weight; toggle behavior.active from state machine; ¬rebuild stack}

R.guard_weights{
 FollowPathBehavior=1.0 patrol|NavMesh route
 PursuitBehavior|SeekBehavior=1.2 chase
 ObstacleAvoidanceBehavior=2.5 ¬snag on pillars
 SeparationBehavior=1.5 (vehicle.updateNeighborhood = true) crowds ¬collapse into overlapping blob
}

R.choose{
 go to point and stop→ArriveBehavior(target, deceleration, tolerance)
 run straight at point→SeekBehavior(target)
 intercept moving target→PursuitBehavior(evader, predictionFactor)
 run away→FleeBehavior(target, panicDistance)|EvadeBehavior(pursuer, panicDistance, predictionFactor)
 idle→WanderBehavior(radius, distance, jitter)
 waypoints→FollowPathBehavior(path, nextWaypointDistance); path.loop = true for patrol
 companion holds slot beside player→OffsetPursuitBehavior(leader, offset)
 flocking/boids→AlignmentBehavior + CohesionBehavior + SeparationBehavior; each vehicle updateNeighborhood = true + neighborhoodRadius (default 1)
}

Λ.companion_flock{
  import * as YUKA from "yuka";

  export function followPlayer(companion: YUKA.Vehicle, player: YUKA.Vehicle) {
    const slot = new YUKA.Vector3(-1.5, 0, -1.5);
    companion.steering.add(new YUKA.OffsetPursuitBehavior(player, slot));
  }

  export function joinFlock(boid: YUKA.Vehicle) {
    boid.updateNeighborhood = true;
    boid.neighborhoodRadius = 4;
    const cohesion = new YUKA.CohesionBehavior();
    cohesion.weight = 0.8;
    const separation = new YUKA.SeparationBehavior();
    separation.weight = 1.5;
    boid.steering.add(new YUKA.AlignmentBehavior());
    boid.steering.add(cohesion);
    boid.steering.add(separation);
    boid.steering.add(new YUKA.WanderBehavior());
  }
}

R.avoid{ObstacleAvoidanceBehavior(obstacles) tests each obstacle boundingRadius; give pillars+walls a radius that covers them}
⟧
```
