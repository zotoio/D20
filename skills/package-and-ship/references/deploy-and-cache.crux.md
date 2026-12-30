---
generated: 2026-12-30 01:00
sourceChecksum: "1272447155"
cruxLevel: 40
beforeTokens: 337
afterTokens: 322
reducedBy: 4%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Web Deploy and Cloudflare Cache Purge

```crux
⟦CRUX:deploy-and-cache.md
Ρ{Web deploy+Cloudflare cache purge; host behind Cloudflare|stale files after deploy}
Κ{script paths relative to package-and-ship; run cmds from game project+prefix that folder}

Γ.deploy{
 1. browser QA gates + shipping security scan on production build
 2. deploying is a live publish; show user what will go where; wait for explicit approval
 3. deploy dist/ w/ project's own hosting tool; ¬publish container images to Docker Hub
}

Γ.purge{
 1. purge only what changed; Vite hashes assets/, but index.html and public/ copies (e.g. assets/intro.mp4) keep names
 2. prefer --urls; --everything evicts whole zone including other sites
 3. run without --apply to show plan; add --apply after approval
 4. reload live URL; confirm new build is served
}
P.secrets{CLOUDFLARE_API_TOKEN (Cache Purge permission only) + CLOUDFLARE_ZONE_ID in environment; ¬flags; ¬commit}

Λ.purge{
  node scripts/purge_cloudflare_cache.mjs (--urls <url,url> | --everything) [--apply]
  node scripts/purge_cloudflare_cache.mjs --help
}
⟧
```
