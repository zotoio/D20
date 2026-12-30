---
generated: 2026-12-30 01:00
sourceChecksum: "37072612"
cruxLevel: 40
beforeTokens: 402
afterTokens: 431
reducedBy: -7%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Gaps & Naming Notes

```crux
⟦CRUX:gaps.md
Ρ{gaps + naming notes; "Bok" and unsupported surfaces}

Κ.bok{
  Andrew's brief: "Jev including Bok and images"
  across TypeSafe docs + Andrew's wyvern8 repos
    (jev-feature-demo, agent-sdk-jev-presentation, Botz/zoto-agents references)
    there is no API or product named Bok
  matching TypeSafe primitive = Box
    (image localization: top/bottom/left/right + confidence)
  this plugin implements Box, documents the naming gap here
    does not invent a Bok client
  if a separate Bok surface appears later:
    add it behind a verified contract — do not guess
}

Π.other{
  Live Jev in CI:
    not required; fixtures cover paths
    live needs TYPESAFE_API_KEY
  Official JS SDK in-plugin:
    skipped for Node 20 + zero-dep policy
    raw client mirrors presentation server
  Multipart image upload:
    JSON data_base64 supported
    multipart part not implemented in the thin client (gap)
  img2threejs --decider jev:
    existing D20 note: leave off unless spend approved
    separate from this skill-chain runtime
  botz-mcp Jev quality gates:
    referenced in presentation slides; not vendored into D20
    (integrate later via Botz if needed)
  Live LLM feed in CI:
    not required
    --feed deterministic | auto-without-creds uses templates
    live: --feed ollama|openai + D20_LLM_* / OPENAI_* / OLLAMA_HOST
  Native Ollama /api/chat:
    adapter uses OpenAI-compatible /v1/chat/completions
      (Ollama supports this)
    native schema endpoint not wrapped
}
⟧
```
