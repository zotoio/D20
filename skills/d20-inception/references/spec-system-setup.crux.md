---
generated: 2026-12-30 01:00
sourceChecksum: "1648917465"
cruxLevel: 40
beforeTokens: 277
afterTokens: 268
reducedBy: 3%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Spec System setup

```crux
⟦CRUX:spec-system-setup.md
Ρ{ensure Zoto Spec System installed|upgraded before inception}

Κ{plugin root = D20 plugin directory containing plugin.json}

R.ensure{
  default: install|upgrade from https://github.com/zotoio/zoto-agents
    at pinned tag v0.10.0 when Spec System missing|outdated
  script prints JSON ∋ message, installResult, reloadRequired
  tell user what version is being installed + official URL
  reloadRequired=true → pause until user reloads host » re-run script » continue
  dev override: ZOTO_SPEC_INSTALL_SOURCE_DIR=/path/to/plugins/zoto-spec-system
}

R.host{
  if .zoto/spec-system/config.yml missing in game workspace → run /z-spec-init there
}

Λ.script{
  from skill root:
    node scripts/ensure-spec-system.mjs --required 0.10.0
  node scripts/ensure-spec-system.mjs --help
    for options, env vars, exit codes
}
⟧
```
