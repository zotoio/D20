# Changelog

## 1.2.0

- Public `zotoio/D20` repository; documented release flow (`RELEASE.md`, `pnpm run release`).
- Agent Plugins v1.1.0 MCP discovery via root `mcp.json` and the D20 local GPU MCP server.
- Skills `d20-inception`, `d20-orchestrator`, and `skill-chain-orchestrator`; bundled `scripts/skill-chains/` toolchain and `/D20-inception` spec-backed planning flow.
- Local GPU pipeline under `skills/ai-asset-pipeline/local_gpu/` (TRELLIS.2, Stable Audio 3, MCP handoff), with local NVIDIA/Linux hardware documented as optional.
- CRUX Compress v2.11.8 repository memories scaffolding under `.crux/` and `memories/`.
- Marketplace distribution: Cursor sync copy in zoto-agents; Claude Code and Codex install pinned releases from this repo.

## 1.1.0

- Initial vendor-neutral Open Game Studio Agent Plugin: 18 skills, portable security hooks, 44 upstream repositories reviewed in `SECURITY-REVIEW.md`.