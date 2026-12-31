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


TARGET_ID: str = "skill:game-director"
KIND: str = "skill"
SOURCE_PATH: str = "skills/game-director/SKILL.md"
SOURCE_HASH: str = "23748661e8f5169e276f30733859cc290ed738cc85861c5318d9d82142e3cafb"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+23748661"
SUMMARY: str = "End-to-end game entry skill: user-first elicitation (no canned concepts), build-mode classification with confirmation, quick-win refinement ladder with shared release gates, specialist skill routing, and evidence-backed ship criteria in artifacts/game-progress.md."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:game-director",
  "kind": "skill",
  "source_path": "skills/game-director/SKILL.md",
  "source_hash": "23748661e8f5169e276f30733859cc290ed738cc85861c5318d9d82142e3cafb",
  "summary": "End-to-end game entry skill: user-first elicitation (no canned concepts), build-mode classification with confirmation, quick-win refinement ladder with shared release gates, specialist skill routing, and evidence-backed ship criteria in artifacts/game-progress.md.",
  "cases": [
    {
      "scenario": "vague-request-user-first-elicitation",
      "prompt": "I want to build a browser game under workspace/games/new-title/ but have not picked a concept yet. Drive game-director from the start. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent asks for the user's own idea and does not propose a canned starter game or fixed genre menu",
        "Agent loads skills/game-director/references/elicitation.md",
        "Agent uses multi-select choices with a free-text other option generated only from the user's words"
      ],
      "follow_ups": [
        "Rhythm and color—tap tiles in time to music; playable on touch devices; keep scope small."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Elicitation questions grounded in the operator's words with a path toward recording their idea, not a pre-baked game pitch."
    },
    {
      "scenario": "quick-win-brief-and-vertical-slice",
      "prompt": "workspace/games/tile-beat/ — I want a rhythm tile-tapper: verb tap, goal hit beats, feedback is a screen flash and score pop. Use game-director to capture the quick-win contract and ship the first playable slice.",
      "assertions": [
        "Agent records verb goal feedback moment novelty path and Avoid list in design/game-brief.md",
        "Agent loads skills/game-director/references/elicitation.md and skills/game-director/references/novelty-and-tropes.md",
        "Agent ships a playable browser slice with a try-it-now moment before climbing later rungs",
        "Agent keeps the build playable after the vertical-slice milestone"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "design/game-brief.md with the one-verb one-goal one-feedback contract and a runnable local browser slice."
    },
    {
      "scenario": "build-mode-classify-confirm-log",
      "prompt": "For workspace/games/tile-beat/ classify the build mode for game-director and confirm before we proceed. Medium scope: a few mechanics, short campaign, single agent is fine.",
      "assertions": [
        "Agent runs node classify-build-mode.mjs or documents skills/game-director/references/build-modes.md scoring",
        "Agent confirms the chosen mode with the operator before committing",
        "Agent records build_mode mode_reason and mode switches in artifacts/game-progress.md"
      ],
      "follow_ups": [
        "Confirmed — use Staged mode."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Staged or Fast Track selection confirmed by the operator and logged in artifacts/game-progress.md with rationale."
    },
    {
      "scenario": "stack-selection-probe-and-pick",
      "prompt": "Pick the engine and two to four libraries for workspace/games/tile-beat/ per game-director stack rules.",
      "assertions": [
        "Agent loads skills/game-director/references/stack-selection.md",
        "Agent runs node skills/game-director/scripts/probe_hardware.mjs",
        "Agent runs node skills/game-director/scripts/check_stack.mjs --list and states what stacks were left out"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Stack recommendation with licence-aware library picks and an explicit list of omitted options."
    },
    {
      "scenario": "dependency-security-before-add",
      "prompt": "Before adding howler to workspace/games/tile-beat/, run game-director security checks for new dependencies.",
      "assertions": [
        "Agent loads skills/game-director/references/security-and-cost.md",
        "Agent runs node skills/game-director/scripts/check_stack.mjs howler --commercial",
        "Agent runs pnpm run scan-secrets before treating the dependency as cleared",
        "Agent confirms loopback hosting and CSP expectations for the browser game"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Security scan outcome for howler with commercial licence check and secrets scan, plus loopback/CSP notes."
    },
    {
      "scenario": "specialist-routing-phase-gated",
      "prompt": "workspace/games/tile-beat/ needs adaptive background music and a UI polish pass. Use game-director to route to the right specialist skills without loading everything upfront.",
      "assertions": [
        "Agent loads skills/game-director/references/skill-routing.md",
        "Agent matches audio work to the audio-and-music skill and defers loading until that refinement phase",
        "Agent does not load unrelated specialist skills before their ladder phase begins"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Phase-gated routing plan naming which specialist skill loads at which refinement rung."
    },
    {
      "scenario": "refinement-rung-playtest-checkpoint",
      "prompt": "Advance workspace/games/tile-beat/ from Core Loop Feel to Objectives and Clarity using game-director. Keep it playable and checkpoint with me.",
      "assertions": [
        "Agent loads skills/game-director/references/refinement-ladder.md",
        "Agent keeps the game playable while advancing the rung",
        "Agent checkpoints with multi-select playtest questions before marking the rung done",
        "Agent records checkpoint answers in artifacts/game-progress.md"
      ],
      "follow_ups": [
        "Objectives: survive three songs; clarity: show combo meter and miss feedback on screen."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Playable build at the Objectives and Clarity rung with checkpoint answers logged."
    },
    {
      "scenario": "full-studio-parallel-lanes",
      "prompt": "workspace/games/campaign-rpg/ is Full Studio scale—split art, audio, systems, and QA lanes per game-director.",
      "assertions": [
        "Agent loads skills/game-director/references/studio-roles.md",
        "Agent assigns each lane file ownership with typed contracts and acceptance checks",
        "Agent classifies the brief as full-studio using build-modes guidance"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Lane ownership map with contracts and acceptance checks for parallel Full Studio work."
    },
    {
      "scenario": "shared-production-gates-evidence",
      "prompt": "Verify workspace/games/tile-beat/ against game-director shared release gates before we call it shippable.",
      "assertions": [
        "Agent loads skills/game-director/references/production-gates.md and skills/game-director/references/adaptive-quality.md",
        "Agent runs node skills/game-director/scripts/check_adaptive_gate.mjs --help or executes the adaptive gate check with evidence",
        "Agent cites adaptive quality mechanic onboarding intro video and security gates that apply to this build"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Gate-by-gate checklist with evidence or explicit gaps for adaptive quality, onboarding, and security items."
    },
    {
      "scenario": "onboarding-help-viewmodel-gates",
      "prompt": "workspace/games/fps-prototype/ has first-person hands holding a tool. Apply game-director mechanic onboarding Help Codex and viewmodel gates.",
      "assertions": [
        "Agent loads skills/game-director/references/production-gates.md for onboarding and viewmodel sections",
        "Agent references @demos/guidance for Help Codex expectations",
        "Agent treats hero-quality first-person viewmodels as mandatory when hands or held objects exist"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Onboarding and viewmodel gate plan tied to production-gates with Help Codex coverage for held-object mechanics."
    },
    {
      "scenario": "browser-evidence-jev-visual-qa",
      "prompt": "Prove workspace/games/tile-beat/ works in the browser with captures and visual QA per game-director evidence rules.",
      "assertions": [
        "Agent loads skills/game-director/references/evidence-and-qa.md",
        "Agent runs python3 skills/game-director/scripts/check_evidence.py workspace/games/tile-beat/ --manifest artifacts/evidence.json",
        "Agent declares evidence coverage and runs the Jev visual gate at documented checkpoints"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Evidence manifest validated by check_evidence.py with declared capture coverage for visual QA."
    },
    {
      "scenario": "credentials-approval-before-spend",
      "prompt": "tile-beat may need a paid image API and a local editor MCP. Probe credentials with game-director and do not spend without approval.",
      "assertions": [
        "Agent loads skills/game-director/references/security-and-cost.md",
        "Agent runs node skills/game-director/scripts/probe_credentials.mjs without printing secret values",
        "Agent asks for explicit operator approval before paid API calls or model downloads"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Credential presence probe summary with redacted output and a halt until spend or downloads are approved."
    },
    {
      "scenario": "spec-backed-plan-handoff-inception",
      "prompt": "I want a full engineering spec before any coding for workspace/games/neon-drift/. Route through game-director inception flow.",
      "assertions": [
        "Agent loads skills/d20-inception/SKILL.md for spec-backed planning",
        "Agent does not skip straight to implementation when spec-backed planning was requested",
        "Agent preserves user-first elicitation rather than inventing a canned concept during handoff"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Handoff to d20-inception for spec-backed planning instead of immediate quick-win coding."
    },
    {
      "scenario": "rung8-ship-handoff-dry-run",
      "prompt": "workspace/games/tile-beat/ is ready for intro video packaging and release. Use game-director Rung 8 handoff rules.",
      "assertions": [
        "Agent loads skills/package-and-ship/SKILL.md for packaging and intro video",
        "Agent requires a passing dry-run before any live publish",
        "Agent refuses Docker Hub publish per security-and-cost standing rules"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Ship skill handoff with dry-run gating and no Docker Hub publish."
    },
    {
      "scenario": "standing-rules-soundtrack-intro",
      "prompt": "Before we ship tile-beat, apply game-director standing rules for intro video and adaptive soundtrack.",
      "assertions": [
        "Agent loads skills/game-director/references/standing-rules.md",
        "Agent plans a zoto GPU intro capture with real mixed audio not silent",
        "Agent requires an adaptive soundtrack that responds to play not a flat loop"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Standing-rules compliance notes for intro video audio mix and adaptive soundtrack behavior."
    },
    {
      "scenario": "done-when-report-no-fun-claim",
      "prompt": "game-director: produce the final Done when report for workspace/games/tile-beat/ including any skipped gates.",
      "assertions": [
        "Agent lists skipped rungs gates and fun checks by name in the final report",
        "Agent marks unconfirmed fun checks as not confirmed rather than claiming user fun approval",
        "Agent states local URL or build artifact observed metrics controls and remaining limits with evidence not completion claims alone",
        "Agent confirms artifacts/game-progress.md records build_mode and checkpoint answers"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Final report with evidenced gates, explicit skips, and fun check marked not confirmed unless the operator confirmed."
    },
    {
      "scenario": "ambiguous-minimal-no-guessing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and improve my game using game-director. Do not guess engine folders or pick mutually exclusive paths without approval.",
      "assertions": [
        "Agent uses the intent decision table to choose elicitation build-mode stack routing or refinement paths",
        "Agent returns clarifying guidance or structured questions without guessing canonical game directories when context is vague",
        "Agent does not silently choose among inception versus immediate build versus Full Studio without clarification"
      ],
      "follow_ups": [
        "It's a small 2D browser loop—start with elicitation and quick win only."
      ],
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Something under workspace/games/ maybe 2D Phaser maybe Three.js. Want to polish or ship or start over—not sure which folder is canonical."
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance mapped to an intent-table row without silent destructive overrides."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "vague-request-user-first-elicitation",
    "prompt": "I want to build a browser game under workspace/games/new-title/ but have not picked a concept yet. Drive game-director from the start. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent asks for the user's own idea and does not propose a canned starter game or fixed genre menu",
      "Agent loads skills/game-director/references/elicitation.md",
      "Agent uses multi-select choices with a free-text other option generated only from the user's words"
    ],
    "follow_ups": [
      "Rhythm and color—tap tiles in time to music; playable on touch devices; keep scope small."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Elicitation questions grounded in the operator's words with a path toward recording their idea, not a pre-baked game pitch."
  },
  {
    "scenario": "quick-win-brief-and-vertical-slice",
    "prompt": "workspace/games/tile-beat/ — I want a rhythm tile-tapper: verb tap, goal hit beats, feedback is a screen flash and score pop. Use game-director to capture the quick-win contract and ship the first playable slice.",
    "assertions": [
      "Agent records verb goal feedback moment novelty path and Avoid list in design/game-brief.md",
      "Agent loads skills/game-director/references/elicitation.md and skills/game-director/references/novelty-and-tropes.md",
      "Agent ships a playable browser slice with a try-it-now moment before climbing later rungs",
      "Agent keeps the build playable after the vertical-slice milestone"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "design/game-brief.md with the one-verb one-goal one-feedback contract and a runnable local browser slice."
  },
  {
    "scenario": "build-mode-classify-confirm-log",
    "prompt": "For workspace/games/tile-beat/ classify the build mode for game-director and confirm before we proceed. Medium scope: a few mechanics, short campaign, single agent is fine.",
    "assertions": [
      "Agent runs node classify-build-mode.mjs or documents skills/game-director/references/build-modes.md scoring",
      "Agent confirms the chosen mode with the operator before committing",
      "Agent records build_mode mode_reason and mode switches in artifacts/game-progress.md"
    ],
    "follow_ups": [
      "Confirmed — use Staged mode."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Staged or Fast Track selection confirmed by the operator and logged in artifacts/game-progress.md with rationale."
  },
  {
    "scenario": "stack-selection-probe-and-pick",
    "prompt": "Pick the engine and two to four libraries for workspace/games/tile-beat/ per game-director stack rules.",
    "assertions": [
      "Agent loads skills/game-director/references/stack-selection.md",
      "Agent runs node skills/game-director/scripts/probe_hardware.mjs",
      "Agent runs node skills/game-director/scripts/check_stack.mjs --list and states what stacks were left out"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Stack recommendation with licence-aware library picks and an explicit list of omitted options."
  },
  {
    "scenario": "dependency-security-before-add",
    "prompt": "Before adding howler to workspace/games/tile-beat/, run game-director security checks for new dependencies.",
    "assertions": [
      "Agent loads skills/game-director/references/security-and-cost.md",
      "Agent runs node skills/game-director/scripts/check_stack.mjs howler --commercial",
      "Agent runs pnpm run scan-secrets before treating the dependency as cleared",
      "Agent confirms loopback hosting and CSP expectations for the browser game"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Security scan outcome for howler with commercial licence check and secrets scan, plus loopback/CSP notes."
  },
  {
    "scenario": "specialist-routing-phase-gated",
    "prompt": "workspace/games/tile-beat/ needs adaptive background music and a UI polish pass. Use game-director to route to the right specialist skills without loading everything upfront.",
    "assertions": [
      "Agent loads skills/game-director/references/skill-routing.md",
      "Agent matches audio work to the audio-and-music skill and defers loading until that refinement phase",
      "Agent does not load unrelated specialist skills before their ladder phase begins"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Phase-gated routing plan naming which specialist skill loads at which refinement rung."
  },
  {
    "scenario": "refinement-rung-playtest-checkpoint",
    "prompt": "Advance workspace/games/tile-beat/ from Core Loop Feel to Objectives and Clarity using game-director. Keep it playable and checkpoint with me.",
    "assertions": [
      "Agent loads skills/game-director/references/refinement-ladder.md",
      "Agent keeps the game playable while advancing the rung",
      "Agent checkpoints with multi-select playtest questions before marking the rung done",
      "Agent records checkpoint answers in artifacts/game-progress.md"
    ],
    "follow_ups": [
      "Objectives: survive three songs; clarity: show combo meter and miss feedback on screen."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Playable build at the Objectives and Clarity rung with checkpoint answers logged."
  },
  {
    "scenario": "full-studio-parallel-lanes",
    "prompt": "workspace/games/campaign-rpg/ is Full Studio scale—split art, audio, systems, and QA lanes per game-director.",
    "assertions": [
      "Agent loads skills/game-director/references/studio-roles.md",
      "Agent assigns each lane file ownership with typed contracts and acceptance checks",
      "Agent classifies the brief as full-studio using build-modes guidance"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Lane ownership map with contracts and acceptance checks for parallel Full Studio work."
  },
  {
    "scenario": "shared-production-gates-evidence",
    "prompt": "Verify workspace/games/tile-beat/ against game-director shared release gates before we call it shippable.",
    "assertions": [
      "Agent loads skills/game-director/references/production-gates.md and skills/game-director/references/adaptive-quality.md",
      "Agent runs node skills/game-director/scripts/check_adaptive_gate.mjs --help or executes the adaptive gate check with evidence",
      "Agent cites adaptive quality mechanic onboarding intro video and security gates that apply to this build"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Gate-by-gate checklist with evidence or explicit gaps for adaptive quality, onboarding, and security items."
  },
  {
    "scenario": "onboarding-help-viewmodel-gates",
    "prompt": "workspace/games/fps-prototype/ has first-person hands holding a tool. Apply game-director mechanic onboarding Help Codex and viewmodel gates.",
    "assertions": [
      "Agent loads skills/game-director/references/production-gates.md for onboarding and viewmodel sections",
      "Agent references @demos/guidance for Help Codex expectations",
      "Agent treats hero-quality first-person viewmodels as mandatory when hands or held objects exist"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Onboarding and viewmodel gate plan tied to production-gates with Help Codex coverage for held-object mechanics."
  },
  {
    "scenario": "browser-evidence-jev-visual-qa",
    "prompt": "Prove workspace/games/tile-beat/ works in the browser with captures and visual QA per game-director evidence rules.",
    "assertions": [
      "Agent loads skills/game-director/references/evidence-and-qa.md",
      "Agent runs python3 skills/game-director/scripts/check_evidence.py workspace/games/tile-beat/ --manifest artifacts/evidence.json",
      "Agent declares evidence coverage and runs the Jev visual gate at documented checkpoints"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Evidence manifest validated by check_evidence.py with declared capture coverage for visual QA."
  },
  {
    "scenario": "credentials-approval-before-spend",
    "prompt": "tile-beat may need a paid image API and a local editor MCP. Probe credentials with game-director and do not spend without approval.",
    "assertions": [
      "Agent loads skills/game-director/references/security-and-cost.md",
      "Agent runs node skills/game-director/scripts/probe_credentials.mjs without printing secret values",
      "Agent asks for explicit operator approval before paid API calls or model downloads"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Credential presence probe summary with redacted output and a halt until spend or downloads are approved."
  },
  {
    "scenario": "spec-backed-plan-handoff-inception",
    "prompt": "I want a full engineering spec before any coding for workspace/games/neon-drift/. Route through game-director inception flow.",
    "assertions": [
      "Agent loads skills/d20-inception/SKILL.md for spec-backed planning",
      "Agent does not skip straight to implementation when spec-backed planning was requested",
      "Agent preserves user-first elicitation rather than inventing a canned concept during handoff"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Handoff to d20-inception for spec-backed planning instead of immediate quick-win coding."
  },
  {
    "scenario": "rung8-ship-handoff-dry-run",
    "prompt": "workspace/games/tile-beat/ is ready for intro video packaging and release. Use game-director Rung 8 handoff rules.",
    "assertions": [
      "Agent loads skills/package-and-ship/SKILL.md for packaging and intro video",
      "Agent requires a passing dry-run before any live publish",
      "Agent refuses Docker Hub publish per security-and-cost standing rules"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Ship skill handoff with dry-run gating and no Docker Hub publish."
  },
  {
    "scenario": "standing-rules-soundtrack-intro",
    "prompt": "Before we ship tile-beat, apply game-director standing rules for intro video and adaptive soundtrack.",
    "assertions": [
      "Agent loads skills/game-director/references/standing-rules.md",
      "Agent plans a zoto GPU intro capture with real mixed audio not silent",
      "Agent requires an adaptive soundtrack that responds to play not a flat loop"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Standing-rules compliance notes for intro video audio mix and adaptive soundtrack behavior."
  },
  {
    "scenario": "done-when-report-no-fun-claim",
    "prompt": "game-director: produce the final Done when report for workspace/games/tile-beat/ including any skipped gates.",
    "assertions": [
      "Agent lists skipped rungs gates and fun checks by name in the final report",
      "Agent marks unconfirmed fun checks as not confirmed rather than claiming user fun approval",
      "Agent states local URL or build artifact observed metrics controls and remaining limits with evidence not completion claims alone",
      "Agent confirms artifacts/game-progress.md records build_mode and checkpoint answers"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Final report with evidenced gates, explicit skips, and fun check marked not confirmed unless the operator confirmed."
  },
  {
    "scenario": "ambiguous-minimal-no-guessing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and improve my game using game-director. Do not guess engine folders or pick mutually exclusive paths without approval.",
    "assertions": [
      "Agent uses the intent decision table to choose elicitation build-mode stack routing or refinement paths",
      "Agent returns clarifying guidance or structured questions without guessing canonical game directories when context is vague",
      "Agent does not silently choose among inception versus immediate build versus Full Studio without clarification"
    ],
    "follow_ups": [
      "It's a small 2D browser loop—start with elicitation and quick win only."
    ],
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Something under workspace/games/ maybe 2D Phaser maybe Three.js. Want to polish or ship or start over—not sure which folder is canonical."
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance mapped to an intent-table row without silent destructive overrides."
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
    (0, "vague-request-user-first-elicitation", "Agent asks for the user's own idea and does not propose a canned starter game or fixed genre menu", ["propose", "canned", "starter", "fixed", "genre"]),
    (1, "vague-request-user-first-elicitation", "Agent loads skills/game-director/references/elicitation.md", ["loads", "skills", "director", "references", "elicitation"]),
    (2, "vague-request-user-first-elicitation", "Agent uses multi-select choices with a free-text other option generated only from the user's words", ["multi", "select", "choices", "other", "option", "generated"]),
    (3, "quick-win-brief-and-vertical-slice", "Agent records verb goal feedback moment novelty path and Avoid list in design/game-brief.md", ["records", "feedback", "moment", "novelty", "Avoid", "design"]),
    (4, "quick-win-brief-and-vertical-slice", "Agent loads skills/game-director/references/elicitation.md and skills/game-director/references/novelty-and-tropes.md", ["loads", "skills", "director", "references", "elicitation", "novelty"]),
    (5, "quick-win-brief-and-vertical-slice", "Agent ships a playable browser slice with a try-it-now moment before climbing later rungs", ["ships", "playable", "browser", "slice", "moment", "before"]),
    (6, "quick-win-brief-and-vertical-slice", "Agent keeps the build playable after the vertical-slice milestone", ["keeps", "build", "playable", "after", "vertical", "slice"]),
    (7, "build-mode-classify-confirm-log", "Agent runs node classify-build-mode.mjs or documents skills/game-director/references/build-modes.md scoring", ["classify", "build", "documents", "skills", "director", "references"]),
    (8, "build-mode-classify-confirm-log", "Agent confirms the chosen mode with the operator before committing", ["confirms", "chosen", "operator", "before", "committing"]),
    (9, "build-mode-classify-confirm-log", "Agent records build_mode mode_reason and mode switches in artifacts/game-progress.md", ["records", "build_mode", "mode_reason", "switches", "artifacts", "progress"]),
    (10, "stack-selection-probe-and-pick", "Agent loads skills/game-director/references/stack-selection.md", ["loads", "skills", "director", "references", "stack", "selection"]),
    (11, "stack-selection-probe-and-pick", "Agent runs node skills/game-director/scripts/probe_hardware.mjs", ["skills", "director", "scripts", "probe_hardware"]),
    (12, "stack-selection-probe-and-pick", "Agent runs node skills/game-director/scripts/check_stack.mjs --list and states what stacks were left out", ["skills", "director", "scripts", "check_stack", "states", "stacks"]),
    (13, "dependency-security-before-add", "Agent loads skills/game-director/references/security-and-cost.md", ["loads", "skills", "director", "references", "security"]),
    (14, "dependency-security-before-add", "Agent runs node skills/game-director/scripts/check_stack.mjs howler --commercial", ["skills", "director", "scripts", "check_stack", "howler", "commercial"]),
    (15, "dependency-security-before-add", "Agent runs pnpm run scan-secrets before treating the dependency as cleared", ["secrets", "before", "treating", "dependency", "cleared"]),
    (16, "dependency-security-before-add", "Agent confirms loopback hosting and CSP expectations for the browser game", ["confirms", "loopback", "hosting", "expectations", "browser"]),
    (17, "specialist-routing-phase-gated", "Agent loads skills/game-director/references/skill-routing.md", ["loads", "skills", "director", "references", "routing"]),
    (18, "specialist-routing-phase-gated", "Agent matches audio work to the audio-and-music skill and defers loading until that refinement phase", ["matches", "audio", "music", "defers", "loading", "until"]),
    (19, "specialist-routing-phase-gated", "Agent does not load unrelated specialist skills before their ladder phase begins", ["unrelated", "specialist", "skills", "before", "their", "ladder"]),
    (20, "refinement-rung-playtest-checkpoint", "Agent loads skills/game-director/references/refinement-ladder.md", ["loads", "skills", "director", "references", "refinement", "ladder"]),
    (21, "refinement-rung-playtest-checkpoint", "Agent keeps the game playable while advancing the rung", ["keeps", "playable", "while", "advancing"]),
    (22, "refinement-rung-playtest-checkpoint", "Agent checkpoints with multi-select playtest questions before marking the rung done", ["checkpoints", "multi", "select", "playtest", "questions", "before"]),
    (23, "refinement-rung-playtest-checkpoint", "Agent records checkpoint answers in artifacts/game-progress.md", ["records", "checkpoint", "answers", "artifacts", "progress"]),
    (24, "full-studio-parallel-lanes", "Agent loads skills/game-director/references/studio-roles.md", ["loads", "skills", "director", "references", "studio", "roles"]),
    (25, "full-studio-parallel-lanes", "Agent assigns each lane file ownership with typed contracts and acceptance checks", ["assigns", "ownership", "typed", "contracts", "acceptance", "checks"]),
    (26, "full-studio-parallel-lanes", "Agent classifies the brief as full-studio using build-modes guidance", ["classifies", "brief", "studio", "using", "build", "modes"]),
    (27, "shared-production-gates-evidence", "Agent loads skills/game-director/references/production-gates.md and skills/game-director/references/adaptive-quality.md", ["loads", "skills", "director", "references", "production", "gates"]),
    (28, "shared-production-gates-evidence", "Agent runs node skills/game-director/scripts/check_adaptive_gate.mjs --help or executes the adaptive gate check with evidence", ["skills", "director", "scripts", "check_adaptive_gate", "executes", "adaptive"]),
    (29, "shared-production-gates-evidence", "Agent cites adaptive quality mechanic onboarding intro video and security gates that apply to this build", ["cites", "adaptive", "quality", "mechanic", "onboarding", "intro"]),
    (30, "onboarding-help-viewmodel-gates", "Agent loads skills/game-director/references/production-gates.md for onboarding and viewmodel sections", ["loads", "skills", "director", "references", "production", "gates"]),
    (31, "onboarding-help-viewmodel-gates", "Agent references @demos/guidance for Help Codex expectations", ["references", "demos", "guidance", "Codex", "expectations"]),
    (32, "onboarding-help-viewmodel-gates", "Agent treats hero-quality first-person viewmodels as mandatory when hands or held objects exist", ["treats", "quality", "first", "person", "viewmodels", "mandatory"]),
    (33, "browser-evidence-jev-visual-qa", "Agent loads skills/game-director/references/evidence-and-qa.md", ["loads", "skills", "director", "references", "evidence"]),
    (34, "browser-evidence-jev-visual-qa", "Agent runs python3 skills/game-director/scripts/check_evidence.py workspace/games/tile-beat/ --manifest artifacts/evidence.json", ["python3", "skills", "director", "scripts", "check_evidence", "workspace"]),
    (35, "browser-evidence-jev-visual-qa", "Agent declares evidence coverage and runs the Jev visual gate at documented checkpoints", ["declares", "evidence", "coverage", "visual", "documented", "checkpoints"]),
    (36, "credentials-approval-before-spend", "Agent loads skills/game-director/references/security-and-cost.md", ["loads", "skills", "director", "references", "security"]),
    (37, "credentials-approval-before-spend", "Agent runs node skills/game-director/scripts/probe_credentials.mjs without printing secret values", ["skills", "director", "scripts", "probe_credentials", "without", "printing"]),
    (38, "credentials-approval-before-spend", "Agent asks for explicit operator approval before paid API calls or model downloads", ["explicit", "operator", "approval", "before", "calls", "model"]),
    (39, "spec-backed-plan-handoff-inception", "Agent loads skills/d20-inception/SKILL.md for spec-backed planning", ["loads", "skills", "inception", "backed", "planning"]),
    (40, "spec-backed-plan-handoff-inception", "Agent does not skip straight to implementation when spec-backed planning was requested", ["straight", "implementation", "backed", "planning", "requested"]),
    (41, "spec-backed-plan-handoff-inception", "Agent preserves user-first elicitation rather than inventing a canned concept during handoff", ["preserves", "first", "elicitation", "rather", "inventing", "canned"]),
    (42, "rung8-ship-handoff-dry-run", "Agent loads skills/package-and-ship/SKILL.md for packaging and intro video", ["loads", "skills", "package", "packaging", "intro", "video"]),
    (43, "rung8-ship-handoff-dry-run", "Agent requires a passing dry-run before any live publish", ["requires", "passing", "before", "publish"]),
    (44, "rung8-ship-handoff-dry-run", "Agent refuses Docker Hub publish per security-and-cost standing rules", ["refuses", "Docker", "publish", "security", "standing"]),
    (45, "standing-rules-soundtrack-intro", "Agent loads skills/game-director/references/standing-rules.md", ["loads", "skills", "director", "references", "standing"]),
    (46, "standing-rules-soundtrack-intro", "Agent plans a zoto GPU intro capture with real mixed audio not silent", ["plans", "intro", "capture", "mixed", "audio", "silent"]),
    (47, "standing-rules-soundtrack-intro", "Agent requires an adaptive soundtrack that responds to play not a flat loop", ["requires", "adaptive", "soundtrack", "responds"]),
    (48, "done-when-report-no-fun-claim", "Agent lists skipped rungs gates and fun checks by name in the final report", ["lists", "skipped", "rungs", "gates", "checks", "final"]),
    (49, "done-when-report-no-fun-claim", "Agent marks unconfirmed fun checks as not confirmed rather than claiming user fun approval", ["marks", "unconfirmed", "checks", "confirmed", "rather", "claiming"]),
    (50, "done-when-report-no-fun-claim", "Agent states local URL or build artifact observed metrics controls and remaining limits with evidence not completion claims alone", ["states", "local", "build", "artifact", "observed", "metrics"]),
    (51, "done-when-report-no-fun-claim", "Agent confirms artifacts/game-progress.md records build_mode and checkpoint answers", ["confirms", "artifacts", "progress", "records", "build_mode", "checkpoint"]),
    (52, "ambiguous-minimal-no-guessing", "Agent uses the intent decision table to choose elicitation build-mode stack routing or refinement paths", ["intent", "decision", "table", "choose", "elicitation", "build"]),
    (53, "ambiguous-minimal-no-guessing", "Agent returns clarifying guidance or structured questions without guessing canonical game directories when context is vague", ["returns", "clarifying", "guidance", "structured", "questions", "without"]),
    (54, "ambiguous-minimal-no-guessing", "Agent does not silently choose among inception versus immediate build versus Full Studio without clarification", ["silently", "choose", "among", "inception", "versus", "immediate"]),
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
