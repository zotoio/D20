# Releasing Open Game Studio (D20)

D20 is the **single source of truth** for the `open-game-studio` Agent Plugin. The [zoto-agents](https://github.com/zotoio/zoto-agents) marketplace carries a **Cursor-only** generated copy (`plugins/open-game-studio/`) plus federated installs for Claude Code and Codex that pull pinned release commits from this repository.

## Prerequisites

- Node 20+, `pnpm`, `git`
- Optional: [`gitleaks`](https://github.com/gitleaks/gitleaks) for full secret scanning (the release script falls back to conservative heuristics)
- A clean working tree on `main` (after your release PR is merged)
- Local clone of `zotoio/zoto-agents` (sibling `../zoto-agents`, `/agent/repos/zoto-agents`, or `ZOTO_AGENTS_DIR`)

## One command

From the D20 repository root:

```bash
# Plan only (default): validate, scan, sync check, print next steps
pnpm run release -- --version 1.2.0 --dry-run --zoto-agents-dir ../zoto-agents

# Apply: bump versions, refresh marketplace copy & site docs, create local tag
pnpm run release -- --version 1.2.0 --apply --zoto-agents-dir ../zoto-agents

# After approval, publish tag (still opt-in)
pnpm run release -- --version 1.2.0 --apply --push --zoto-agents-dir ../zoto-agents
```

`--notes "..."` prepends text into a new `CHANGELOG.md` section when the version heading is missing.

## What `--apply` does

1. Bumps `plugin.json`, `package.json`, and every `skills/*/SKILL.md` `version` field
2. Ensures `CHANGELOG.md` has a section for the release
3. Runs `scripts/scan-secrets.mjs`, `pnpm validate`, and `pnpm test`
4. Commits the D20 version and `CHANGELOG.md` edits (when any files changed) before pinning or tagging so `HEAD` matches the validated release tree
5. In zoto-agents (when found):
   - Updates `plugins/open-game-studio/d20-release-pin.json` (release commit + tag for Claude/Codex)
   - Runs `sync-upstream.mjs` from this checkout at that release commit
   - Regenerates `site/open-game-studio/` docs from D20 README (no duplicated manual edits)
   - Adds any missing `/z-<skill>` wrappers
   - Bumps marketplace plugin manifests to the new version
   - Runs `node scripts/validate-template.mjs` and `pnpm -C plugins/open-game-studio test`

6. Creates an **annotated local tag** `v<version>` at the committed release `HEAD` (does not push unless `--push`)

## Published plugin contents

Git keeps editable `skills/*/references/*.md` sources. Installed plugins and the zoto-agents copy must ship only the matching `*.crux.md` files plus `CRUX.md`.

```bash
pnpm run pack-plugin -- --out /tmp/d20-plugin-pack
node scripts/pack-plugin.mjs --check --dir /tmp/d20-plugin-pack
```

When syncing zoto-agents, exclude original `skills/*/references/*.md` files (keep `*.crux.md`) so the marketplace tree matches `plugin-package.json`.

## Marketplace layout

| Client | Install source |
| --- | --- |
| **Cursor** | `plugins/open-game-studio` in zoto-agents (synced tree; keeps Cursor hook adapters and `/z-*` commands) |
| **Claude Code** | `github` source `zotoio/D20` pinned via `d20-release-pin.json` (`ref` + `sha`) |
| **Codex** | `url` source `https://github.com/zotoio/D20.git` with the same pin |

Document edits belong in **this repo** (`README.md`, `AGENTS.md`, skills). The zoto-agents site page is generated; only the marketplace install block is maintained in `plugins/open-game-studio/scripts/site/install-section.html`.

## Typical flow for a new version

1. Merge the D20 and zoto-agents release PRs to each repo’s `main`
2. On D20 `main`: `pnpm run release -- --version X.Y.Z --apply --zoto-agents-dir ../zoto-agents` (bumps/validates, commits any D20 version/changelog edits, pins zoto-agents to that release commit, and creates the local `vX.Y.Z` tag)
3. Review the local D20 release commit/tag and commit + push the zoto-agents changes from that run (version bump, sync, site, pin)
4. `pnpm run release -- --version X.Y.Z --apply --push` to push the D20 release commit and `vX.Y.Z` tag
5. Create the GitHub Release for `vX.Y.Z` in the GitHub UI if you want release notes attachments beyond the tag