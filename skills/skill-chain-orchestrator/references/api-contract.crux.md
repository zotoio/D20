---
generated: 2026-12-30 01:00
sourceChecksum: "948367841"
cruxLevel: 40
beforeTokens: 446
afterTokens: 456
reducedBy: -2%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# API Contract — TypeSafe Jev (verified)

```crux
⟦CRUX:api-contract.md
Ρ{TypeSafe Jev API contract; Noul, Choice, Score, Box, images; live|fixtures}

Κ.sources{
  do not invent fields
  https://docs.typesafe.ai/ (System One primitives)
  https://docs.typesafe.ai/api (and /api/system-one)
  https://docs.typesafe.ai/primitives/box
  https://docs.typesafe.ai/images
  zotoio/jev-feature-demo (JevClient, confidence gates, fixtures)
  zotoio/agent-sdk-jev-presentation (server.mjs image allowlist + Danger Zone header)
}

Λ.endpoint{
  POST https://api.typesafe.ai/v1/systemone
  auth: Authorization: Bearer $TYPESAFE_API_KEY
    (env only; JEV_API_KEY accepted as alias in this plugin)
}

Π.types{
  noul → noul 0..1; optional criteria.true / criteria.false
  choice → choice, probabilities, confidence; criteria map of options
  score → score, probabilities, confidence; criteria array of legend levels
  box → box {top,bottom,left,right}, confidence; needs image; no criteria
}

R.images+box{
  header TypeSafe-Danger-Zone-Images: true
    on every request that includes assets or Box
  body assets: map of opaque refs →
    { type: "image", format: "png"|"jpg"|"jpeg", data_base64 }
    (or multipart part)
  place the ref string in state / instructions; prefer UUID refs
  Box requires Jev >= 1.14
    this runtime pins jev-1.14.0 when images/Box present
    (alias jev-latest remapped)
  upstream marks images/Box as dreamer-ready (API may change)
}

P.not-depended{
  @typesafe-ai/sdk is not a plugin dependency
    (0.7.0 wants Node >= 22; D20 supports Node >= 20)
    raw HTTPS + fixtures instead
  no CLI --api-key
}
⟧
```
