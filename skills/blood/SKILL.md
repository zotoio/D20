---
name: blood
description: "Ports a measured browser hot path to Blood WebAssembly when the player opts in. Use when a game profile shows noise, terrain fill, particle steps or audio DSP dominating CPU, when the user asks to try Blood or WASM acceleration, or when a Blood module must keep a TypeScript fallback."
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.7.0"
  repos: anomalyco/blood
---

# Blood

Blood (`anomalyco/blood`) compiles to native code and WebAssembly. D20 uses it only for a hot path that a benchmark already showed is slower in TypeScript. Blood is pre-alpha. Player builds keep the TypeScript path as the default.

## Early-version limits (as of late Dec 2026)

Blood v0.0.30 and Bloodshot 0.1.0 are early releases from late December 2026, pinned as of that time. Both are pre-alpha.

- Bloodshot has no alpha-blend or glass.
- Its Linux path tracer is CPU or WGSL only.
- Its geometry and foliage look stylised or chunky next to Blender, which is why Blender stays the tool for hero close-ups.
- Blood speedups are modest and depend on the kernel. TypeScript still ties or wins on some kernels.
- Current D20 showcases show what these versions can do. They are not the ceiling.

## Always-on rules

- Search packages before writing a helper: `blood pkg search <term>` and `blood map`.
- Inner loop: `blood test`, then `blood check` and `blood lint`, then `blood build`.
- Pin Blood `v0.0.30`. Read the install script before running it. Do not pipe a remote script into a shell.
- Ship Blood only as a player opt-in, default off. Lazy-load the `.wasm` after the toggle. On any fetch, compile or instantiate error, stay on TypeScript and do not show an error.
- Wire a kernel only where Chrome median time beats TypeScript on the same input. Keep TypeScript when it wins.
- Desktop Ultra 60 must not regress with the toggle off.

## When to port

Port a path when all of these are true:

1. A profile names it: batched 2D noise or terrain fill, a particle step, or a long audio buffer fill.
2. The work is a tight numeric loop with a stable TypeScript reference.
3. A Chrome benchmark on the target machine shows a real median win, with parity inside `1e-6` for noise and exact or near-exact sample match for audio.

Leave JSON parsing, small RNG draws, ridged fills and short impulse responses on TypeScript when the benchmark says TypeScript is faster.

## Build

```
blood build --target wasm32-unknown-unknown --emit cdylib --opt z --lto full
```

Export kernels with `@export("name")` and list those symbols in `package.blood` `ffi`. Call `blood_alloc(size, align)` and `blood_free`. After instantiate, call `__wasm_call_ctors`.

Record gzipped WASM size, compile plus instantiate milliseconds, median and p95, and the maximum absolute error against TypeScript.

## Intent decision table

| Intent or trigger | What to do | Load reference / run script |
| --- | --- | --- |
| A profile shows a hot numeric loop | Port only after a Chrome median win, and keep TypeScript as the default | `SKILL.md` |
| Build a WASM kernel | Use the pinned Blood 0.0.30 flags and export the FFI symbols | `SKILL.md` |
| Ship the path in a game | Player opt-in, lazy load, silent TypeScript fallback | `SKILL.md` |

## Done when

- The opt-in is off by default and persisted.
- The WASM loads only when the toggle is on.
- A failed load leaves the TypeScript result unchanged.
- The benchmark table says where TypeScript still wins.
