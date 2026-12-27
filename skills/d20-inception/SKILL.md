---
name: d20-inception
description: D20 entry for template-guided game inception. Ensures Zoto Spec System 0.10.0+ from zotoio/zoto-agents (install/upgrade), runs d20-game-inception with adaptive branches, plan approval, and template-guided spec create/execute. Use for spec-backed game planning.
license: MIT
metadata:
  plugin: open-game-studio
  version: "1.1.0"
---

# D20 inception

Bridge **Open Game Studio** discovery (eight-stage workflow, stages **1–4** here) with **Zoto Spec System** (template-guided interview → brief → approved plan → `/z-spec-create` → `/z-spec-execute`).

## When to use

- User runs **`/D20-inception`** or asks to plan a game with specs before coding.
- User supplies either a **detailed brief** (fill gaps only) or a **vague idea** (full guided interview).

For immediate grey-box building without specs, keep using **`game-director`**.

## Step 0 — Ensure Spec System (install or upgrade)

Resolve **plugin root** as the D20 plugin directory (directory containing `plugin.json` at the repo root), then run:

```bash
node skills/d20-inception/scripts/ensure-spec-system.mjs --required 0.10.0
```

Default behavior **installs or upgrades** from **https://github.com/zotoio/zoto-agents** at pinned tag `v0.10.0` when missing/outdated. The script prints JSON including `message`, `installResult`, and `reloadRequired`.

- Tell the user what version is being installed and from which official URL.
- When `reloadRequired` is true, pause until the user reloads the host, then re-run the ensure script before continuing.
- Development override: `ZOTO_SPEC_INSTALL_SOURCE_DIR=/path/to/plugins/zoto-spec-system`.

## Step 1 — Host preconditions

If **`.zoto/spec-system/config.yml`** is missing in the **game workspace**, run **`/z-spec-init`** there.

## Step 2 — Run generic inception (plugin-relative template path)

From the **D20 plugin root** (where `plugin.json` lives), the template path is:

```text
skills/d20-inception/templates/d20-game-inception.template.yml
```

Load **`zoto-spec-inception`** from the installed Spec System plugin. Use **`node <specPluginRoot>/scripts/spec-run.mjs`** for all CLIs (no `pnpm` in the game repo).

Pass `--template` with the path above (absolute path = plugin root + segment). Optional seed brief from `$ARGUMENTS` or `@file`. Use `--resume` / `--save-session` for long interviews (`persistence.sessionArtifact` in the template).

## Step 3 — Plan approval

Before `/z-spec-create`, obtain explicit user approval of `artifacts/d20-inception-plan.md` (`execution.requiresPlanApproval`).

## Step 4 — Spec create & execute

1. Write handoff JSON via `spec-inception-handoff` to `.zoto/spec-system/inception/d20-game-inception.handoff.json`.
2. Run **`/z-spec-create`** with `@artifacts/d20-inception-brief.md` and the handoff file.
3. After the spec is **Ready for Review**, run **`/z-spec-execute`** following template execution stages (`game-director`, `worlds-and-atmosphere`, `package-and-ship`, checkpoints in the template).

## Eight stages referenced

| Stage | This command | Later |
| --- | --- | --- |
| 1. Pitch | Interview | `game-director` |
| 2. Grey box | Plan scope in brief | `greybox-and-feel` |
| 3. Fun check | Success criteria captured | `greybox-and-feel` |
| 4. Game feel | Feel priorities captured | `greybox-and-feel` |
| 5–8. World, VFX/audio, playtest | Template execution guidance | `worlds-and-atmosphere`, `package-and-ship`, … |

Source of truth: `skills/game-director/SKILL.md` §4.

## Progress

Use `TodoWrite` for: ensure/install spec system, validate template, interview, artifacts, plan approval, handoff, spec create, spec execute.