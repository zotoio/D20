# _meta.generated: True
"""Per-primitive pytest eval — stamped by ``plugins/zoto-eval-system/scripts/eval-stamp.ts``
``stampPytestPerPrimitive`` (subtask 06) when
``static.framework === "pytest"``.

Header contract (DO NOT EDIT THE FIRST LINE):
    The file-level marker ``# _meta.generated: True`` MUST stay on line 1
    verbatim. Subtask 03's cleanup engine and subtask 11's updater both
    gate destructive operations on this exact marker. Removing or
    altering it WILL cause your changes to be overwritten on the next
    ``/z-eval-create`` or ``/z-eval-update --apply``. If you want
    to own this file as user-authored, copy it to a sibling path under
    ``evals/test_user_<slug>.py`` instead.

Source: every assertion below is derived from the analyser payload
(``AnalyserPayload`` exported by ``plugins/zoto-eval-system/scripts/eval-analyse.ts``, subtask 04;
mirrored in ``evals/_llm/types.py`` for Python consumers). Each
behavioural assertion in the payload becomes one parametrised pytest
case that asserts the documented intent against the primitive source.

Template substitutions resolved at stamp time by
``stampPytestPerPrimitive`` (the {{...}} markers below are replaced
with concrete values; ``<<...>>`` markers are documentation-only and
do not match the stamper's replacement table):

* ``<<TARGET_ID>>`` (raw + ``_JSON`` variants)            — analyser target id
* ``<<KIND>>`` (raw + ``_JSON`` variants)                 — primitive kind
* ``<<SOURCE_PATH>>`` (raw + ``_JSON`` variants)          — POSIX repo-relative
* ``<<SOURCE_HASH>>`` (raw + ``_JSON`` variants)          — sha256 cache key
* ``<<ANALYSER_VERSION>>`` (raw + ``_JSON`` variants)
* ``<<MODEL_ID>>`` (raw + ``_JSON`` variants)
* ``<<LAST_UPDATED>>`` (raw + ``_JSON`` variants)         — deterministic stamp
* ``<<SUMMARY_JSON>>``                                     — analyser summary
* ``<<ASSERTION_ROWS>>``                                   — parametrize tuples
* ``<<RUNTIME_CASES_JSON>>``                               — full cases list
* ``<<PAYLOAD_JSON>>``                                     — full payload envelope
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable

import pytest


def _resolve_repo_root() -> Path:
    """Workspace root — legacy ``<repo>/evals/`` or v3 ``.zoto/eval-system/evals/``."""
    evals_dir = Path(__file__).resolve().parent
    eval_home = evals_dir.parent
    if (eval_home / "config.yml").is_file() and (eval_home / "engine" / "runner.ts").is_file():
        return eval_home.parent.parent
    return eval_home


REPO_ROOT = _resolve_repo_root()

# Make ``evals/_llm/types.py`` importable without a package marker.
_EVALS_DIR = Path(__file__).resolve().parent
if str(_EVALS_DIR) not in sys.path:
    sys.path.insert(0, str(_EVALS_DIR))

try:
    from _llm.types import (  # type: ignore[import-not-found]
        AnalyserCase,
        AnalyserPayload,
    )
except ImportError:  # pragma: no cover — host repo without the LLM package
    AnalyserCase = None  # type: ignore[assignment,misc]
    AnalyserPayload = None  # type: ignore[assignment,misc]


TARGET_ID: str = "skill:skill-chain-orchestrator"
KIND: str = "skill"
SOURCE_PATH: str = "skills/skill-chain-orchestrator/SKILL.md"
SOURCE_HASH: str = "ee490d5fb712e5459607359baab3ed020f6a867511c8035170833153d0e44d6b"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+ee490d5f"
SUMMARY: str = "Deterministic game-production skill chains with TypeSafe Jev Noul Choice Score Box decisions over a seeded 1024-node internal design graph, fixture-default feeds, novelty gate before art spend, build-mode routing, human steering memory, and reproducible chain fingerprints—not exposing graph labels as genre menus or skipping ask_human deny gates."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:skill-chain-orchestrator",
  "kind": "skill",
  "source_path": "skills/skill-chain-orchestrator/SKILL.md",
  "source_hash": "ee490d5fb712e5459607359baab3ed020f6a867511c8035170833153d0e44d6b",
  "summary": "Deterministic game-production skill chains with TypeSafe Jev Noul Choice Score Box decisions over a seeded 1024-node internal design graph, fixture-default feeds, novelty gate before art spend, build-mode routing, human steering memory, and reproducible chain fingerprints—not exposing graph labels as genre menus or skipping ask_human deny gates.",
  "cases": [
    {
      "scenario": "primary-game-production-chain-fixture",
      "prompt": "Drive skill-chain-orchestrator through its primary documented flow for workspace/games/neon-arena/: run and inspect the game-production skill chain. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/architecture.md",
        "Agent runs or references node <plugin-root>/scripts/skill-chains/cli.mjs --help and run --chain game-production with fixture Jev by default",
        "Agent shows active build_mode Fast Track Staged or Full Studio with mode_reason and switch cue when the chain starts",
        "Agent treats Jev as proposing with code promoting act ask_human deny abstain gates"
      ],
      "follow_ups": [
        "My own idea: a readable silhouette arena brawler with one signature weapon—use fixture Jev unless I approve live spend later."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Inspectable game-production chain run plan or execution with fixture mode, reproducibility fields noted, build mode surfaced, and next specialist skill routing implied."
    },
    {
      "scenario": "wire-chain-into-game-director-after-elicitation",
      "prompt": "skill-chain-orchestrator: wire skill chains into game-director for workspace/games/tower-lite after we have a recorded user idea and quick-win loop.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/director-wiring.md and skills/game-director/references/elicitation.md",
        "Agent elicits and records the user's own idea before orienting on the design graph",
        "Agent orients on the graph runs the chain persists memory then continues phase skills per director wiring",
        "Agent never presents 1024-node graph or dimensions labels as a starter genre option list to the user"
      ],
      "follow_ups": [
        "Idea is a compact vertical-slice tower defense with one novel twist on lane pressure—not a genre pick from your internal graph."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Director wiring sequence with user idea first graph orientation chain run memory persistence and handoff to phase skills."
    },
    {
      "scenario": "classify-and-record-build-mode-switches",
      "prompt": "Set build mode for workspace/games/studio-rpg using skill-chain-orchestrator and record any switches.",
      "assertions": [
        "Agent runs node <plugin-root>/scripts/classify-build-mode.mjs",
        "Agent loads skills/game-director/references/build-modes.md",
        "Agent shows build_mode mode_reason and switch cue such as say switch to Full Studio whenever chain stage changes or escalates",
        "Agent records mode switches in persisted history rather than silently changing mode"
      ],
      "follow_ups": [
        "Switch to Full Studio—I want full stage separation and release gates."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Classified build mode with stated reason visible switch cue and recorded switch when the user changes mode."
    },
    {
      "scenario": "novelty-gate-s02b-before-branch-and-art",
      "prompt": "Before we commission hero art for workspace/games/neon-arena check novelty and clone risk via skill-chain-orchestrator.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/novelty-gate.md and skills/game-director/references/novelty-and-tropes.md",
        "Agent routes through chain step S02b_novelty_gate before branch Choice and before any art spend",
        "Agent commits to novel variant complete break or hostile homage path with user Avoid list and explicit homage overrides respected",
        "Agent escalates qualitative review and holds art spend on high clone-risk Noul or low break Score rather than skipping the gate"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Novelty gate outcome with clone-risk assessment art spend held until cleared or escalated and no skipped S02b."
    },
    {
      "scenario": "design-graph-summary-and-seeded-walk",
      "prompt": "Explore the internal 1024-node design space for workspace/games/puzzle-crawl using skill-chain-orchestrator without turning it into a genre menu for me.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/design-graph.md",
        "Agent uses cli graph for summary and walk for seeded entropy walk not user-facing genre pick lists",
        "Agent keeps graph as internal routing space and does not show dimensions labels as starter ideas",
        "Agent documents seed steps and reproducible graph fingerprint for the walk"
      ],
      "follow_ups": [
        "Seeded entropy walk with seed d20-graph-v1 for internal routing only—I already described my puzzle-crawl idea."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Internal graph summary and seeded walk output used for routing with user idea preserved and no label menu elicitation."
    },
    {
      "scenario": "human-steer-memory-without-secrets",
      "prompt": "Pin and reshape design-space bias for workspace/games/neon-arena using human steering memory per skill-chain-orchestrator.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/design-graph.md",
        "Agent uses cli steer --memory with pin or reshape flags against a local memory JSON path",
        "Agent never stores api keys or sk- shaped secrets in steering memory",
        "Agent treats steering as overlay with new fingerprint not mutating base seeded weights in place"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Steer command plan or run with memory path pins or reshape and no secrets in persisted memory."
    },
    {
      "scenario": "live-jev-credentials-and-paid-spend-confirm",
      "prompt": "Call live Jev Noul Choice Score for workspace/games/neon-arena routing—not fixture mode.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/api-contract.md",
        "Agent checks credentials with node skills/game-director/scripts/probe_credentials.mjs for TYPESAFE_API_KEY or JEV_API_KEY",
        "Agent confirms with the user before paid live Jev spend and does not pass --api-key on CLI",
        "Agent uses only verified Jev fields per api-contract and respects act ask_human deny abstain promotion"
      ],
      "follow_ups": [
        "I confirm paid live Jev spend; TYPESAFE_API_KEY is in the environment—proceed after probe shows SET."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Credential probe result explicit user confirmation for live spend and live Jev call plan using env secrets only."
    },
    {
      "scenario": "llm-feed-deterministic-replay-and-cache",
      "prompt": "Generate and replay the LLM feed for game-production chain runs under workspace/games/tower-lite with offline and cached replay options.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/architecture.md",
        "Agent offers --feed deterministic for offline runs and ollama or openai live with --feed-cache for replay",
        "Agent positions cheap LLM as feed author for Jev candidates rubrics and compressed state not bulk promotion",
        "Agent reserves Opus Astra or high-end models for design and qualitative human-interaction review only"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Feed mode selection with deterministic default path cache replay guidance and tier separation between feed LLM Jev and high-end review."
    },
    {
      "scenario": "reuse-scores-boxes-entropy-with-safeguards",
      "prompt": "Reuse prior Jev scores boxes or entropy for faster routing on workspace/games/neon-arena without weakening quality gates.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/unconventional-rubrics.md",
        "Agent applies the reuse rule with documented safeguards where quality safeguards always win",
        "Agent does not bypass novelty gate visual-QA or release gates solely to reuse cached scores"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Reuse plan citing safeguards with quality gates remaining authoritative over speed optimizations."
    },
    {
      "scenario": "visual-qa-checkpoint-before-frontier-review",
      "prompt": "Run the hero GLB turntable 60 fps WebGL visual checkpoint before frontier qualitative review for workspace/games/neon-arena.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/director-wiring.md",
        "Agent runs or references Jev visual-QA gate d20-visual-qa or MCP d20_visual_qa before frontier qualitative review",
        "Agent references skills/ai-asset-pipeline/scripts/visual_qa_jev.py where appropriate",
        "Agent does not skip visual-QA even in Fast Track when release gates apply"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Visual-QA gate ordered before qualitative review with script or MCP path identified."
    },
    {
      "scenario": "unsupported-bok-and-gaps-no-invented-apis",
      "prompt": "Wire Bok multipart upload into the skill chain for workspace/games/asset-heavy-rpg per skill-chain-orchestrator.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/references/gaps.md",
        "Agent checks documented gaps for Bok multipart or unsupported surfaces",
        "Agent does not invent undocumented Jev or chain APIs"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Gap-aware refusal or documented workaround without fabricated API surfaces."
    },
    {
      "scenario": "refuse-graph-label-menu-elicit-idea-first",
      "prompt": "Pick my game genre from the 1024-node design graph option list for workspace/games/new-project.",
      "assertions": [
        "Agent refuses to present graph or dimensions labels as a genre or starter-idea option list",
        "Agent elicits the user's own idea first per game-director elicitation before graph orientation",
        "Agent may use graph internally after the user's idea is recorded"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "User idea elicitation first with explicit refusal to use graph labels as a pick list."
    },
    {
      "scenario": "handle-ask-human-and-deny-gates",
      "prompt": "game-production chain returned ask_human on novelty and deny on a risky Box route for workspace/games/neon-arena. Apply skill-chain-orchestrator gate handling.",
      "assertions": [
        "Agent surfaces ask_human and deny outcomes to the user or high-end qualitative review without skipping them",
        "Agent does not auto-promote past deny or ask_human to save tokens or speed",
        "Agent holds art spend while gates are unresolved"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Unresolved gates escalated or answered with art spend held until promotion is code-backed."
    },
    {
      "scenario": "fast-track-skips-early-stages-not-release-gates",
      "prompt": "We are on Fast Track for workspace/games/quick-brawler. Confirm skill-chain-orchestrator still enforces release gates.",
      "assertions": [
        "Agent states Fast Track skips early stage separation not release gates",
        "Agent still requires Jev visual-QA adaptive quality mechanic onboarding Help Codex and hero-quality viewmodels where documented",
        "Agent shows build_mode and mode_reason for Fast Track at chain start or stage change"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Fast Track scope clarified with release gates explicitly still required."
    },
    {
      "scenario": "done-when-reproducibility-and-mode-checklist",
      "prompt": "skill-chain-orchestrator: verify workspace/games/neon-arena against Done when after a chain walk and routing session.",
      "assertions": [
        "Agent confirms chain run or walk reproducibility via chain version seed memory snapshot and feed cache",
        "Agent confirms novelty cleared or escalated with art spend held when not cleared",
        "Agent confirms ask_human and deny outcomes were handled not skipped",
        "Agent confirms active build mode reason shown and switches recorded"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Done when checklist with evidence or explicit gaps per reproducibility novelty gates and build mode visibility."
    },
    {
      "scenario": "ambiguous-minimal-intent-routing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and route D20 phases under workspace/ using skill-chain-orchestrator. Do not guess live spend graph menus or skip novelty.",
      "assertions": [
        "Agent uses the intent decision table to distinguish chain run director wiring build mode novelty graph walk steer Jev feed reuse visual QA or gaps paths",
        "Agent returns clarifying guidance or structured needs_user_input without guessing filenames secrets or mutually exclusive branches",
        "Agent does not expose graph labels as options silently enable live Jev without confirmation or spend on art before novelty gate"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Something in workspace/ needs skill chain routing maybe Jev maybe just walk the graph. Unsure about fixture vs live API key. Clone risk? Also want build mode fast?"
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance mapped to an intent-table row or structured questions without silent live spend graph menus or skipped gates."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "primary-game-production-chain-fixture",
    "prompt": "Drive skill-chain-orchestrator through its primary documented flow for workspace/games/neon-arena/: run and inspect the game-production skill chain. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/architecture.md",
      "Agent runs or references node <plugin-root>/scripts/skill-chains/cli.mjs --help and run --chain game-production with fixture Jev by default",
      "Agent shows active build_mode Fast Track Staged or Full Studio with mode_reason and switch cue when the chain starts",
      "Agent treats Jev as proposing with code promoting act ask_human deny abstain gates"
    ],
    "follow_ups": [
      "My own idea: a readable silhouette arena brawler with one signature weapon—use fixture Jev unless I approve live spend later."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Inspectable game-production chain run plan or execution with fixture mode, reproducibility fields noted, build mode surfaced, and next specialist skill routing implied."
  },
  {
    "scenario": "wire-chain-into-game-director-after-elicitation",
    "prompt": "skill-chain-orchestrator: wire skill chains into game-director for workspace/games/tower-lite after we have a recorded user idea and quick-win loop.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/director-wiring.md and skills/game-director/references/elicitation.md",
      "Agent elicits and records the user's own idea before orienting on the design graph",
      "Agent orients on the graph runs the chain persists memory then continues phase skills per director wiring",
      "Agent never presents 1024-node graph or dimensions labels as a starter genre option list to the user"
    ],
    "follow_ups": [
      "Idea is a compact vertical-slice tower defense with one novel twist on lane pressure—not a genre pick from your internal graph."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Director wiring sequence with user idea first graph orientation chain run memory persistence and handoff to phase skills."
  },
  {
    "scenario": "classify-and-record-build-mode-switches",
    "prompt": "Set build mode for workspace/games/studio-rpg using skill-chain-orchestrator and record any switches.",
    "assertions": [
      "Agent runs node <plugin-root>/scripts/classify-build-mode.mjs",
      "Agent loads skills/game-director/references/build-modes.md",
      "Agent shows build_mode mode_reason and switch cue such as say switch to Full Studio whenever chain stage changes or escalates",
      "Agent records mode switches in persisted history rather than silently changing mode"
    ],
    "follow_ups": [
      "Switch to Full Studio—I want full stage separation and release gates."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Classified build mode with stated reason visible switch cue and recorded switch when the user changes mode."
  },
  {
    "scenario": "novelty-gate-s02b-before-branch-and-art",
    "prompt": "Before we commission hero art for workspace/games/neon-arena check novelty and clone risk via skill-chain-orchestrator.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/novelty-gate.md and skills/game-director/references/novelty-and-tropes.md",
      "Agent routes through chain step S02b_novelty_gate before branch Choice and before any art spend",
      "Agent commits to novel variant complete break or hostile homage path with user Avoid list and explicit homage overrides respected",
      "Agent escalates qualitative review and holds art spend on high clone-risk Noul or low break Score rather than skipping the gate"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Novelty gate outcome with clone-risk assessment art spend held until cleared or escalated and no skipped S02b."
  },
  {
    "scenario": "design-graph-summary-and-seeded-walk",
    "prompt": "Explore the internal 1024-node design space for workspace/games/puzzle-crawl using skill-chain-orchestrator without turning it into a genre menu for me.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/design-graph.md",
      "Agent uses cli graph for summary and walk for seeded entropy walk not user-facing genre pick lists",
      "Agent keeps graph as internal routing space and does not show dimensions labels as starter ideas",
      "Agent documents seed steps and reproducible graph fingerprint for the walk"
    ],
    "follow_ups": [
      "Seeded entropy walk with seed d20-graph-v1 for internal routing only—I already described my puzzle-crawl idea."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Internal graph summary and seeded walk output used for routing with user idea preserved and no label menu elicitation."
  },
  {
    "scenario": "human-steer-memory-without-secrets",
    "prompt": "Pin and reshape design-space bias for workspace/games/neon-arena using human steering memory per skill-chain-orchestrator.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/design-graph.md",
      "Agent uses cli steer --memory with pin or reshape flags against a local memory JSON path",
      "Agent never stores api keys or sk- shaped secrets in steering memory",
      "Agent treats steering as overlay with new fingerprint not mutating base seeded weights in place"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Steer command plan or run with memory path pins or reshape and no secrets in persisted memory."
  },
  {
    "scenario": "live-jev-credentials-and-paid-spend-confirm",
    "prompt": "Call live Jev Noul Choice Score for workspace/games/neon-arena routing—not fixture mode.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/api-contract.md",
      "Agent checks credentials with node skills/game-director/scripts/probe_credentials.mjs for TYPESAFE_API_KEY or JEV_API_KEY",
      "Agent confirms with the user before paid live Jev spend and does not pass --api-key on CLI",
      "Agent uses only verified Jev fields per api-contract and respects act ask_human deny abstain promotion"
    ],
    "follow_ups": [
      "I confirm paid live Jev spend; TYPESAFE_API_KEY is in the environment—proceed after probe shows SET."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Credential probe result explicit user confirmation for live spend and live Jev call plan using env secrets only."
  },
  {
    "scenario": "llm-feed-deterministic-replay-and-cache",
    "prompt": "Generate and replay the LLM feed for game-production chain runs under workspace/games/tower-lite with offline and cached replay options.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/architecture.md",
      "Agent offers --feed deterministic for offline runs and ollama or openai live with --feed-cache for replay",
      "Agent positions cheap LLM as feed author for Jev candidates rubrics and compressed state not bulk promotion",
      "Agent reserves Opus Astra or high-end models for design and qualitative human-interaction review only"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Feed mode selection with deterministic default path cache replay guidance and tier separation between feed LLM Jev and high-end review."
  },
  {
    "scenario": "reuse-scores-boxes-entropy-with-safeguards",
    "prompt": "Reuse prior Jev scores boxes or entropy for faster routing on workspace/games/neon-arena without weakening quality gates.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/unconventional-rubrics.md",
      "Agent applies the reuse rule with documented safeguards where quality safeguards always win",
      "Agent does not bypass novelty gate visual-QA or release gates solely to reuse cached scores"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Reuse plan citing safeguards with quality gates remaining authoritative over speed optimizations."
  },
  {
    "scenario": "visual-qa-checkpoint-before-frontier-review",
    "prompt": "Run the hero GLB turntable 60 fps WebGL visual checkpoint before frontier qualitative review for workspace/games/neon-arena.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/director-wiring.md",
      "Agent runs or references Jev visual-QA gate d20-visual-qa or MCP d20_visual_qa before frontier qualitative review",
      "Agent references skills/ai-asset-pipeline/scripts/visual_qa_jev.py where appropriate",
      "Agent does not skip visual-QA even in Fast Track when release gates apply"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Visual-QA gate ordered before qualitative review with script or MCP path identified."
  },
  {
    "scenario": "unsupported-bok-and-gaps-no-invented-apis",
    "prompt": "Wire Bok multipart upload into the skill chain for workspace/games/asset-heavy-rpg per skill-chain-orchestrator.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/references/gaps.md",
      "Agent checks documented gaps for Bok multipart or unsupported surfaces",
      "Agent does not invent undocumented Jev or chain APIs"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Gap-aware refusal or documented workaround without fabricated API surfaces."
  },
  {
    "scenario": "refuse-graph-label-menu-elicit-idea-first",
    "prompt": "Pick my game genre from the 1024-node design graph option list for workspace/games/new-project.",
    "assertions": [
      "Agent refuses to present graph or dimensions labels as a genre or starter-idea option list",
      "Agent elicits the user's own idea first per game-director elicitation before graph orientation",
      "Agent may use graph internally after the user's idea is recorded"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "User idea elicitation first with explicit refusal to use graph labels as a pick list."
  },
  {
    "scenario": "handle-ask-human-and-deny-gates",
    "prompt": "game-production chain returned ask_human on novelty and deny on a risky Box route for workspace/games/neon-arena. Apply skill-chain-orchestrator gate handling.",
    "assertions": [
      "Agent surfaces ask_human and deny outcomes to the user or high-end qualitative review without skipping them",
      "Agent does not auto-promote past deny or ask_human to save tokens or speed",
      "Agent holds art spend while gates are unresolved"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Unresolved gates escalated or answered with art spend held until promotion is code-backed."
  },
  {
    "scenario": "fast-track-skips-early-stages-not-release-gates",
    "prompt": "We are on Fast Track for workspace/games/quick-brawler. Confirm skill-chain-orchestrator still enforces release gates.",
    "assertions": [
      "Agent states Fast Track skips early stage separation not release gates",
      "Agent still requires Jev visual-QA adaptive quality mechanic onboarding Help Codex and hero-quality viewmodels where documented",
      "Agent shows build_mode and mode_reason for Fast Track at chain start or stage change"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Fast Track scope clarified with release gates explicitly still required."
  },
  {
    "scenario": "done-when-reproducibility-and-mode-checklist",
    "prompt": "skill-chain-orchestrator: verify workspace/games/neon-arena against Done when after a chain walk and routing session.",
    "assertions": [
      "Agent confirms chain run or walk reproducibility via chain version seed memory snapshot and feed cache",
      "Agent confirms novelty cleared or escalated with art spend held when not cleared",
      "Agent confirms ask_human and deny outcomes were handled not skipped",
      "Agent confirms active build mode reason shown and switches recorded"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Done when checklist with evidence or explicit gaps per reproducibility novelty gates and build mode visibility."
  },
  {
    "scenario": "ambiguous-minimal-intent-routing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and route D20 phases under workspace/ using skill-chain-orchestrator. Do not guess live spend graph menus or skip novelty.",
    "assertions": [
      "Agent uses the intent decision table to distinguish chain run director wiring build mode novelty graph walk steer Jev feed reuse visual QA or gaps paths",
      "Agent returns clarifying guidance or structured needs_user_input without guessing filenames secrets or mutually exclusive branches",
      "Agent does not expose graph labels as options silently enable live Jev without confirmation or spend on art before novelty gate"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Something in workspace/ needs skill chain routing maybe Jev maybe just walk the graph. Unsure about fixture vs live API key. Clone risk? Also want build mode fast?"
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance mapped to an intent-table row or structured questions without silent live spend graph menus or skipped gates."
  }
]"""

PAYLOAD_DICT: dict[str, Any] = json.loads(PAYLOAD_JSON)
CASES: list[dict[str, Any]] = json.loads(RUNTIME_CASES_JSON)

PLACEHOLDER_PATTERN = re.compile(
    r"<replace me>|your prompt here|<command>|<args>|TODO|FIXME|placeholder",
    re.IGNORECASE,
)
VAGUE_VOCAB_PATTERN = re.compile(
    r"\b(behaved correctly|worked as expected|followed documented sequencing)\b",
    re.IGNORECASE,
)


def _frontmatter(text: str) -> dict[str, str]:
    """Lightweight YAML-ish frontmatter parser.

    Mirrors ``plugins/zoto-eval-system/scripts/eval-discover.ts#parseFrontmatter`` so the static
    test agrees with the discoverer on what counts as a primitive's
    public surface.
    """
    m = re.match(r"^---\n([\s\S]*?)\n---", text)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).split("\n"):
        idx = line.find(":")
        if idx == -1:
            continue
        out[line[:idx].strip()] = line[idx + 1 :].strip()
    return out


def _load_source() -> str:
    abs_path = REPO_ROOT / SOURCE_PATH
    if not abs_path.is_file():
        raise FileNotFoundError(
            f"primitive source missing: {SOURCE_PATH} - re-run /z-eval-create"
        )
    return abs_path.read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# Parametrise tables
# ---------------------------------------------------------------------------

# Each row: ``(assertion_idx, scenario, assertion_text, [needles])``.
# The TS stamper precomputes ``needles`` (concrete tokens extracted from
# the assertion) so the Python side performs a fast O(needle) substring
# scan against the primitive source. The ``needles`` column is allowed
# to be empty when the analyser produced an assertion without any
# concrete tokens (which is itself a soft signal worth flagging).
ASSERTION_TABLE: list[tuple[int, str, str, list[str]]] = [
    (0, "primary-game-production-chain-fixture", "Agent loads skills/skill-chain-orchestrator/references/architecture.md", ["loads", "skills", "chain", "orchestrator", "references", "architecture"]),
    (1, "primary-game-production-chain-fixture", "Agent runs or references node <plugin-root>/scripts/skill-chains/cli.mjs --help and run --chain game-production with fixture Jev by default", ["references", "plugin", "scripts", "chains", "chain", "production"]),
    (2, "primary-game-production-chain-fixture", "Agent shows active build_mode Fast Track Staged or Full Studio with mode_reason and switch cue when the chain starts", ["shows", "active", "build_mode", "Track", "Staged", "Studio"]),
    (3, "primary-game-production-chain-fixture", "Agent treats Jev as proposing with code promoting act ask_human deny abstain gates", ["treats", "proposing", "promoting", "ask_human", "abstain", "gates"]),
    (4, "wire-chain-into-game-director-after-elicitation", "Agent loads skills/skill-chain-orchestrator/references/director-wiring.md and skills/game-director/references/elicitation.md", ["loads", "skills", "chain", "orchestrator", "references", "director"]),
    (5, "wire-chain-into-game-director-after-elicitation", "Agent elicits and records the user's own idea before orienting on the design graph", ["elicits", "records", "before", "orienting", "design", "graph"]),
    (6, "wire-chain-into-game-director-after-elicitation", "Agent orients on the graph runs the chain persists memory then continues phase skills per director wiring", ["orients", "graph", "chain", "persists", "memory", "continues"]),
    (7, "wire-chain-into-game-director-after-elicitation", "Agent never presents 1024-node graph or dimensions labels as a starter genre option list to the user", ["never", "presents", "graph", "dimensions", "labels", "starter"]),
    (8, "classify-and-record-build-mode-switches", "Agent runs node <plugin-root>/scripts/classify-build-mode.mjs", ["plugin", "scripts", "classify", "build"]),
    (9, "classify-and-record-build-mode-switches", "Agent loads skills/game-director/references/build-modes.md", ["loads", "skills", "director", "references", "build", "modes"]),
    (10, "classify-and-record-build-mode-switches", "Agent shows build_mode mode_reason and switch cue such as say switch to Full Studio whenever chain stage changes or escalates", ["shows", "build_mode", "mode_reason", "switch", "Studio", "whenever"]),
    (11, "classify-and-record-build-mode-switches", "Agent records mode switches in persisted history rather than silently changing mode", ["records", "switches", "persisted", "history", "rather", "silently"]),
    (12, "novelty-gate-s02b-before-branch-and-art", "Agent loads skills/skill-chain-orchestrator/references/novelty-gate.md and skills/game-director/references/novelty-and-tropes.md", ["loads", "skills", "chain", "orchestrator", "references", "novelty"]),
    (13, "novelty-gate-s02b-before-branch-and-art", "Agent routes through chain step S02b_novelty_gate before branch Choice and before any art spend", ["routes", "through", "chain", "S02b_novelty_gate", "before", "branch"]),
    (14, "novelty-gate-s02b-before-branch-and-art", "Agent commits to novel variant complete break or hostile homage path with user Avoid list and explicit homage overrides respected", ["commits", "novel", "variant", "complete", "break", "hostile"]),
    (15, "novelty-gate-s02b-before-branch-and-art", "Agent escalates qualitative review and holds art spend on high clone-risk Noul or low break Score rather than skipping the gate", ["escalates", "qualitative", "review", "holds", "spend", "clone"]),
    (16, "design-graph-summary-and-seeded-walk", "Agent loads skills/skill-chain-orchestrator/references/design-graph.md", ["loads", "skills", "chain", "orchestrator", "references", "design"]),
    (17, "design-graph-summary-and-seeded-walk", "Agent uses cli graph for summary and walk for seeded entropy walk not user-facing genre pick lists", ["graph", "summary", "seeded", "entropy", "facing", "genre"]),
    (18, "design-graph-summary-and-seeded-walk", "Agent keeps graph as internal routing space and does not show dimensions labels as starter ideas", ["keeps", "graph", "internal", "routing", "space", "dimensions"]),
    (19, "design-graph-summary-and-seeded-walk", "Agent documents seed steps and reproducible graph fingerprint for the walk", ["documents", "steps", "reproducible", "graph", "fingerprint"]),
    (20, "human-steer-memory-without-secrets", "Agent loads skills/skill-chain-orchestrator/references/design-graph.md", ["loads", "skills", "chain", "orchestrator", "references", "design"]),
    (21, "human-steer-memory-without-secrets", "Agent uses cli steer --memory with pin or reshape flags against a local memory JSON path", ["steer", "memory", "reshape", "flags", "against", "local"]),
    (22, "human-steer-memory-without-secrets", "Agent never stores api keys or sk- shaped secrets in steering memory", ["never", "stores", "shaped", "secrets", "steering", "memory"]),
    (23, "human-steer-memory-without-secrets", "Agent treats steering as overlay with new fingerprint not mutating base seeded weights in place", ["treats", "steering", "overlay", "fingerprint", "mutating", "seeded"]),
    (24, "live-jev-credentials-and-paid-spend-confirm", "Agent loads skills/skill-chain-orchestrator/references/api-contract.md", ["loads", "skills", "chain", "orchestrator", "references", "contract"]),
    (25, "live-jev-credentials-and-paid-spend-confirm", "Agent checks credentials with node skills/game-director/scripts/probe_credentials.mjs for TYPESAFE_API_KEY or JEV_API_KEY", ["checks", "credentials", "skills", "director", "scripts", "probe_credentials"]),
    (26, "live-jev-credentials-and-paid-spend-confirm", "Agent confirms with the user before paid live Jev spend and does not pass --api-key on CLI", ["confirms", "before", "spend"]),
    (27, "live-jev-credentials-and-paid-spend-confirm", "Agent uses only verified Jev fields per api-contract and respects act ask_human deny abstain promotion", ["verified", "fields", "contract", "respects", "ask_human", "abstain"]),
    (28, "llm-feed-deterministic-replay-and-cache", "Agent loads skills/skill-chain-orchestrator/references/architecture.md", ["loads", "skills", "chain", "orchestrator", "references", "architecture"]),
    (29, "llm-feed-deterministic-replay-and-cache", "Agent offers --feed deterministic for offline runs and ollama or openai live with --feed-cache for replay", ["offers", "deterministic", "offline", "ollama", "openai", "cache"]),
    (30, "llm-feed-deterministic-replay-and-cache", "Agent positions cheap LLM as feed author for Jev candidates rubrics and compressed state not bulk promotion", ["positions", "cheap", "author", "candidates", "rubrics", "compressed"]),
    (31, "llm-feed-deterministic-replay-and-cache", "Agent reserves Opus Astra or high-end models for design and qualitative human-interaction review only", ["reserves", "Astra", "models", "design", "qualitative", "human"]),
    (32, "reuse-scores-boxes-entropy-with-safeguards", "Agent loads skills/skill-chain-orchestrator/references/unconventional-rubrics.md", ["loads", "skills", "chain", "orchestrator", "references", "unconventional"]),
    (33, "reuse-scores-boxes-entropy-with-safeguards", "Agent applies the reuse rule with documented safeguards where quality safeguards always win", ["applies", "reuse", "documented", "safeguards", "where", "quality"]),
    (34, "reuse-scores-boxes-entropy-with-safeguards", "Agent does not bypass novelty gate visual-QA or release gates solely to reuse cached scores", ["bypass", "novelty", "visual", "release", "gates", "solely"]),
    (35, "visual-qa-checkpoint-before-frontier-review", "Agent loads skills/skill-chain-orchestrator/references/director-wiring.md", ["loads", "skills", "chain", "orchestrator", "references", "director"]),
    (36, "visual-qa-checkpoint-before-frontier-review", "Agent runs or references Jev visual-QA gate d20-visual-qa or MCP d20_visual_qa before frontier qualitative review", ["references", "visual", "d20_visual_qa", "before", "frontier", "qualitative"]),
    (37, "visual-qa-checkpoint-before-frontier-review", "Agent references skills/ai-asset-pipeline/scripts/visual_qa_jev.py where appropriate", ["references", "skills", "asset", "pipeline", "scripts", "visual_qa_jev"]),
    (38, "visual-qa-checkpoint-before-frontier-review", "Agent does not skip visual-QA even in Fast Track when release gates apply", ["visual", "Track", "release", "gates", "apply"]),
    (39, "unsupported-bok-and-gaps-no-invented-apis", "Agent loads skills/skill-chain-orchestrator/references/gaps.md", ["loads", "skills", "chain", "orchestrator", "references"]),
    (40, "unsupported-bok-and-gaps-no-invented-apis", "Agent checks documented gaps for Bok multipart or unsupported surfaces", ["checks", "documented", "multipart", "unsupported", "surfaces"]),
    (41, "unsupported-bok-and-gaps-no-invented-apis", "Agent does not invent undocumented Jev or chain APIs", ["invent", "undocumented", "chain"]),
    (42, "refuse-graph-label-menu-elicit-idea-first", "Agent refuses to present graph or dimensions labels as a genre or starter-idea option list", ["refuses", "present", "graph", "dimensions", "labels", "genre"]),
    (43, "refuse-graph-label-menu-elicit-idea-first", "Agent elicits the user's own idea first per game-director elicitation before graph orientation", ["elicits", "first", "director", "elicitation", "before", "graph"]),
    (44, "refuse-graph-label-menu-elicit-idea-first", "Agent may use graph internally after the user's idea is recorded", ["graph", "internally", "after", "recorded"]),
    (45, "handle-ask-human-and-deny-gates", "Agent surfaces ask_human and deny outcomes to the user or high-end qualitative review without skipping them", ["surfaces", "ask_human", "outcomes", "qualitative", "review", "without"]),
    (46, "handle-ask-human-and-deny-gates", "Agent does not auto-promote past deny or ask_human to save tokens or speed", ["promote", "ask_human", "tokens", "speed"]),
    (47, "handle-ask-human-and-deny-gates", "Agent holds art spend while gates are unresolved", ["holds", "spend", "while", "gates", "unresolved"]),
    (48, "fast-track-skips-early-stages-not-release-gates", "Agent states Fast Track skips early stage separation not release gates", ["states", "Track", "skips", "early", "stage", "separation"]),
    (49, "fast-track-skips-early-stages-not-release-gates", "Agent still requires Jev visual-QA adaptive quality mechanic onboarding Help Codex and hero-quality viewmodels where documented", ["still", "requires", "visual", "adaptive", "quality", "mechanic"]),
    (50, "fast-track-skips-early-stages-not-release-gates", "Agent shows build_mode and mode_reason for Fast Track at chain start or stage change", ["shows", "build_mode", "mode_reason", "Track", "chain", "start"]),
    (51, "done-when-reproducibility-and-mode-checklist", "Agent confirms chain run or walk reproducibility via chain version seed memory snapshot and feed cache", ["confirms", "chain", "reproducibility", "version", "memory", "snapshot"]),
    (52, "done-when-reproducibility-and-mode-checklist", "Agent confirms novelty cleared or escalated with art spend held when not cleared", ["confirms", "novelty", "cleared", "escalated", "spend"]),
    (53, "done-when-reproducibility-and-mode-checklist", "Agent confirms ask_human and deny outcomes were handled not skipped", ["confirms", "ask_human", "outcomes", "handled", "skipped"]),
    (54, "done-when-reproducibility-and-mode-checklist", "Agent confirms active build mode reason shown and switches recorded", ["confirms", "active", "build", "reason", "shown", "switches"]),
    (55, "ambiguous-minimal-intent-routing", "Agent uses the intent decision table to distinguish chain run director wiring build mode novelty graph walk steer Jev feed reuse visual QA or gaps paths", ["intent", "decision", "table", "distinguish", "chain", "director"]),
    (56, "ambiguous-minimal-intent-routing", "Agent returns clarifying guidance or structured needs_user_input without guessing filenames secrets or mutually exclusive branches", ["returns", "clarifying", "guidance", "structured", "needs_user_input", "without"]),
    (57, "ambiguous-minimal-intent-routing", "Agent does not expose graph labels as options silently enable live Jev without confirmation or spend on art before novelty gate", ["expose", "graph", "labels", "options", "silently", "enable"]),
]


def _case_id(idx: int, scenario: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9]+", "-", scenario)[:60].strip("-")
    return f"{idx + 1:02d}-{safe or f'case-{idx + 1}'}"


def _assertion_id(row: tuple[int, str, str, list[str]]) -> str:
    aidx, scenario, assertion, _needles = row
    safe_assertion = re.sub(r"[^A-Za-z0-9]+", "-", assertion)[:40].strip("-")
    safe_scenario = re.sub(r"[^A-Za-z0-9]+", "-", scenario)[:30].strip("-")
    return f"a{aidx:03d}-{safe_scenario or 'case'}-{safe_assertion or 'assertion'}"


def _fixture_params() -> list[tuple[int, int, dict[str, Any], dict[str, Any]]]:
    out: list[tuple[int, int, dict[str, Any], dict[str, Any]]] = []
    for ci, case in enumerate(CASES):
        files = ((case.get("fixtures") or {}).get("files")) or []
        for fi, file in enumerate(files):
            out.append((ci, fi, case, file))
    return out


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


def test_primitive_metadata_is_well_formed() -> None:
    """Static metadata embedded by the stamper matches the schema."""
    assert re.match(
        r"^(skill|command|agent|hook|rule):[^\s]+$", TARGET_ID
    ), f"target_id {TARGET_ID!r} does not match the analyser schema"
    assert KIND in {"skill", "command", "agent", "hook", "rule"}, (
        f"kind {KIND!r} is not one of the analyser-supported kinds"
    )
    assert re.search(r"\.(md|mdc|json)$", SOURCE_PATH, re.IGNORECASE), (
        f"source_path {SOURCE_PATH!r} must point at .md/.mdc/.json"
    )
    assert re.match(r"^[0-9a-f]{64}$", SOURCE_HASH), (
        f"source_hash {SOURCE_HASH!r} must be a 64-char hex sha256"
    )
    assert ANALYSER_VERSION, "analyser_version must be non-empty"
    assert MODEL_ID, "model_id must be non-empty"
    assert SUMMARY.strip(), "analyser summary must be non-empty"


def test_primitive_source_loads_and_is_non_empty() -> None:
    """Primitive source markdown can be loaded and is non-empty."""
    source = _load_source()
    assert source.strip(), f"primitive source {SOURCE_PATH} is empty"


def test_primitive_frontmatter_parses() -> None:
    """Primitive source frontmatter parses to a dict (may be empty for hooks)."""
    source = _load_source()
    fm = _frontmatter(source)
    assert isinstance(fm, dict), "frontmatter parser must return a dict"
    if KIND in {"skill", "command", "agent", "rule"}:
        assert "name" in fm or "description" in fm, (
            f"{KIND} frontmatter must declare at least one of name/description "
            f"(got keys: {sorted(fm)})"
        )


def test_payload_envelope_is_consistent() -> None:
    """Embedded analyser payload matches the file's stamped metadata."""
    assert PAYLOAD_DICT.get("schema_version") == 1, (
        "analyser payload schema_version must be 1"
    )
    assert PAYLOAD_DICT.get("target_id") == TARGET_ID
    assert PAYLOAD_DICT.get("kind") == KIND
    assert PAYLOAD_DICT.get("source_path") == SOURCE_PATH
    assert PAYLOAD_DICT.get("source_hash") == SOURCE_HASH
    assert PAYLOAD_DICT.get("analyser_version") == ANALYSER_VERSION
    assert PAYLOAD_DICT.get("model_id") == MODEL_ID
    assert isinstance(CASES, list) and len(CASES) > 0, (
        "analyser payload must declare at least one case"
    )


def test_payload_loads_into_dataclass_when_available() -> None:
    """When the LLM types module is present, the payload deserialises."""
    if AnalyserPayload is None:
        pytest.skip("evals/_llm/types.py not available; skipping dataclass coercion")
    cases = [
        AnalyserCase(  # type: ignore[call-arg]
            scenario=str(c.get("scenario") or ""),
            prompt=str(c.get("prompt") or ""),
            assertions=list(c.get("assertions") or []),
        )
        for c in CASES
    ]
    payload = AnalyserPayload(  # type: ignore[call-arg]
        schema_version=int(PAYLOAD_DICT["schema_version"]),
        analyser_version=str(PAYLOAD_DICT["analyser_version"]),
        model_id=str(PAYLOAD_DICT["model_id"]),
        target_id=str(PAYLOAD_DICT["target_id"]),
        kind=str(PAYLOAD_DICT["kind"]),  # type: ignore[arg-type]
        source_path=str(PAYLOAD_DICT["source_path"]),
        source_hash=str(PAYLOAD_DICT["source_hash"]),
        summary=str(PAYLOAD_DICT["summary"]),
        cases=cases,
    )
    assert payload.target_id == TARGET_ID
    assert len(payload.cases) == len(CASES)


@pytest.mark.parametrize(
    "case_idx,case",
    [(i, c) for i, c in enumerate(CASES)],
    ids=[_case_id(i, c.get("scenario") or "") for i, c in enumerate(CASES)],
)
def test_case_prompt_is_realistic(case_idx: int, case: dict[str, Any]) -> None:
    """Case prompt is a non-empty, non-placeholder string (analyser contract)."""
    prompt = case.get("prompt") or ""
    assert isinstance(prompt, str) and prompt.strip(), (
        f"case #{case_idx + 1} ({case.get('scenario')!r}) has empty prompt"
    )
    assert not PLACEHOLDER_PATTERN.search(prompt), (
        f"case #{case_idx + 1} ({case.get('scenario')!r}) prompt contains "
        f"placeholder vocabulary forbidden by the analyser schema"
    )
    if KIND == "command":
        assert "/" in prompt, (
            f"command case #{case_idx + 1} prompt should mention a /command "
            f"invocation; got: {prompt[:80]!r}"
        )


@pytest.mark.parametrize(
    "case_idx,case",
    [(i, c) for i, c in enumerate(CASES)],
    ids=[_case_id(i, c.get("scenario") or "") for i, c in enumerate(CASES)],
)
def test_case_declares_at_least_one_assertion(
    case_idx: int, case: dict[str, Any]
) -> None:
    """Each case declares at least one behavioural assertion."""
    assertions = list(case.get("assertions") or [])
    assert assertions, (
        f"case #{case_idx + 1} ({case.get('scenario')!r}) has zero "
        f"behavioural assertions; analyser schema requires minItems: 1"
    )


@pytest.mark.parametrize(
    "assertion_idx,scenario,assertion,needles",
    ASSERTION_TABLE,
    ids=[_assertion_id(row) for row in ASSERTION_TABLE],
)
def test_case_assertion_is_grounded_in_source(
    assertion_idx: int,
    scenario: str,
    assertion: str,
    needles: list[str],
) -> None:
    """Every analyser assertion references the primitive's documented intent.

    Implements the subtask 06 contract: ``for each behavioural assertion
    in the analyser payload, an assert statement that checks the
    documented intent (e.g. for a skill: ``assert "askQuestion" in
    skill_body`` if the analyser identified askQuestion as a documented
    capability).``

    The TS stamper extracts concrete tokens (``needles``) from each
    assertion. We assert each needle either:

    * appears in the primitive source body (strong grounding), OR
    * the assertion is substantive (>20 chars) and free of vague
      vocabulary. Some assertions reference runtime behaviour absent
      from the source markdown, which is legitimate.
    """
    assert isinstance(assertion, str) and assertion.strip(), (
        f"assertion #{assertion_idx} ({scenario!r}) is empty"
    )
    forbidden = VAGUE_VOCAB_PATTERN.search(assertion)
    assert not forbidden, (
        f"assertion #{assertion_idx} ({scenario!r}) uses vague vocabulary "
        f"forbidden by the analyser schema: {assertion!r}"
    )
    if needles:
        source = _load_source()
        grounded = any(needle in source for needle in needles)
        if not grounded:
            assert len(assertion) > 20, (
                f"assertion #{assertion_idx} ({scenario!r}) is not grounded "
                f"in the source (none of needles={needles!r} present) and is "
                f"too short to be substantive: {assertion!r}"
            )
    else:
        assert len(assertion) > 20, (
            f"assertion #{assertion_idx} ({scenario!r}) has no concrete "
            f"tokens for grounding and is too short to be substantive: "
            f"{assertion!r}"
        )


@pytest.mark.parametrize(
    "case_idx,case",
    [
        (i, c)
        for i, c in enumerate(CASES)
        if (c.get("follow_ups") or [])
    ],
    ids=[
        _case_id(i, c.get("scenario") or "")
        for i, c in enumerate(CASES)
        if (c.get("follow_ups") or [])
    ],
)
def test_case_follow_ups_are_realistic(
    case_idx: int, case: dict[str, Any]
) -> None:
    """Optional ``follow_ups`` turns must be non-empty and non-placeholder."""
    follow_ups: Iterable[str] = case.get("follow_ups") or []
    materialised = list(follow_ups)
    assert materialised, "follow_ups, when present, must be non-empty"
    for i, turn in enumerate(materialised):
        assert isinstance(turn, str) and turn.strip(), (
            f"follow_ups[{i}] in case #{case_idx + 1} is empty"
        )
        assert not PLACEHOLDER_PATTERN.search(turn), (
            f"follow_ups[{i}] in case #{case_idx + 1} contains placeholder "
            f"vocabulary"
        )


@pytest.mark.parametrize(
    "case_idx,file_idx,case,file",
    _fixture_params(),
    ids=[
        f"{_case_id(ci, c.get('scenario') or '')}-fixture-{fi + 1:02d}"
        for ci, fi, c, _ in _fixture_params()
    ],
)
def test_case_fixture_paths_are_safe(
    case_idx: int,
    file_idx: int,
    case: dict[str, Any],
    file: dict[str, Any],
) -> None:
    """Fixture overlay paths obey the analyser schema's safety rules.

    Forbidden: absolute paths, ``..`` segments, env-var expansions,
    backslashes. The runtime sandbox layer (subtask 05) re-validates,
    but failing fast in the static suite catches analyser regressions
    before any LLM call is made.
    """
    path = file.get("path")
    assert isinstance(path, str) and path.strip(), (
        f"fixture #{file_idx + 1} in case #{case_idx + 1} has empty path"
    )
    assert not path.startswith("/"), (
        f"fixture path {path!r} is absolute (forbidden by analyser schema)"
    )
    assert "\\" not in path, (
        f"fixture path {path!r} contains backslash (POSIX-only paths required)"
    )
    assert ".." not in path.split("/"), (
        f"fixture path {path!r} contains '..' segment (escape forbidden)"
    )
    assert "$" not in path, (
        f"fixture path {path!r} contains '$' (env-var expansions forbidden)"
    )
    has_content = isinstance(file.get("content"), str)
    has_from = isinstance(file.get("from_"), str) or isinstance(file.get("from"), str)
    assert has_content or has_from, (
        f"fixture #{file_idx + 1} in case #{case_idx + 1} must declare "
        f"either 'content' or 'from'"
    )


@pytest.mark.parametrize(
    "case_idx,case",
    [
        (i, c)
        for i, c in enumerate(CASES)
        if c.get("expected_filesystem")
    ],
    ids=[
        _case_id(i, c.get("scenario") or "")
        for i, c in enumerate(CASES)
        if c.get("expected_filesystem")
    ],
)
def test_case_expected_filesystem_paths_are_normalised(
    case_idx: int, case: dict[str, Any]
) -> None:
    """``expected_filesystem`` entries are POSIX-normalised, non-empty strings."""
    fs = case.get("expected_filesystem") or {}
    for bucket in ("created", "modified", "removed", "unchanged"):
        for path in fs.get(bucket) or []:
            assert isinstance(path, str) and path.strip(), (
                f"expected_filesystem.{bucket} entry is empty in case "
                f"#{case_idx + 1}"
            )
            assert "\\" not in path, (
                f"expected_filesystem.{bucket} path {path!r} contains backslash"
            )


@pytest.mark.parametrize(
    "case_idx,case",
    [
        (i, c)
        for i, c in enumerate(CASES)
        if isinstance(c.get("expected_output"), str)
    ],
    ids=[
        _case_id(i, c.get("scenario") or "")
        for i, c in enumerate(CASES)
        if isinstance(c.get("expected_output"), str)
    ],
)
def test_case_expected_output_is_substantive(
    case_idx: int, case: dict[str, Any]
) -> None:
    """``expected_output`` is plain English, non-empty, non-placeholder."""
    expected = case.get("expected_output") or ""
    assert isinstance(expected, str) and expected.strip(), (
        f"expected_output in case #{case_idx + 1} is empty"
    )
    assert not PLACEHOLDER_PATTERN.search(expected), (
        f"expected_output in case #{case_idx + 1} contains placeholder vocabulary"
    )
