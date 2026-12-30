---
generated: 2026-12-30 01:00
sourceChecksum: "234723863"
cruxLevel: 40
beforeTokens: 519
afterTokens: 607
reducedBy: -17%
confidence: 96%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Entity Manager and Renderer Sync

```crux
⟦CRUX:entity-sync.md
Ρ{Yuka AI + Three.js|Phaser; add AI to a game}
Κ{AiSystem@src/systems/AiSystem.ts; fixed-timestep loop}

R.loop{⊛AI in src/systems/AiSystem.ts; update inside fixed-timestep loop (entityManager.update(fixedDt)); ¬separate requestAnimationFrame}

R.three{Yuka drives worldMatrix; mesh.matrixAutoUpdate=false; sync via matrix.copy}

Λ.three{
  import * as THREE from "three";
  import * as YUKA from "yuka";

  export const entityManager = new YUKA.EntityManager();

  function syncThree(entity: YUKA.GameEntity, renderComponent: THREE.Object3D) {
    renderComponent.matrix.copy(entity.worldMatrix as unknown as THREE.Matrix4);
  }

  export function createChaser(mesh: THREE.Object3D, start: THREE.Vector3) {
    mesh.matrixAutoUpdate = false; // Yuka drives worldMatrix directly
    const vehicle = new YUKA.Vehicle();
    vehicle.position.set(start.x, start.y, start.z);
    vehicle.maxSpeed = 5.5;
    vehicle.maxForce = 12;
    vehicle.boundingRadius = 0.6;
    vehicle.setRenderComponent(mesh, syncThree);

    entityManager.add(vehicle);
    return vehicle;
  }
}

R.phaser{Yuka is 3D; top-down 2D→run AI on XZ plane in world units; convert to pixels in callback; Phaser=renderer only; ¬also move sprite with Arcade Physics velocity; PIXELS_PER_UNIT=32}

Λ.phaser{
  import * as YUKA from "yuka";

  const PIXELS_PER_UNIT = 32;

  interface SpriteLike {
    setPosition(x: number, y: number): unknown;
    setRotation(radians: number): unknown;
  }

  function syncSprite(entity: YUKA.GameEntity, sprite: SpriteLike) {
    sprite.setPosition(entity.position.x * PIXELS_PER_UNIT, entity.position.z * PIXELS_PER_UNIT);
    const velocity = entity.velocity;
    if (velocity && velocity.x * velocity.x + velocity.z * velocity.z > 0.01) {
      sprite.setRotation(Math.atan2(velocity.z, velocity.x));
    }
  }

  export function createSpriteAgent(manager: YUKA.EntityManager, sprite: SpriteLike, x: number, y: number) {
    const vehicle = new YUKA.Vehicle();
    vehicle.position.set(x / PIXELS_PER_UNIT, 0, y / PIXELS_PER_UNIT);
    vehicle.maxSpeed = 4;
    vehicle.setRenderComponent(sprite, syncSprite);
    manager.add(vehicle);
    return vehicle;
  }
}
⟧
```
