---
generated: 2026-12-30 01:00
sourceChecksum: "4202363466"
cruxLevel: 40
beforeTokens: 393
afterTokens: 391
reducedBy: 1%
confidence: 95
---

> [!IMPORTANT]
> Generated file - do not edit!

# Shipping Security Scan

```crux
⟦CRUX:shipping-security.md
Ρ{Shipping security scan; about to package, deploy|publish a game}
Κ{script paths relative to package-and-ship; run cmds from game project+prefix that folder}

Γ.run_all{
 1. Secret scan: pnpm run scan-secrets
 2. Agent-surface scan: pnpm run scan:agent-surface
 3. Dependency audit: pnpm audit
 4. Static config checks: scripts/check_shipping_security.mjs on the game project
 5. Confirm strict CSP (never "csp": null), loopback-only servers, zero .ckpt/.pt/.bin LoRAs
}
P.pnpm{pnpm run scan... are D20 plugin package.json scripts; if game project has no equivalent, say so in the report rather than counting the scan as passed}
R.refs{../../game-director/references/security-and-cost.crux.md; version floors: tauri-capacitor-butler.crux.md}

Λ.check{
  node scripts/check_shipping_security.mjs <project-dir> [--json] [--allow-live-reload]
  node scripts/check_shipping_security.mjs --help
 exit 1 on any FAIL; exit 2 when nothing could be checked
 covers config+dependency checks only; also run pnpm run scan-secrets and pnpm run scan:agent-surface in the plugin repo before release
 SKIP = file was not there; read the list and confirm nothing expected was skipped
 loose range such as "2" fails Tauri floor unless Cargo.lock shows resolved version
 --allow-live-reload is for local development only
}
⟧
```
