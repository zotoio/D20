---
generated: 2026-12-30 01:00
sourceChecksum: "4197368394"
cruxLevel: 40
beforeTokens: 541
afterTokens: 604
reducedBy: -12%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# `three.quarks` Procedural Textures, Presets & Budgets

```crux
⟦CRUX:three-quarks-recipes.md
Ρ{three.quarks procedural textures, presets, budgets; procedural soft particle texture, visual-editor JSON preset, or particle budgets; for fire, sparks, explosions and trails see batched-renderer.crux.md and impact-layering.crux.md}
Κ{verified against three.quarks@0.18.0}

R.tex{create reusable radial glow / smoke textures once at startup; zero external asset needed}

Λ.soft_disc{
  import * as THREE from "three";

  export function makeSoftDiscTexture(size = 128): THREE.CanvasTexture {
    const canvas = document.createElement("canvas");
    canvas.width = size;
    canvas.height = size;
    const ctx = canvas.getContext("2d")!;
    const half = size / 2;
    const grad = ctx.createRadialGradient(half, half, 0, half, half, half);
    grad.addColorStop(0.0, "rgba(255,255,255,1)");
    grad.addColorStop(0.35, "rgba(255,255,255,0.75)");
    grad.addColorStop(0.75, "rgba(255,255,255,0.18)");
    grad.addColorStop(1.0, "rgba(255,255,255,0)");
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, size, size);

    const tex = new THREE.CanvasTexture(canvas);
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }
}

R.presets{effects authored in the three.quarks visual editor (quarks.art/create) export as JSON and load via QuarksLoader}

Λ.loader{
  import { BatchedRenderer, QuarksLoader } from "three.quarks";

  const loader = new QuarksLoader();
  loader.load("assets/vfx/fireball.json", (obj) => {
    obj.traverse((child: unknown) => {
      const emitter = child as { type?: string; system?: Parameters<BatchedRenderer["addSystem"]>[0] };
      if (emitter.type === "ParticleEmitter" && emitter.system) {
        batchRenderer.addSystem(emitter.system);
      }
    });
    scene.add(obj);
  });
}

R.budgets{
 desktop browser: active particles <= 2,000; particle draw calls (via BatchedRenderer) <= 8; pooled dynamic lights <= 4
 mobile browser: active particles <= 500; particle draw calls (via BatchedRenderer) <= 4; pooled dynamic lights <= 1
 always verify multi-phase VFX with an unpaused motion capture sequence (anticipation → impact → aftermath) rather than a single still screenshot
}
⟧
```
