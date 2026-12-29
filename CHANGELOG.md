# Changelog

## 1.3.0

- **User-first elicitation (no canned example games):** Updated `game-director`, `d20-inception`, `commands/D20-inception.md`, `AGENTS.md`, `README.md`, and `novelty-and-tropes.md` so D20 never proposes or defaults to canned starter concepts or fixed genre/idea option lists. When the user has no idea yet, the agent helps discover one from their own interests, feelings, references, or constraints using multi-select multiple-choice questions plus optional free-text `other`, with options generated strictly from what the user already said.
- **Quick win first:** Defined the smallest playable core loop (**one verb, one goal, one feedback moment**) and fast browser vertical slice with a clear **"try it now"** moment before expanding scope.
- **Guided refinement ladder:** Re-sequenced the workflow into iterative rungs (`Core Loop Feel`, `Objectives & Clarity`, `Content & Levels`, `Art Direction & Audio`, `UX, Onboarding & Mobile`, `Polish & Perf`, `Intro Video, Security & Release`), keeping the game playable after every step with playtest checkpoints, multi-select refinement questions (+ free-text `other`), and clear done definitions.
- **Sequenced quality bars:** Retained Ultra 60 fps default with graceful fallbacks, adaptive soundtrack (`MusicSeed`), `zoto` GPU intro video, security scanning, and **no Docker Hub publish** rules — sequenced along the refinement ladder rather than front-loaded.
- **Reference case studies clearly labelled:** Marked `genre-catalog.md`, the `--greybox` overlay (`src/game/sim.ts`), `procedural-levels` notes, `audio-and-music` / `visual-qa-and-workflows` CLI snippets, and `dimensions.json` as internal reference case studies / technical fixtures only — never offered as starting game ideas.
- **Validation & tests:** Added `validateNoCannedStarterIdeas()` to `scripts/validate-plugin.mjs` and negative regression cases to `scripts/test-tools.mjs`.

## 1.2.0

- Public `zotoio/D20` repository; documented release flow (`RELEASE.md`, `pnpm run release`).
- Agent Plugins v1.1.0 MCP discovery via root `mcp.json` and the D20 local GPU MCP server.
- Skills `d20-inception`, `d20-orchestrator`, and `skill-chain-orchestrator`; bundled `scripts/skill-chains/` toolchain and `/D20-inception` spec-backed planning flow.
- Local GPU pipeline under `skills/ai-asset-pipeline/local_gpu/` (TRELLIS.2, Stable Audio 3, MCP handoff), with local NVIDIA/Linux hardware documented as optional.
- CRUX Compress v2.11.8 repository memories scaffolding under `.crux/` and `memories/`.
- Marketplace distribution: Cursor sync copy in zoto-agents; Claude Code and Codex install pinned releases from this repo.

## 1.1.0

- Initial vendor-neutral Open Game Studio Agent Plugin: 18 skills, portable security hooks, 44 upstream repositories reviewed in `SECURITY-REVIEW.md`.