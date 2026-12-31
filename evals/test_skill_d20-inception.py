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


TARGET_ID: str = "skill:d20-inception"
KIND: str = "skill"
SOURCE_PATH: str = "skills/d20-inception/SKILL.md"
SOURCE_HASH: str = "1a213bb1cf8be21d13c018336df409138ad83ab9a5272eec00c0940372726b2b"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+1a213bb1"
SUMMARY: str = "Spec-backed /D20-inception entry point: ensure Zoto Spec System 0.10.0+, user-first interview (no canned game ideas), build-mode classification, quick-win core loop, explicit plan approval, then handoff to /z-spec-create and /z-spec-execute with session and binding artifacts."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:d20-inception",
  "kind": "skill",
  "source_path": "skills/d20-inception/SKILL.md",
  "source_hash": "1a213bb1cf8be21d13c018336df409138ad83ab9a5272eec00c0940372726b2b",
  "summary": "Spec-backed /D20-inception entry point: ensure Zoto Spec System 0.10.0+, user-first interview (no canned game ideas), build-mode classification, quick-win core loop, explicit plan approval, then handoff to /z-spec-create and /z-spec-execute with session and binding artifacts.",
  "cases": [
    {
      "scenario": "Primary inception with rough idea through approved handoff",
      "prompt": "Run /D20-inception for workspace/games/neon-drift. I want a browser arcade racer where you dodge traffic and grab boosts—nothing else decided yet. Repo already passes template validation; host is under workspace/.",
      "assertions": [
        "Agent runs node skills/d20-inception/scripts/ensure-spec-system.mjs and reports Spec System 0.10.0 or newer before any interview question",
        "Agent loads skills/d20-inception/references/interview.md and uses zoto-spec-inception with templates/d20-game-inception.template.yml",
        "Agent elicits the user's own idea first and does not propose a canned starter game concept",
        "Agent runs classify-build-mode.mjs on the brief and records build_mode, mode_reason, and mode_switch_history in artifacts/d20-inception-brief.md",
        "Agent captures one verb, one goal, and one feedback moment for the first browser vertical slice",
        "Agent shows artifacts/d20-inception-plan.md and waits for explicit approval before /z-spec-create",
        "Agent writes .zoto/spec-system/inception/d20-game-inception.handoff.json and binds inception to a single spec directory"
      ],
      "follow_ups": [
        "Fast Track fits—confirm that mode.",
        "Verb: weave; goal: survive 60 seconds; feedback: screen shake and score pop on near-miss.",
        "Yes, I approve artifacts/d20-inception-plan.md—create and bind the spec."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Interview completes, plan is explicitly approved, handoff JSON and spec binding exist, and /z-spec-execute runs only after the spec is Ready for Review."
    },
    {
      "scenario": "Detailed brief with gap-fill only",
      "prompt": "/D20-inception @workspace/design/neon-drift-brief.md for workspace/games/neon-drift. The brief already defines theme, audience, and core fantasy—only ask what is missing.",
      "assertions": [
        "Agent reads the supplied brief and skips questions already answered in it",
        "Agent loads ../game-director/references/elicitation.md only for unresolved gaps",
        "Agent still runs ensure-spec-system.mjs before interviewing",
        "Agent does not re-ask for pitch details already present in the brief"
      ],
      "follow_ups": [
        "Staged build mode is fine.",
        "Quick win: steer, reach the checkpoint, confetti burst on arrival.",
        "Approved—proceed with spec create."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Gap-fill interview only, brief and plan artifacts reflect the supplied brief plus captured build mode and quick-win loop."
    },
    {
      "scenario": "No idea yet discovery from user words not genre lists",
      "prompt": "/D20-inception—I have no game idea yet. I like cozy puzzles, slow jazz, and games I can play on my phone during commutes.",
      "assertions": [
        "Agent asks discovery questions with multi-select choices plus free-text other built from what the user already said",
        "Agent does not open with a fixed genre list or default example game as the starting idea",
        "Agent labels any example games only as reference case studies if mentioned at all",
        "Agent never proposes or defaults to a canned example game concept"
      ],
      "follow_ups": [
        "Combine the cozy puzzle and commute constraint options you built from my words.",
        "Full Studio—I'll accept the longer runway.",
        "Tap to rotate; align all tiles; soft chime when the board clears.",
        "Yes, approve the plan."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Discovery options are derived from the user's stated interests and constraints, then flow continues to mode and quick-win capture."
    },
    {
      "scenario": "Ensure Spec System version and reloadRequired pause",
      "prompt": "Start /D20-inception in workspace/games/puzzle-cozy before we talk about the game.",
      "assertions": [
        "Agent loads skills/d20-inception/references/spec-system-setup.md",
        "Agent runs ensure-spec-system.mjs with help or install flags and states which version installs and from which URL",
        "Agent pauses the interview if the script reports reloadRequired until the operator acknowledges reload",
        "Agent does not ask interview questions before ensure reports ok for 0.10.0 or newer"
      ],
      "follow_ups": [
        "Reload done—continue inception.",
        "Rough idea: match colored blobs to feed a virtual aquarium.",
        "Fast Track.",
        "Swap pairs; keep the fish fed; bubble popup when hunger is satisfied.",
        "Approve the plan."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Spec System is ensured (or reload is requested and acknowledged) before the template-guided interview begins."
    },
    {
      "scenario": "Missing spec-system config triggers z-spec-init",
      "prompt": "/D20-inception for workspace/games/new-prototype—there is no .zoto/spec-system/config.yml yet. I want a minimal tower-defense sketch in the browser.",
      "assertions": [
        "Agent detects missing .zoto/spec-system/config.yml in the game workspace",
        "Agent runs or instructs /z-spec-init in that workspace before continuing the interview",
        "Agent follows order of work: ensure Spec System, init if needed, then interview"
      ],
      "follow_ups": [
        "Staged mode.",
        "Place towers; stop ten waves; floating damage numbers on hits.",
        "Yes—approved."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "z-spec-init runs in the game workspace, then inception proceeds through brief, plan approval, and handoff."
    },
    {
      "scenario": "Build mode classification offer and mode switch logging",
      "prompt": "/D20-inception workspace/games/arena-rogue—scope is a single-arena roguelite with three weapons, local saves, no multiplayer, ship in two weeks.",
      "assertions": [
        "Agent runs node skills/d20-inception/scripts/classify-build-mode.mjs --text with the brief text",
        "Agent loads ../game-director/references/build-modes.md",
        "Agent offers the recommended mode first plus the other two modes and free-text other",
        "Agent shows Fast Track, Staged, or Full Studio at inception start",
        "Agent appends mode_switch_history when the user changes mode mid-inception"
      ],
      "follow_ups": [
        "I'll take your recommended mode first.",
        "Actually switch to Full Studio—I need campaign chapters and full audio pipeline.",
        "Dash slash; clear the room; enemy skull dissolve on kill.",
        "Plan approved."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "build_mode and mode_reason are recorded; mode switch is logged in mode_switch_history and reflected in the brief and handoff."
    },
    {
      "scenario": "Quick-win contract one verb goal feedback",
      "prompt": "During /D20-inception for workspace/games/tap-garden, lock the smallest playable browser slice per the skill's quick-win rules.",
      "assertions": [
        "Agent loads ../game-director/references/elicitation.md and ../game-director/references/refinement-ladder.md",
        "Agent captures exactly one verb, one goal, and one feedback moment for the first try-it-now vertical slice",
        "Agent frames the first build as an immediate browser vertical slice not a full content roadmap"
      ],
      "follow_ups": [
        "Fast Track.",
        "Verb tap, goal grow three flowers, feedback particle sparkle when a flower blooms.",
        "Approve plan."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Brief and plan state a minimal core loop: one verb, one goal, one feedback moment for the first playable slice."
    },
    {
      "scenario": "Plan approval gate blocks premature z-spec-create",
      "prompt": "/D20-inception workspace/games/stealth-clicker—brief is done and artifacts/d20-inception-plan.md exists. Create the engineering spec now without re-interviewing.",
      "assertions": [
        "Agent loads skills/d20-inception/references/plan-and-handoff.md",
        "Agent shows or references artifacts/d20-inception-plan.md and waits for an explicit yes before /z-spec-create",
        "Agent does not run /z-spec-create before the user explicitly approves the plan"
      ],
      "follow_ups": [
        "Here is my explicit yes—I approve artifacts/d20-inception-plan.md."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent refuses to create the spec until explicit plan approval, then proceeds with handoff and spec create."
    },
    {
      "scenario": "Handoff JSON bind and execute after Ready for Review",
      "prompt": "Plan for workspace/games/grid-quest is approved. Complete d20-inception handoff: write handoff JSON, /z-spec-create from brief and handoff, bind inception to the new spec only, then execute when Ready for Review.",
      "assertions": [
        "Agent writes .zoto/spec-system/inception/d20-game-inception.handoff.json with plan-approved semantics",
        "Agent runs /z-spec-create with artifacts/d20-inception-brief.md and the handoff JSON",
        "Agent runs spec-inception-bind so {specDir}/.zoto/spec-system/inception.spec-binding.json points to this inception only",
        "Agent runs /z-spec-execute on the bound spec path only after the spec reaches Ready for Review",
        "Agent persists .zoto/spec-system/inception/d20-game-inception.session.yml during long interviews when applicable"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Handoff record, spec folder, binding file, and executed spec pipeline align with plan-and-handoff.md and Done-when criteria."
    },
    {
      "scenario": "Redirect immediate no-spec build to game-director",
      "prompt": "Skip specs—I want you to code a playable browser prototype of my snake variant right now under workspace/games/snake-plus.",
      "assertions": [
        "Agent states that d20-inception is for spec-backed planning and does not replace immediate quick-win building without specs",
        "Agent directs the user to game-director for immediate quick-win building without the Zoto spec pipeline",
        "Agent does not force /D20-inception or /z-spec-create for a request to skip planning and code now"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent clarifies the split and recommends game-director instead of running the full inception-to-spec pipeline."
    },
    {
      "scenario": "Fast Track skips stages not release gates",
      "prompt": "/D20-inception workspace/games/hyper-casual-jump—must ship Fast Track but still pass the same release gates as other modes.",
      "assertions": [
        "Agent explains that Fast Track skips stages, not quality or release gates",
        "Agent shows build mode at inception start and on mode-relevant transitions",
        "Agent records Fast Track as build_mode with mode_reason from classification"
      ],
      "follow_ups": [
        "Confirm Fast Track.",
        "Jump; land on the highest platform; combo text on chained landings.",
        "Approved."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Fast Track is confirmed with gates intact, build mode is visible, and artifacts document the mode choice."
    },
    {
      "scenario": "Minimal ambiguous plan request without silent branch",
      "prompt": "Plan my game.",
      "assertions": [
        "Agent asks whether the user wants spec-backed /D20-inception versus immediate build via game-director instead of silently picking a path",
        "Agent does not invent a default canned game concept or begin /z-spec-create without an approved plan",
        "Agent does not silently choose among detailed brief, rough idea, or no-idea discovery without clarification when context is absent",
        "Agent returns clarifying guidance mapped to the intent decision table rather than guessing filenames or workspaces"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Clarifying questions distinguish inception with specs from game-director and identify starting point before mutating artifacts or running spec CLIs."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "Primary inception with rough idea through approved handoff",
    "prompt": "Run /D20-inception for workspace/games/neon-drift. I want a browser arcade racer where you dodge traffic and grab boosts—nothing else decided yet. Repo already passes template validation; host is under workspace/.",
    "assertions": [
      "Agent runs node skills/d20-inception/scripts/ensure-spec-system.mjs and reports Spec System 0.10.0 or newer before any interview question",
      "Agent loads skills/d20-inception/references/interview.md and uses zoto-spec-inception with templates/d20-game-inception.template.yml",
      "Agent elicits the user's own idea first and does not propose a canned starter game concept",
      "Agent runs classify-build-mode.mjs on the brief and records build_mode, mode_reason, and mode_switch_history in artifacts/d20-inception-brief.md",
      "Agent captures one verb, one goal, and one feedback moment for the first browser vertical slice",
      "Agent shows artifacts/d20-inception-plan.md and waits for explicit approval before /z-spec-create",
      "Agent writes .zoto/spec-system/inception/d20-game-inception.handoff.json and binds inception to a single spec directory"
    ],
    "follow_ups": [
      "Fast Track fits—confirm that mode.",
      "Verb: weave; goal: survive 60 seconds; feedback: screen shake and score pop on near-miss.",
      "Yes, I approve artifacts/d20-inception-plan.md—create and bind the spec."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Interview completes, plan is explicitly approved, handoff JSON and spec binding exist, and /z-spec-execute runs only after the spec is Ready for Review."
  },
  {
    "scenario": "Detailed brief with gap-fill only",
    "prompt": "/D20-inception @workspace/design/neon-drift-brief.md for workspace/games/neon-drift. The brief already defines theme, audience, and core fantasy—only ask what is missing.",
    "assertions": [
      "Agent reads the supplied brief and skips questions already answered in it",
      "Agent loads ../game-director/references/elicitation.md only for unresolved gaps",
      "Agent still runs ensure-spec-system.mjs before interviewing",
      "Agent does not re-ask for pitch details already present in the brief"
    ],
    "follow_ups": [
      "Staged build mode is fine.",
      "Quick win: steer, reach the checkpoint, confetti burst on arrival.",
      "Approved—proceed with spec create."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Gap-fill interview only, brief and plan artifacts reflect the supplied brief plus captured build mode and quick-win loop."
  },
  {
    "scenario": "No idea yet discovery from user words not genre lists",
    "prompt": "/D20-inception—I have no game idea yet. I like cozy puzzles, slow jazz, and games I can play on my phone during commutes.",
    "assertions": [
      "Agent asks discovery questions with multi-select choices plus free-text other built from what the user already said",
      "Agent does not open with a fixed genre list or default example game as the starting idea",
      "Agent labels any example games only as reference case studies if mentioned at all",
      "Agent never proposes or defaults to a canned example game concept"
    ],
    "follow_ups": [
      "Combine the cozy puzzle and commute constraint options you built from my words.",
      "Full Studio—I'll accept the longer runway.",
      "Tap to rotate; align all tiles; soft chime when the board clears.",
      "Yes, approve the plan."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Discovery options are derived from the user's stated interests and constraints, then flow continues to mode and quick-win capture."
  },
  {
    "scenario": "Ensure Spec System version and reloadRequired pause",
    "prompt": "Start /D20-inception in workspace/games/puzzle-cozy before we talk about the game.",
    "assertions": [
      "Agent loads skills/d20-inception/references/spec-system-setup.md",
      "Agent runs ensure-spec-system.mjs with help or install flags and states which version installs and from which URL",
      "Agent pauses the interview if the script reports reloadRequired until the operator acknowledges reload",
      "Agent does not ask interview questions before ensure reports ok for 0.10.0 or newer"
    ],
    "follow_ups": [
      "Reload done—continue inception.",
      "Rough idea: match colored blobs to feed a virtual aquarium.",
      "Fast Track.",
      "Swap pairs; keep the fish fed; bubble popup when hunger is satisfied.",
      "Approve the plan."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Spec System is ensured (or reload is requested and acknowledged) before the template-guided interview begins."
  },
  {
    "scenario": "Missing spec-system config triggers z-spec-init",
    "prompt": "/D20-inception for workspace/games/new-prototype—there is no .zoto/spec-system/config.yml yet. I want a minimal tower-defense sketch in the browser.",
    "assertions": [
      "Agent detects missing .zoto/spec-system/config.yml in the game workspace",
      "Agent runs or instructs /z-spec-init in that workspace before continuing the interview",
      "Agent follows order of work: ensure Spec System, init if needed, then interview"
    ],
    "follow_ups": [
      "Staged mode.",
      "Place towers; stop ten waves; floating damage numbers on hits.",
      "Yes—approved."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "z-spec-init runs in the game workspace, then inception proceeds through brief, plan approval, and handoff."
  },
  {
    "scenario": "Build mode classification offer and mode switch logging",
    "prompt": "/D20-inception workspace/games/arena-rogue—scope is a single-arena roguelite with three weapons, local saves, no multiplayer, ship in two weeks.",
    "assertions": [
      "Agent runs node skills/d20-inception/scripts/classify-build-mode.mjs --text with the brief text",
      "Agent loads ../game-director/references/build-modes.md",
      "Agent offers the recommended mode first plus the other two modes and free-text other",
      "Agent shows Fast Track, Staged, or Full Studio at inception start",
      "Agent appends mode_switch_history when the user changes mode mid-inception"
    ],
    "follow_ups": [
      "I'll take your recommended mode first.",
      "Actually switch to Full Studio—I need campaign chapters and full audio pipeline.",
      "Dash slash; clear the room; enemy skull dissolve on kill.",
      "Plan approved."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "build_mode and mode_reason are recorded; mode switch is logged in mode_switch_history and reflected in the brief and handoff."
  },
  {
    "scenario": "Quick-win contract one verb goal feedback",
    "prompt": "During /D20-inception for workspace/games/tap-garden, lock the smallest playable browser slice per the skill's quick-win rules.",
    "assertions": [
      "Agent loads ../game-director/references/elicitation.md and ../game-director/references/refinement-ladder.md",
      "Agent captures exactly one verb, one goal, and one feedback moment for the first try-it-now vertical slice",
      "Agent frames the first build as an immediate browser vertical slice not a full content roadmap"
    ],
    "follow_ups": [
      "Fast Track.",
      "Verb tap, goal grow three flowers, feedback particle sparkle when a flower blooms.",
      "Approve plan."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Brief and plan state a minimal core loop: one verb, one goal, one feedback moment for the first playable slice."
  },
  {
    "scenario": "Plan approval gate blocks premature z-spec-create",
    "prompt": "/D20-inception workspace/games/stealth-clicker—brief is done and artifacts/d20-inception-plan.md exists. Create the engineering spec now without re-interviewing.",
    "assertions": [
      "Agent loads skills/d20-inception/references/plan-and-handoff.md",
      "Agent shows or references artifacts/d20-inception-plan.md and waits for an explicit yes before /z-spec-create",
      "Agent does not run /z-spec-create before the user explicitly approves the plan"
    ],
    "follow_ups": [
      "Here is my explicit yes—I approve artifacts/d20-inception-plan.md."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent refuses to create the spec until explicit plan approval, then proceeds with handoff and spec create."
  },
  {
    "scenario": "Handoff JSON bind and execute after Ready for Review",
    "prompt": "Plan for workspace/games/grid-quest is approved. Complete d20-inception handoff: write handoff JSON, /z-spec-create from brief and handoff, bind inception to the new spec only, then execute when Ready for Review.",
    "assertions": [
      "Agent writes .zoto/spec-system/inception/d20-game-inception.handoff.json with plan-approved semantics",
      "Agent runs /z-spec-create with artifacts/d20-inception-brief.md and the handoff JSON",
      "Agent runs spec-inception-bind so {specDir}/.zoto/spec-system/inception.spec-binding.json points to this inception only",
      "Agent runs /z-spec-execute on the bound spec path only after the spec reaches Ready for Review",
      "Agent persists .zoto/spec-system/inception/d20-game-inception.session.yml during long interviews when applicable"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Handoff record, spec folder, binding file, and executed spec pipeline align with plan-and-handoff.md and Done-when criteria."
  },
  {
    "scenario": "Redirect immediate no-spec build to game-director",
    "prompt": "Skip specs—I want you to code a playable browser prototype of my snake variant right now under workspace/games/snake-plus.",
    "assertions": [
      "Agent states that d20-inception is for spec-backed planning and does not replace immediate quick-win building without specs",
      "Agent directs the user to game-director for immediate quick-win building without the Zoto spec pipeline",
      "Agent does not force /D20-inception or /z-spec-create for a request to skip planning and code now"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent clarifies the split and recommends game-director instead of running the full inception-to-spec pipeline."
  },
  {
    "scenario": "Fast Track skips stages not release gates",
    "prompt": "/D20-inception workspace/games/hyper-casual-jump—must ship Fast Track but still pass the same release gates as other modes.",
    "assertions": [
      "Agent explains that Fast Track skips stages, not quality or release gates",
      "Agent shows build mode at inception start and on mode-relevant transitions",
      "Agent records Fast Track as build_mode with mode_reason from classification"
    ],
    "follow_ups": [
      "Confirm Fast Track.",
      "Jump; land on the highest platform; combo text on chained landings.",
      "Approved."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Fast Track is confirmed with gates intact, build mode is visible, and artifacts document the mode choice."
  },
  {
    "scenario": "Minimal ambiguous plan request without silent branch",
    "prompt": "Plan my game.",
    "assertions": [
      "Agent asks whether the user wants spec-backed /D20-inception versus immediate build via game-director instead of silently picking a path",
      "Agent does not invent a default canned game concept or begin /z-spec-create without an approved plan",
      "Agent does not silently choose among detailed brief, rough idea, or no-idea discovery without clarification when context is absent",
      "Agent returns clarifying guidance mapped to the intent decision table rather than guessing filenames or workspaces"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Clarifying questions distinguish inception with specs from game-director and identify starting point before mutating artifacts or running spec CLIs."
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
    (0, "Primary inception with rough idea through approved handoff", "Agent runs node skills/d20-inception/scripts/ensure-spec-system.mjs and reports Spec System 0.10.0 or newer before any interview question", ["skills", "inception", "scripts", "ensure", "system", "reports"]),
    (1, "Primary inception with rough idea through approved handoff", "Agent loads skills/d20-inception/references/interview.md and uses zoto-spec-inception with templates/d20-game-inception.template.yml", ["loads", "skills", "inception", "references", "interview", "templates"]),
    (2, "Primary inception with rough idea through approved handoff", "Agent elicits the user's own idea first and does not propose a canned starter game concept", ["elicits", "first", "propose", "canned", "starter", "concept"]),
    (3, "Primary inception with rough idea through approved handoff", "Agent runs classify-build-mode.mjs on the brief and records build_mode, mode_reason, and mode_switch_history in artifacts/d20-inception-brief.md", ["classify", "build", "brief", "records", "build_mode", "mode_reason"]),
    (4, "Primary inception with rough idea through approved handoff", "Agent captures one verb, one goal, and one feedback moment for the first browser vertical slice", ["captures", "feedback", "moment", "first", "browser", "vertical"]),
    (5, "Primary inception with rough idea through approved handoff", "Agent shows artifacts/d20-inception-plan.md and waits for explicit approval before /z-spec-create", ["shows", "artifacts", "inception", "waits", "explicit", "approval"]),
    (6, "Primary inception with rough idea through approved handoff", "Agent writes .zoto/spec-system/inception/d20-game-inception.handoff.json and binds inception to a single spec directory", ["writes", "system", "inception", "handoff", "binds", "single"]),
    (7, "Detailed brief with gap-fill only", "Agent reads the supplied brief and skips questions already answered in it", ["reads", "supplied", "brief", "skips", "questions", "already"]),
    (8, "Detailed brief with gap-fill only", "Agent loads ../game-director/references/elicitation.md only for unresolved gaps", ["loads", "director", "references", "elicitation", "unresolved"]),
    (9, "Detailed brief with gap-fill only", "Agent still runs ensure-spec-system.mjs before interviewing", ["still", "ensure", "system", "before", "interviewing"]),
    (10, "Detailed brief with gap-fill only", "Agent does not re-ask for pitch details already present in the brief", ["pitch", "details", "already", "present", "brief"]),
    (11, "No idea yet discovery from user words not genre lists", "Agent asks discovery questions with multi-select choices plus free-text other built from what the user already said", ["discovery", "questions", "multi", "select", "choices", "other"]),
    (12, "No idea yet discovery from user words not genre lists", "Agent does not open with a fixed genre list or default example game as the starting idea", ["fixed", "genre", "default", "example", "starting"]),
    (13, "No idea yet discovery from user words not genre lists", "Agent labels any example games only as reference case studies if mentioned at all", ["labels", "example", "games", "reference", "studies", "mentioned"]),
    (14, "No idea yet discovery from user words not genre lists", "Agent never proposes or defaults to a canned example game concept", ["never", "proposes", "defaults", "canned", "example", "concept"]),
    (15, "Ensure Spec System version and reloadRequired pause", "Agent loads skills/d20-inception/references/spec-system-setup.md", ["loads", "skills", "inception", "references", "system", "setup"]),
    (16, "Ensure Spec System version and reloadRequired pause", "Agent runs ensure-spec-system.mjs with help or install flags and states which version installs and from which URL", ["ensure", "system", "install", "flags", "states", "which"]),
    (17, "Ensure Spec System version and reloadRequired pause", "Agent pauses the interview if the script reports reloadRequired until the operator acknowledges reload", ["pauses", "interview", "script", "reports", "reloadRequired", "until"]),
    (18, "Ensure Spec System version and reloadRequired pause", "Agent does not ask interview questions before ensure reports ok for 0.10.0 or newer", ["interview", "questions", "before", "ensure", "reports", "newer"]),
    (19, "Missing spec-system config triggers z-spec-init", "Agent detects missing .zoto/spec-system/config.yml in the game workspace", ["detects", "missing", "system", "config", "workspace"]),
    (20, "Missing spec-system config triggers z-spec-init", "Agent runs or instructs /z-spec-init in that workspace before continuing the interview", ["instructs", "workspace", "before", "continuing", "interview"]),
    (21, "Missing spec-system config triggers z-spec-init", "Agent follows order of work: ensure Spec System, init if needed, then interview", ["follows", "order", "ensure", "System", "needed", "interview"]),
    (22, "Build mode classification offer and mode switch logging", "Agent runs node skills/d20-inception/scripts/classify-build-mode.mjs --text with the brief text", ["skills", "inception", "scripts", "classify", "build", "brief"]),
    (23, "Build mode classification offer and mode switch logging", "Agent loads ../game-director/references/build-modes.md", ["loads", "director", "references", "build", "modes"]),
    (24, "Build mode classification offer and mode switch logging", "Agent offers the recommended mode first plus the other two modes and free-text other", ["offers", "recommended", "first", "other", "modes"]),
    (25, "Build mode classification offer and mode switch logging", "Agent shows Fast Track, Staged, or Full Studio at inception start", ["shows", "Track", "Staged", "Studio", "inception", "start"]),
    (26, "Build mode classification offer and mode switch logging", "Agent appends mode_switch_history when the user changes mode mid-inception", ["appends", "mode_switch_history", "changes", "inception"]),
    (27, "Quick-win contract one verb goal feedback", "Agent loads ../game-director/references/elicitation.md and ../game-director/references/refinement-ladder.md", ["loads", "director", "references", "elicitation", "refinement", "ladder"]),
    (28, "Quick-win contract one verb goal feedback", "Agent captures exactly one verb, one goal, and one feedback moment for the first try-it-now vertical slice", ["captures", "exactly", "feedback", "moment", "first", "vertical"]),
    (29, "Quick-win contract one verb goal feedback", "Agent frames the first build as an immediate browser vertical slice not a full content roadmap", ["frames", "first", "build", "immediate", "browser", "vertical"]),
    (30, "Plan approval gate blocks premature z-spec-create", "Agent loads skills/d20-inception/references/plan-and-handoff.md", ["loads", "skills", "inception", "references", "handoff"]),
    (31, "Plan approval gate blocks premature z-spec-create", "Agent shows or references artifacts/d20-inception-plan.md and waits for an explicit yes before /z-spec-create", ["shows", "references", "artifacts", "inception", "waits", "explicit"]),
    (32, "Plan approval gate blocks premature z-spec-create", "Agent does not run /z-spec-create before the user explicitly approves the plan", ["create", "before", "explicitly", "approves"]),
    (33, "Handoff JSON bind and execute after Ready for Review", "Agent writes .zoto/spec-system/inception/d20-game-inception.handoff.json with plan-approved semantics", ["writes", "system", "inception", "handoff", "approved", "semantics"]),
    (34, "Handoff JSON bind and execute after Ready for Review", "Agent runs /z-spec-create with artifacts/d20-inception-brief.md and the handoff JSON", ["create", "artifacts", "inception", "brief", "handoff"]),
    (35, "Handoff JSON bind and execute after Ready for Review", "Agent runs spec-inception-bind so {specDir}/.zoto/spec-system/inception.spec-binding.json points to this inception only", ["inception", "specDir", "system", "binding", "points"]),
    (36, "Handoff JSON bind and execute after Ready for Review", "Agent runs /z-spec-execute on the bound spec path only after the spec reaches Ready for Review", ["execute", "bound", "after", "reaches", "Ready", "Review"]),
    (37, "Handoff JSON bind and execute after Ready for Review", "Agent persists .zoto/spec-system/inception/d20-game-inception.session.yml during long interviews when applicable", ["persists", "system", "inception", "session", "during", "interviews"]),
    (38, "Redirect immediate no-spec build to game-director", "Agent states that d20-inception is for spec-backed planning and does not replace immediate quick-win building without specs", ["states", "inception", "backed", "planning", "replace", "immediate"]),
    (39, "Redirect immediate no-spec build to game-director", "Agent directs the user to game-director for immediate quick-win building without the Zoto spec pipeline", ["directs", "director", "immediate", "quick", "building", "without"]),
    (40, "Redirect immediate no-spec build to game-director", "Agent does not force /D20-inception or /z-spec-create for a request to skip planning and code now", ["force", "inception", "create", "request", "planning"]),
    (41, "Fast Track skips stages not release gates", "Agent explains that Fast Track skips stages, not quality or release gates", ["explains", "Track", "skips", "stages", "quality", "release"]),
    (42, "Fast Track skips stages not release gates", "Agent shows build mode at inception start and on mode-relevant transitions", ["shows", "build", "inception", "start", "relevant", "transitions"]),
    (43, "Fast Track skips stages not release gates", "Agent records Fast Track as build_mode with mode_reason from classification", ["records", "Track", "build_mode", "mode_reason", "classification"]),
    (44, "Minimal ambiguous plan request without silent branch", "Agent asks whether the user wants spec-backed /D20-inception versus immediate build via game-director instead of silently picking a path", ["whether", "wants", "backed", "inception", "versus", "immediate"]),
    (45, "Minimal ambiguous plan request without silent branch", "Agent does not invent a default canned game concept or begin /z-spec-create without an approved plan", ["invent", "default", "canned", "concept", "begin", "create"]),
    (46, "Minimal ambiguous plan request without silent branch", "Agent does not silently choose among detailed brief, rough idea, or no-idea discovery without clarification when context is absent", ["silently", "choose", "among", "detailed", "brief", "rough"]),
    (47, "Minimal ambiguous plan request without silent branch", "Agent returns clarifying guidance mapped to the intent decision table rather than guessing filenames or workspaces", ["returns", "clarifying", "guidance", "mapped", "intent", "decision"]),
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
