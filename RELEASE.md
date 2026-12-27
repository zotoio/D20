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
4. In zoto-agents (when found):
   - Updates `plugins/open-game-studio/d20-release-pin.json` (commit + tag for Claude/Codex)
   - Runs `sync-upstream.mjs` from this checkout
   - Regenerates `site/open-game-studio/` docs from D20 README (no duplicated manual edits)
   - Adds any missing `/z-<skill>` wrappers
   - Bumps marketplace plugin manifests to the new version
   - Runs `node scripts/validate-template.mjs` and `pnpm -C plugins/open-game-studio test`

5. Creates an **annotated local tag** `v<version>` (does not push unless `--push`)

## Marketplace layout

| Client | Install source |
| --- | --- |
| **Cursor** | `plugins/open-game-studio` in zoto-agents (synced tree; keeps Cursor hook adapters and `/z-*` commands) |
| **Claude Code** | `github` source `zotoio/D20` pinned via `d20-release-pin.json` (`ref` + `sha`) |
| **Codex** | `url` source `https://github.com/zotoio/D20.git` with the same pin |

Document edits belong in **this repo** (`README.md`, `AGENTS.md`, skills). The zoto-agents site page is generated; only the marketplace install block is maintained in `plugins/open-game-studio/scripts/site/install-section.html`.

## Typical flow for a new version

1. Merge the D20 and zoto-agents release PRs to each repo’s `main`
2. On D20 `main`: `pnpm run release -- --version X.Y.Z --apply --zoto-agents-dir ../zoto-agents`
3. Commit and push the zoto-agents changes from that run (version bump, sync, site, pin)
4. Commit any remaining D20 version/changelog changes if not already on `main`
5. `pnpm run release -- --version X.Y.Z --apply --push` to push the tag and trigger GitHub release notes
6. Create the GitHub Release for `vX.Y.Z` in the GitHub UI if you want release notes attachments beyond the tag