---
generated: 2026-12-30 01:00
sourceChecksum: "80312417"
cruxLevel: 40
beforeTokens: 601
afterTokens: 596
reducedBy: 1%
confidence: 95%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Credentials, Cost, Licences, and Security Contract

```crux
⟦CRUX:security-and-cost.md
Ρ{use when a task needs an API key, a paid asset|model call, a model download, a local server, an editor MCP, or a publish step}

Λ.probe{read presence only; never read secret values; never source untrusted shell rc files}
    node <this-skill-dir>/scripts/probe_credentials.mjs

R.probe{inspects process.env only; prints KEY=SET | KEY=MISSING}

P.spend{state an estimated cost + get explicit user approval before the first paid image, 3D, audio, or other API call; secrets stay in environment variables, never in CLI flags, plaintext config files, or committed files}

P.licence{model weights and LoRAs can have different terms from their code; show the user the terms before downloading; LoRAs are strictly .safetensors-only, w/ a pinned repo and commit SHA (or a local hash), base model version, and licence recorded in manifests and reports; legacy .ckpt, .pt, or .bin pickle formats are prohibited}

P.publish{never run a live butler push, store upload, or public release w/o a passing dry-run|preview and explicit user approval; Never publish or push images to Docker Hub}

P.loopback{bind Vite (127.0.0.1), ACE-Step (127.0.0.1:8001), Kimodo (SERVER_NAME=127.0.0.1), Unity MCP (127.0.0.1:8080 | stdio), Unreal EngineWire (127.0.0.1:3000, remote tunnel off), and local Gradio model UIs to localhost; never use --share; require vite >= 8.3.7 and ACESTEP_API_KEY before any non-loopback bind}

P.mcp{ask before connecting to editor MCPs|running outside code: Blender MCP, Unity MCP, Unreal EngineWire MCP, and Genex Desktop native plugins execute code inside live user tools; save the user's work + get explicit approval first}

R.pkg{use pnpm for JavaScript dependencies; install current patched stable versions: vite >= 8.3.7, @capacitor/android|ios >= 8.5.1 or 9.x, Tauri >= 2.11.1; prefer current stable versions of new packages}

Λ.scan{secret + agent-surface}
    pnpm run scan-secrets
    pnpm run scan:agent-surface

R.scan{also run dependency audits and the shipping checks in ../../package-and-ship/SKILL.md (strict CSP, capabilities, server.url stripped, no VITE_-prefixed secrets)}
⟧
```
