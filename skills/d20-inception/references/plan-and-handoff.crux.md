---
generated: 2026-12-30 01:00
sourceChecksum: "1574921750"
cruxLevel: 40
beforeTokens: 322
afterTokens: 354
reducedBy: -10%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Plan approval and handoff

```crux
⟦CRUX:plan-and-handoff.md
Ρ{plan approval then handoff to /z-spec-create and /z-spec-execute}

R.approve{
  before /z-spec-create: explicit user approval of artifacts/d20-inception-plan.md
    (execution.requiresPlanApproval in the template)
}

Γ.spec{
  1. write handoff JSON via spec-inception-handoff
     → .zoto/spec-system/inception/d20-game-inception.handoff.json (--plan-approved)
  2. run /z-spec-create w/
     @artifacts/d20-inception-brief.md
     @.zoto/spec-system/inception/d20-game-inception.handoff.json
  3. as soon as spec folder exists under workspace specsDir,
     bind inception to that spec only:
     node <specPluginRoot>/scripts/spec-run.mjs spec-inception-bind -- \
       --handoff .zoto/spec-system/inception/d20-game-inception.handoff.json \
       --spec-dir <specsDir>/<yyyymmdd>-<game-slug>
     <specPluginRoot> = pluginRoot (or installed path) in JSON
       from scripts/ensure-spec-system.mjs
  4. after spec is Ready for Review: run /z-spec-execute on that spec path
     template stages + checkpoints from
       {specDir}/.zoto/spec-system/inception.spec-binding.json
     even in a new chat|session w/o re-attaching the handoff file
}
⟧
```
