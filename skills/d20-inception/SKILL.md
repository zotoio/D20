---
name: d20-inception
description: D20 entry for template-guided game inception. Ensures Zoto Spec System 0.9.0+ from zotoio/zoto-agents, runs the d20-game-inception template via zoto-spec-inception, captures game-director stages 1-4, and hands off to /z-spec-create. Use for spec-backed game planning instead of jumping straight into game-director.
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.1.0"
---

# D20 inception

Bridge **Open Game Studio** discovery (eight-stage workflow, stages **1–4** here) with the **Zoto Spec System** (template-guided interview → brief → plan → `/z-spec-create`).

## When to use

- User runs **`/D20-inception`** or asks to plan a game with specs before coding.
- User supplies either a **detailed brief** (fill gaps only) or a **vague idea** (full guided interview).

For immediate grey-box building without specs, keep using **`game-director`**.

## Step 0 — Ensure Spec System

From the plugin root:

```bash
node skills/d20-inception/scripts/ensure-spec-system.mjs --required 0.9.0
```

- **`status: ok`** → continue.
- Otherwise explain what will be installed from **https://github.com/zotoio/zoto-agents** (plugin **`zoto-spec-system`**, minimum **0.9.0**). After install, tell the user to **reload the host** before continuing. Do not install from unofficial sources.

When a sibling **`zoto-agents`** checkout exists, you may validate with:

```bash
pnpm --filter @zoto-agents/zoto-spec-system exec tsx scripts/spec-plugin-probe.ts --required 0.9.0
```

## Step 1 — Host preconditions

If **`.zoto/spec-system/config.yml`** is missing in the **game workspace**, run **`/z-spec-init`** there (not inside the D20 plugin repo unless that is the workspace).

## Step 2 — Run generic inception with the D20 template

Template path (this plugin):

```text
skills/d20-inception/templates/d20-game-inception.template.yml
```

Load **`zoto-spec-inception`** from the installed Spec System plugin and pass:

- `--template` → path above
- optional seed brief from `$ARGUMENTS` or `@file`

Follow that skill exactly: validate template, run `spec-inception-plan`, adaptive `askQuestion` loop, write:

- `artifacts/d20-inception-brief.md`
- `artifacts/d20-inception-plan.md`

## Step 3 — Handoff

Offer **`/z-spec-create`** with `@artifacts/d20-inception-brief.md` and prepend:

```markdown
REQUIREMENTS_GATE: satisfied

Gathered requirements:
- (bullets from captured brief fields)
```

After the spec is approved, continue with **`game-director`** for stage execution (grey box onward).

## Eight stages referenced

| Stage | This command | Later |
| --- | --- | --- |
| 1. Pitch | Interview | `game-director` |
| 2. Grey box | Plan scope in brief | `greybox-and-feel` |
| 3. Fun check | Success criteria captured | `greybox-and-feel` |
| 4. Game feel | Feel priorities captured | `greybox-and-feel` |
| 5–8. World, VFX/audio, playtest | Out of scope here | `worlds-and-atmosphere`, `package-and-ship`, … |

Source of truth: `skills/game-director/SKILL.md` §4.

## Progress

Use `TodoWrite` for: ensure spec system, validate template, interview, artifacts, spec handoff.