---
name: bloodshot
description: "Uses Bloodshot as a code-first alternative to Blender for procedural props, GLB import and export, short intro shots and foley. Use when the user asks for Bloodshot, a Blender alternative, a studio still, or a film-style prop render."
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.7.0"
  repos: anomalyco/bloodshot
---

# Bloodshot

Bloodshot (`anomalyco/bloodshot`) is a code-first film studio: mesh modelling, SDF sculpting, procedural PBR, glTF/GLB import and export, a path tracer, compositing and foley. Use it when a prop, intro shot or foley pass is easier as a Blood film than as a Blender scene. Blender stays the default for hero hard-surface assets that already have a `bpy` script.

Bloodshot `0.1.0` pins Blood `0.0.23`, not `0.0.30`. Set `BLOOD_TOOLCHAIN=0.0.23` for Bloodshot builds. Game WASM uses Blood `0.0.30`.

## Early-version limits (as of late Dec 2026)

Blood v0.0.30 and Bloodshot 0.1.0 are early releases from late December 2026, pinned as of that time. Both are pre-alpha.

- Bloodshot has no alpha-blend or glass.
- Its Linux path tracer is CPU or WGSL only.
- Its geometry and foliage look stylised or chunky next to Blender, which is why Blender stays the tool for hero close-ups.
- Blood speedups are modest and depend on the kernel. TypeScript still ties or wins on some kernels.
- Current D20 showcases show what these versions can do. They are not the ceiling.

## Always-on rules

- Pin Bloodshot `0.1.0` by source tag. The stable installer currently serves a newer build. Read the installer before running it.
- On Linux the path tracer is CPU or WGSL. MetalRT is Apple-only.
- Run headless: `./scripts/bloodshot verify <film>` and `--still` / `--stills` / `--render`. No splash screen.
- Import GLB with `Geometry3D.glb_scene`. Bloodshot `0.1.0` accepts `OPAQUE` coverage only. Draco and `BLEND`/`MASK` materials need a re-export.
- Write comparison renders under the game repo `docs/qa/`. Do not replace shipped game assets.
- Read the upstream skill at `skills/bloodshot/SKILL.md` in the Bloodshot checkout before authoring a film.

## Use it for

- Procedural props and studio close-ups.
- GLB export into a game, after a visual check.
- A short intro-style camera move.
- Foley and music beds when the film owns the soundtrack.

## Intent decision table

| Intent or trigger | What to do | Load reference / run script |
| --- | --- | --- |
| Procedural prop or GLB studio shot | Author a Bloodshot film and verify it before rendering | `SKILL.md` |
| Short intro or foley pass | Keep the shot short, then compare it with the Blender render | `SKILL.md` |
| Import a game GLB | Re-export `OPAQUE` materials; Bloodshot 0.1.0 rejects `BLEND` and `MASK` | `SKILL.md` |

## Done when

- The film verifies clean.
- A still shows the prop framed, lit and readable.
- The comparison notes render time, file size and where Blender still looks better.
