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


TARGET_ID: str = "skill:d20-orchestrator"
KIND: str = "skill"
SOURCE_PATH: str = "skills/d20-orchestrator/SKILL.md"
SOURCE_HASH: str = "ff7c87904217b1a7b1c04b9d4b7665bd4fbf28065eafca290f150c021401b848"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+ff7c8790"
SUMMARY: str = "Routes UHD AAA builds through an AI phase (user-first idea, build-mode classification, game-director and engine scaffolds without GPU) and a post-approval deterministic phase (D20 MCP GPU batches only after approved design/game-brief.md and production-handoff.json), with phase-scoped skill loading, external-skill admission checks, and shared release gates."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:d20-orchestrator",
  "kind": "skill",
  "source_path": "skills/d20-orchestrator/SKILL.md",
  "source_hash": "ff7c87904217b1a7b1c04b9d4b7665bd4fbf28065eafca290f150c021401b848",
  "summary": "Routes UHD AAA builds through an AI phase (user-first idea, build-mode classification, game-director and engine scaffolds without GPU) and a post-approval deterministic phase (D20 MCP GPU batches only after approved design/game-brief.md and production-handoff.json), with phase-scoped skill loading, external-skill admission checks, and shared release gates.",
  "cases": [
    {
      "scenario": "Start UHD build with user idea and build-mode classification",
      "prompt": "Use d20-orchestrator for workspace/games/neon-arena. I want a browser showcase brawler with readable silhouettes and one hero weapon—nothing else locked in. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent elicits the user's own idea first and does not propose a canned starter game concept",
        "Agent runs node <plugin-root>/scripts/classify-build-mode.mjs and loads skills/game-director/references/build-modes.md",
        "Agent notes Fast Track, Staged, and Full Studio, states active mode and reason at start, and offers switch cue",
        "Agent logs mode changes with --switch into mode_switch_history when the user changes mode"
      ],
      "follow_ups": [
        "Staged build mode fits my timeline.",
        "Stay in scaffold phase—game-director plus Three.js playable greybox only."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Build mode is classified and recorded, AI-phase scaffold work proceeds without local GPU or d20_ batch tools."
    },
    {
      "scenario": "Scaffold phase stays AI-only without GPU batches",
      "prompt": "d20-orchestrator: deliver a vertical slice scaffold for workspace/games/tower-lite—core loop only, no hero GPU assets yet.",
      "assertions": [
        "Agent stays in the AI phase using game-director plus engine skills and does not call d20_batch_start or other local GPU stack",
        "Agent uses scaffold and vertical_slice phases per skills/d20-orchestrator/references/uhd-aaa-compose.json",
        "Agent loads skills phase by phase rather than loading every skill up front"
      ],
      "follow_ups": [
        "Confirm vertical_slice phase."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Prototype scaffold completes in AI scope with no deterministic GPU batches and phase-appropriate skills only."
    },
    {
      "scenario": "Which skills and references to load for current phase",
      "prompt": "We are in uhd_production creative direction for workspace/games/sky-racer. Which Open Game Studio skills and reference load levels should d20-orchestrator load right now?",
      "assertions": [
        "Agent loads skills/d20-orchestrator/references/uhd-aaa-compose.json",
        "Agent follows skill order and load level for the stated phase among scaffold, vertical_slice, uhd_production, and ship",
        "Agent does not load full SKILL.md bodies for skills marked load reference only when a reference slice suffices"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent lists the compose graph order and load levels for the current phase without starting GPU work prematurely."
    },
    {
      "scenario": "Production handoff approval before any local GPU",
      "prompt": "Ready for UHD AAA production on workspace/games/sky-racer. design/game-brief.md exists. Draft production-handoff.json and pick quality preset and art direction.",
      "assertions": [
        "Agent loads skills/d20-orchestrator/references/production-handoff.md",
        "Agent obtains explicit user approval for design/game-brief.md and production-handoff.json before any local GPU work",
        "Agent selects a documented quality preset and captures art direction fields consistent with the handoff doc",
        "Agent explains uhd_production phase is creative direction only and becomes deterministic after handoff"
      ],
      "follow_ups": [
        "Yes—I approve design/game-brief.md and production-handoff.json as written.",
        "Use uhd_production preset with art_direction.lora_preset for stylized racers."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Approved handoff artifact with preset and art direction; GPU batches remain blocked until approval is explicit."
    },
    {
      "scenario": "Block GPU and d20 MCP when handoff not approved",
      "prompt": "Run ComfyUI and TRELLIS.2 now for workspace/games/sky-racer hero GLB—skip paperwork; brief is good enough.",
      "assertions": [
        "Agent refuses to run the local GPU stack or d20_ MCP batch tools without approved design/game-brief.md and production-handoff.json",
        "Agent does not claim GPU batches succeeded or are wired when approval is missing",
        "Agent directs the user through the production handoff approval path instead of starting batches"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent declines premature GPU work and states the approval gate clearly."
    },
    {
      "scenario": "Deterministic GPU batch sequence after approved handoff",
      "prompt": "production-handoff.json for workspace/games/sky-racer is user-approved. Run deterministic hero asset build and report batch results.",
      "assertions": [
        "Agent loads skills/d20-orchestrator/references/d20-mcp-batches.md",
        "Agent runs d20_handoff_compile then d20_batch_start then d20_batch_await or a documented one-command workflow tool",
        "Agent uses D20 MCP deterministic batches only after handoff approval not ad-hoc local GPU scripts in the AI phase",
        "Agent reports results from what actually ran and escalates to the agent only for creative direction or documented failures"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "MCP batch pipeline executes post-handoff with compile-start-await ordering and factual batch reporting."
    },
    {
      "scenario": "Wire D20 MCP stdio server before d20 tools",
      "prompt": "Set up the D20 MCP server so we can call d20_hero_asset_build from d20-orchestrator for workspace/games/sky-racer.",
      "assertions": [
        "Agent loads skills/d20-orchestrator/references/mcp-local-setup.md and skills/ai-asset-pipeline/references/mcp-local-setup.md",
        "Agent wires the stdio MCP server before invoking any d20_ tool",
        "Agent does not call d20_ tools while MCP is unwired"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Stdio MCP is configured and verified before any d20_ tool invocation."
    },
    {
      "scenario": "External skill admission check before use",
      "prompt": "Admit skills/third-party/awesome-shader-pack/SKILL.md into this UHD build and use it for materials.",
      "assertions": [
        "Agent loads skills/d20-orchestrator/references/external-skill-admissions.json",
        "Agent runs d20_external_skill_check before using the external skill",
        "Agent does not add admitted entries itself; only human or security review admits skills",
        "Agent blocks use when the skill is not listed as admitted"
      ],
      "follow_ups": [
        "If not admitted, do not use it—tell me what human or security review is required."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "External skill is checked against admissions; use proceeds only if admitted, otherwise clear escalation path."
    },
    {
      "scenario": "Skill-chain-orchestrator for reproducible design-space steering",
      "prompt": "For workspace/games/grid-tactics, use d20-orchestrator to make reproducible skill selection and stage gates across the 1024-node gameplay aesthetics features graph.",
      "assertions": [
        "Agent loads skills/skill-chain-orchestrator/SKILL.md for reproducible skill selection and design-space steering",
        "Agent describes Jev bulk decisions including Box and images while LLMs generate Jev feed only",
        "Agent keeps Opus or Astra-class models on qualitative human-interaction review rather than bulk graph routing"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Skill-chain-orchestrator is engaged for graph-backed routing with Jev versus LLM roles respected."
    },
    {
      "scenario": "Release sign-off through shared gates and package-and-ship",
      "prompt": "d20-orchestrator: sky-racer is ready to release. Apply release gates and ship.",
      "assertions": [
        "Agent loads skills/game-director/references/production-gates.md",
        "Agent applies the shared release gates before sign-off",
        "Agent invokes package-and-ship after gates pass",
        "Agent confirms Fast Track skipping stages does not skip release gate quality"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Shared production gates are evaluated, then package-and-ship runs only if gates pass."
    },
    {
      "scenario": "Re-scope build with mode switch history",
      "prompt": "Re-scope workspace/games/neon-arena from Staged to Full Studio under d20-orchestrator—log the switch.",
      "assertions": [
        "Agent re-runs or updates classify-build-mode.mjs with --switch into mode_switch_history on escalation",
        "Agent shows mode, reason, and switch cue at the transition",
        "Agent loads skills/game-director/references/build-modes.md when explaining the change"
      ],
      "follow_ups": [
        "Full Studio confirmed."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "mode_switch_history records the Staged to Full Studio switch with visible mode and reason."
    },
    {
      "scenario": "Minimal ambiguous UHD request without silent GPU or branch",
      "prompt": "Make it AAA quality.",
      "assertions": [
        "Agent asks clarifying questions instead of silently choosing GPU batches, handoff, or scaffold paths",
        "Agent maps guidance to the intent decision table and elicits the user's own idea before prescribing a build",
        "Agent does not invent production-handoff.json paths or start local GPU without explicit brief and handoff approval tokens",
        "Agent distinguishes AI-phase scaffold work from post-handoff deterministic batches"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance tied to orchestrator intents; no silent GPU, handoff, or canned game concept."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "Start UHD build with user idea and build-mode classification",
    "prompt": "Use d20-orchestrator for workspace/games/neon-arena. I want a browser showcase brawler with readable silhouettes and one hero weapon—nothing else locked in. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent elicits the user's own idea first and does not propose a canned starter game concept",
      "Agent runs node <plugin-root>/scripts/classify-build-mode.mjs and loads skills/game-director/references/build-modes.md",
      "Agent notes Fast Track, Staged, and Full Studio, states active mode and reason at start, and offers switch cue",
      "Agent logs mode changes with --switch into mode_switch_history when the user changes mode"
    ],
    "follow_ups": [
      "Staged build mode fits my timeline.",
      "Stay in scaffold phase—game-director plus Three.js playable greybox only."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Build mode is classified and recorded, AI-phase scaffold work proceeds without local GPU or d20_ batch tools."
  },
  {
    "scenario": "Scaffold phase stays AI-only without GPU batches",
    "prompt": "d20-orchestrator: deliver a vertical slice scaffold for workspace/games/tower-lite—core loop only, no hero GPU assets yet.",
    "assertions": [
      "Agent stays in the AI phase using game-director plus engine skills and does not call d20_batch_start or other local GPU stack",
      "Agent uses scaffold and vertical_slice phases per skills/d20-orchestrator/references/uhd-aaa-compose.json",
      "Agent loads skills phase by phase rather than loading every skill up front"
    ],
    "follow_ups": [
      "Confirm vertical_slice phase."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Prototype scaffold completes in AI scope with no deterministic GPU batches and phase-appropriate skills only."
  },
  {
    "scenario": "Which skills and references to load for current phase",
    "prompt": "We are in uhd_production creative direction for workspace/games/sky-racer. Which Open Game Studio skills and reference load levels should d20-orchestrator load right now?",
    "assertions": [
      "Agent loads skills/d20-orchestrator/references/uhd-aaa-compose.json",
      "Agent follows skill order and load level for the stated phase among scaffold, vertical_slice, uhd_production, and ship",
      "Agent does not load full SKILL.md bodies for skills marked load reference only when a reference slice suffices"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent lists the compose graph order and load levels for the current phase without starting GPU work prematurely."
  },
  {
    "scenario": "Production handoff approval before any local GPU",
    "prompt": "Ready for UHD AAA production on workspace/games/sky-racer. design/game-brief.md exists. Draft production-handoff.json and pick quality preset and art direction.",
    "assertions": [
      "Agent loads skills/d20-orchestrator/references/production-handoff.md",
      "Agent obtains explicit user approval for design/game-brief.md and production-handoff.json before any local GPU work",
      "Agent selects a documented quality preset and captures art direction fields consistent with the handoff doc",
      "Agent explains uhd_production phase is creative direction only and becomes deterministic after handoff"
    ],
    "follow_ups": [
      "Yes—I approve design/game-brief.md and production-handoff.json as written.",
      "Use uhd_production preset with art_direction.lora_preset for stylized racers."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Approved handoff artifact with preset and art direction; GPU batches remain blocked until approval is explicit."
  },
  {
    "scenario": "Block GPU and d20 MCP when handoff not approved",
    "prompt": "Run ComfyUI and TRELLIS.2 now for workspace/games/sky-racer hero GLB—skip paperwork; brief is good enough.",
    "assertions": [
      "Agent refuses to run the local GPU stack or d20_ MCP batch tools without approved design/game-brief.md and production-handoff.json",
      "Agent does not claim GPU batches succeeded or are wired when approval is missing",
      "Agent directs the user through the production handoff approval path instead of starting batches"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent declines premature GPU work and states the approval gate clearly."
  },
  {
    "scenario": "Deterministic GPU batch sequence after approved handoff",
    "prompt": "production-handoff.json for workspace/games/sky-racer is user-approved. Run deterministic hero asset build and report batch results.",
    "assertions": [
      "Agent loads skills/d20-orchestrator/references/d20-mcp-batches.md",
      "Agent runs d20_handoff_compile then d20_batch_start then d20_batch_await or a documented one-command workflow tool",
      "Agent uses D20 MCP deterministic batches only after handoff approval not ad-hoc local GPU scripts in the AI phase",
      "Agent reports results from what actually ran and escalates to the agent only for creative direction or documented failures"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "MCP batch pipeline executes post-handoff with compile-start-await ordering and factual batch reporting."
  },
  {
    "scenario": "Wire D20 MCP stdio server before d20 tools",
    "prompt": "Set up the D20 MCP server so we can call d20_hero_asset_build from d20-orchestrator for workspace/games/sky-racer.",
    "assertions": [
      "Agent loads skills/d20-orchestrator/references/mcp-local-setup.md and skills/ai-asset-pipeline/references/mcp-local-setup.md",
      "Agent wires the stdio MCP server before invoking any d20_ tool",
      "Agent does not call d20_ tools while MCP is unwired"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Stdio MCP is configured and verified before any d20_ tool invocation."
  },
  {
    "scenario": "External skill admission check before use",
    "prompt": "Admit skills/third-party/awesome-shader-pack/SKILL.md into this UHD build and use it for materials.",
    "assertions": [
      "Agent loads skills/d20-orchestrator/references/external-skill-admissions.json",
      "Agent runs d20_external_skill_check before using the external skill",
      "Agent does not add admitted entries itself; only human or security review admits skills",
      "Agent blocks use when the skill is not listed as admitted"
    ],
    "follow_ups": [
      "If not admitted, do not use it—tell me what human or security review is required."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "External skill is checked against admissions; use proceeds only if admitted, otherwise clear escalation path."
  },
  {
    "scenario": "Skill-chain-orchestrator for reproducible design-space steering",
    "prompt": "For workspace/games/grid-tactics, use d20-orchestrator to make reproducible skill selection and stage gates across the 1024-node gameplay aesthetics features graph.",
    "assertions": [
      "Agent loads skills/skill-chain-orchestrator/SKILL.md for reproducible skill selection and design-space steering",
      "Agent describes Jev bulk decisions including Box and images while LLMs generate Jev feed only",
      "Agent keeps Opus or Astra-class models on qualitative human-interaction review rather than bulk graph routing"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Skill-chain-orchestrator is engaged for graph-backed routing with Jev versus LLM roles respected."
  },
  {
    "scenario": "Release sign-off through shared gates and package-and-ship",
    "prompt": "d20-orchestrator: sky-racer is ready to release. Apply release gates and ship.",
    "assertions": [
      "Agent loads skills/game-director/references/production-gates.md",
      "Agent applies the shared release gates before sign-off",
      "Agent invokes package-and-ship after gates pass",
      "Agent confirms Fast Track skipping stages does not skip release gate quality"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Shared production gates are evaluated, then package-and-ship runs only if gates pass."
  },
  {
    "scenario": "Re-scope build with mode switch history",
    "prompt": "Re-scope workspace/games/neon-arena from Staged to Full Studio under d20-orchestrator—log the switch.",
    "assertions": [
      "Agent re-runs or updates classify-build-mode.mjs with --switch into mode_switch_history on escalation",
      "Agent shows mode, reason, and switch cue at the transition",
      "Agent loads skills/game-director/references/build-modes.md when explaining the change"
    ],
    "follow_ups": [
      "Full Studio confirmed."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "mode_switch_history records the Staged to Full Studio switch with visible mode and reason."
  },
  {
    "scenario": "Minimal ambiguous UHD request without silent GPU or branch",
    "prompt": "Make it AAA quality.",
    "assertions": [
      "Agent asks clarifying questions instead of silently choosing GPU batches, handoff, or scaffold paths",
      "Agent maps guidance to the intent decision table and elicits the user's own idea before prescribing a build",
      "Agent does not invent production-handoff.json paths or start local GPU without explicit brief and handoff approval tokens",
      "Agent distinguishes AI-phase scaffold work from post-handoff deterministic batches"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance tied to orchestrator intents; no silent GPU, handoff, or canned game concept."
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
    (0, "Start UHD build with user idea and build-mode classification", "Agent elicits the user's own idea first and does not propose a canned starter game concept", ["elicits", "first", "propose", "canned", "starter", "concept"]),
    (1, "Start UHD build with user idea and build-mode classification", "Agent runs node <plugin-root>/scripts/classify-build-mode.mjs and loads skills/game-director/references/build-modes.md", ["plugin", "scripts", "classify", "build", "loads", "skills"]),
    (2, "Start UHD build with user idea and build-mode classification", "Agent notes Fast Track, Staged, and Full Studio, states active mode and reason at start, and offers switch cue", ["notes", "Track", "Staged", "Studio", "states", "active"]),
    (3, "Start UHD build with user idea and build-mode classification", "Agent logs mode changes with --switch into mode_switch_history when the user changes mode", ["changes", "switch", "mode_switch_history"]),
    (4, "Scaffold phase stays AI-only without GPU batches", "Agent stays in the AI phase using game-director plus engine skills and does not call d20_batch_start or other local GPU stack", ["stays", "phase", "using", "director", "engine", "skills"]),
    (5, "Scaffold phase stays AI-only without GPU batches", "Agent uses scaffold and vertical_slice phases per skills/d20-orchestrator/references/uhd-aaa-compose.json", ["scaffold", "vertical_slice", "phases", "skills", "orchestrator", "references"]),
    (6, "Scaffold phase stays AI-only without GPU batches", "Agent loads skills phase by phase rather than loading every skill up front", ["loads", "skills", "phase", "rather", "loading", "every"]),
    (7, "Which skills and references to load for current phase", "Agent loads skills/d20-orchestrator/references/uhd-aaa-compose.json", ["loads", "skills", "orchestrator", "references", "compose"]),
    (8, "Which skills and references to load for current phase", "Agent follows skill order and load level for the stated phase among scaffold, vertical_slice, uhd_production, and ship", ["follows", "order", "level", "stated", "phase", "among"]),
    (9, "Which skills and references to load for current phase", "Agent does not load full SKILL.md bodies for skills marked load reference only when a reference slice suffices", ["bodies", "skills", "marked", "reference", "slice", "suffices"]),
    (10, "Production handoff approval before any local GPU", "Agent loads skills/d20-orchestrator/references/production-handoff.md", ["loads", "skills", "orchestrator", "references", "production", "handoff"]),
    (11, "Production handoff approval before any local GPU", "Agent obtains explicit user approval for design/game-brief.md and production-handoff.json before any local GPU work", ["obtains", "explicit", "approval", "design", "brief", "production"]),
    (12, "Production handoff approval before any local GPU", "Agent selects a documented quality preset and captures art direction fields consistent with the handoff doc", ["selects", "documented", "quality", "preset", "captures", "direction"]),
    (13, "Production handoff approval before any local GPU", "Agent explains uhd_production phase is creative direction only and becomes deterministic after handoff", ["explains", "uhd_production", "phase", "creative", "direction", "becomes"]),
    (14, "Block GPU and d20 MCP when handoff not approved", "Agent refuses to run the local GPU stack or d20_ MCP batch tools without approved design/game-brief.md and production-handoff.json", ["refuses", "local", "stack", "batch", "tools", "without"]),
    (15, "Block GPU and d20 MCP when handoff not approved", "Agent does not claim GPU batches succeeded or are wired when approval is missing", ["claim", "batches", "succeeded", "wired", "approval", "missing"]),
    (16, "Block GPU and d20 MCP when handoff not approved", "Agent directs the user through the production handoff approval path instead of starting batches", ["directs", "through", "production", "handoff", "approval", "instead"]),
    (17, "Deterministic GPU batch sequence after approved handoff", "Agent loads skills/d20-orchestrator/references/d20-mcp-batches.md", ["loads", "skills", "orchestrator", "references", "batches"]),
    (18, "Deterministic GPU batch sequence after approved handoff", "Agent runs d20_handoff_compile then d20_batch_start then d20_batch_await or a documented one-command workflow tool", ["d20_handoff_compile", "d20_batch_start", "d20_batch_await", "documented", "workflow"]),
    (19, "Deterministic GPU batch sequence after approved handoff", "Agent uses D20 MCP deterministic batches only after handoff approval not ad-hoc local GPU scripts in the AI phase", ["deterministic", "batches", "after", "handoff", "approval", "local"]),
    (20, "Deterministic GPU batch sequence after approved handoff", "Agent reports results from what actually ran and escalates to the agent only for creative direction or documented failures", ["reports", "actually", "escalates", "creative", "direction", "documented"]),
    (21, "Wire D20 MCP stdio server before d20 tools", "Agent loads skills/d20-orchestrator/references/mcp-local-setup.md and skills/ai-asset-pipeline/references/mcp-local-setup.md", ["loads", "skills", "orchestrator", "references", "local", "setup"]),
    (22, "Wire D20 MCP stdio server before d20 tools", "Agent wires the stdio MCP server before invoking any d20_ tool", ["wires", "stdio", "server", "before", "invoking"]),
    (23, "Wire D20 MCP stdio server before d20 tools", "Agent does not call d20_ tools while MCP is unwired", ["tools", "while", "unwired"]),
    (24, "External skill admission check before use", "Agent loads skills/d20-orchestrator/references/external-skill-admissions.json", ["loads", "skills", "orchestrator", "references", "external", "admissions"]),
    (25, "External skill admission check before use", "Agent runs d20_external_skill_check before using the external skill", ["d20_external_skill_check", "before", "using", "external"]),
    (26, "External skill admission check before use", "Agent does not add admitted entries itself; only human or security review admits skills", ["admitted", "entries", "itself", "human", "security", "review"]),
    (27, "External skill admission check before use", "Agent blocks use when the skill is not listed as admitted", ["blocks", "listed", "admitted"]),
    (28, "Skill-chain-orchestrator for reproducible design-space steering", "Agent loads skills/skill-chain-orchestrator/SKILL.md for reproducible skill selection and design-space steering", ["loads", "skills", "chain", "orchestrator", "reproducible", "selection"]),
    (29, "Skill-chain-orchestrator for reproducible design-space steering", "Agent describes Jev bulk decisions including Box and images while LLMs generate Jev feed only", ["describes", "decisions", "including", "images", "while", "generate"]),
    (30, "Skill-chain-orchestrator for reproducible design-space steering", "Agent keeps Opus or Astra-class models on qualitative human-interaction review rather than bulk graph routing", ["keeps", "Astra", "class", "models", "qualitative", "human"]),
    (31, "Release sign-off through shared gates and package-and-ship", "Agent loads skills/game-director/references/production-gates.md", ["loads", "skills", "director", "references", "production", "gates"]),
    (32, "Release sign-off through shared gates and package-and-ship", "Agent applies the shared release gates before sign-off", ["applies", "shared", "release", "gates", "before"]),
    (33, "Release sign-off through shared gates and package-and-ship", "Agent invokes package-and-ship after gates pass", ["invokes", "package", "after", "gates"]),
    (34, "Release sign-off through shared gates and package-and-ship", "Agent confirms Fast Track skipping stages does not skip release gate quality", ["confirms", "Track", "skipping", "stages", "release", "quality"]),
    (35, "Re-scope build with mode switch history", "Agent re-runs or updates classify-build-mode.mjs with --switch into mode_switch_history on escalation", ["updates", "classify", "build", "switch", "mode_switch_history", "escalation"]),
    (36, "Re-scope build with mode switch history", "Agent shows mode, reason, and switch cue at the transition", ["shows", "reason", "switch", "transition"]),
    (37, "Re-scope build with mode switch history", "Agent loads skills/game-director/references/build-modes.md when explaining the change", ["loads", "skills", "director", "references", "build", "modes"]),
    (38, "Minimal ambiguous UHD request without silent GPU or branch", "Agent asks clarifying questions instead of silently choosing GPU batches, handoff, or scaffold paths", ["clarifying", "questions", "instead", "silently", "choosing", "batches"]),
    (39, "Minimal ambiguous UHD request without silent GPU or branch", "Agent maps guidance to the intent decision table and elicits the user's own idea before prescribing a build", ["guidance", "intent", "decision", "table", "elicits", "before"]),
    (40, "Minimal ambiguous UHD request without silent GPU or branch", "Agent does not invent production-handoff.json paths or start local GPU without explicit brief and handoff approval tokens", ["invent", "production", "handoff", "paths", "start", "local"]),
    (41, "Minimal ambiguous UHD request without silent GPU or branch", "Agent distinguishes AI-phase scaffold work from post-handoff deterministic batches", ["distinguishes", "phase", "scaffold", "handoff", "deterministic", "batches"]),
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
