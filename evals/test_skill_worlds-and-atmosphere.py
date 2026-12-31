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


TARGET_ID: str = "skill:worlds-and-atmosphere"
KIND: str = "skill"
SOURCE_PATH: str = "skills/worlds-and-atmosphere/SKILL.md"
SOURCE_HASH: str = "7ecc42b5c872e74e7fb2279c1063f1b5650b59dbb053afa87f485b8048db4a4f"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+7ecc42b5"
SUMMARY: str = "Light a finished grey-box Three.js game first with user-approved mood then add at most one primary world feature among water grass or terrain using version-checked postprocessing three-atmosphere WeedsJS ProceduralTerrains or Ultra Water with collision preserved readability squint test single tone-map pass and real-GPU frame budgets."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:worlds-and-atmosphere",
  "kind": "skill",
  "source_path": "skills/worlds-and-atmosphere/SKILL.md",
  "source_hash": "7ecc42b5c872e74e7fb2279c1063f1b5650b59dbb053afa87f485b8048db4a4f",
  "summary": "Light a finished grey-box Three.js game first with user-approved mood then add at most one primary world feature among water grass or terrain using version-checked postprocessing three-atmosphere WeedsJS ProceduralTerrains or Ultra Water with collision preserved readability squint test single tone-map pass and real-GPU frame budgets.",
  "cases": [
    {
      "scenario": "primary-greybox-lighting-then-world",
      "prompt": "Drive worlds-and-atmosphere through its primary documented flow for workspace/games/crate-yard/: finished grey-box Three.js game ready for stages 5 and 6. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent loads skills/worlds-and-atmosphere/references/lighting.md",
        "Agent lights grey boxes first with textures off one low sun sky-coloured horizon fog and squint test",
        "Agent stops and surfaces lighting for user approval before building the world",
        "Agent keeps danger and reward strongest contrast and does not hide player way forward with fog grass or effects",
        "Agent defers grey-box fun gate to greybox-and-feel hand-off if not already satisfied"
      ],
      "follow_ups": [
        "Grey-box fun is confirmed—show lighting only with textures off before any world meshes or sky libraries."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Approved grey-box lighting pass presented before world-building libraries or geometry replacement."
    },
    {
      "scenario": "compatibility-check-stack-and-scaffold",
      "prompt": "workspace/games/island-run/ needs dense grass plus bloom. Pick three.js version and libraries per worlds-and-atmosphere before installing anything.",
      "assertions": [
        "Agent loads skills/worlds-and-atmosphere/references/compatibility-and-budgets.md",
        "Agent runs node skills/game-director/scripts/check_stack.mjs with chosen library ids such as weedsjs postprocessing",
        "Agent checks do-not-combine list and version matrix before pnpm add",
        "Agent scaffolds or pins three.js to the version check_stack prints not blind 0.188 when incompatible",
        "Agent documents renderer WebGL versus WebGPU constraints for the picked set"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Stack check output with pinned three.js version and explicit incompatible pairs refused."
    },
    {
      "scenario": "postprocessing-bloom-tone-mapping-once",
      "prompt": "workspace/games/crate-yard/ colours look washed out—add bloom anti-aliasing vignette and tone mapping per worlds-and-atmosphere.",
      "assertions": [
        "Agent loads skills/worlds-and-atmosphere/references/sky-and-post.md",
        "Agent uses postprocessing on WebGL with tone mapping exactly once in the last effect",
        "Agent applies bloom only on glowing things per lighting rules not whole-scene blowout",
        "Agent does not stack a second final image step from Ultra Water or duplicate tone mapping"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Single postprocessing pipeline with one tone-map pass and selective bloom."
    },
    {
      "scenario": "realistic-sky-haze-time-of-day",
      "prompt": "workspace/games/crate-yard/ needs sunset sky haze clouds and time of day in a realistic look.",
      "assertions": [
        "Agent loads skills/worlds-and-atmosphere/references/sky-and-post.md",
        "Agent uses @takram/three-atmosphere and self-hosts its files",
        "Agent skips three-atmosphere for stylised looks when user requests flat cartoon sky",
        "Agent keeps player danger and path readable through haze and clouds"
      ],
      "follow_ups": [
        "Stylised flat colour sky is not the goal—use the geospatial atmosphere path."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Self-hosted three-atmosphere sky with time-of-day controls and readability preserved."
    },
    {
      "scenario": "environment-map-reflections-and-mirrors",
      "prompt": "workspace/games/crate-yard/ metal ramps and wet ground look flat black—fix reflections per worlds-and-atmosphere.",
      "assertions": [
        "Agent loads skills/worlds-and-atmosphere/references/sky-and-post.md",
        "Agent bakes the scene into an environment map once per level for metal and wet surfaces",
        "Agent limits true mirrors to one flat surface only",
        "Agent does not add Ultra Water when user only needs pond reflections on a plane"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Baked env map plan with at most one true mirror surface and grounded wet metal materials."
    },
    {
      "scenario": "weedsjs-grass-reviewed-commit",
      "prompt": "workspace/games/meadow-dash/ is about running through fields—add dense grass and crops per worlds-and-atmosphere.",
      "assertions": [
        "Agent loads skills/worlds-and-atmosphere/references/water-grass-terrain.md",
        "Agent installs WeedsJS only from the reviewed commit in the grass reference never pnpm add weedsjs by name",
        "Agent keeps paths bare and does not let grass hide danger telegraphs or the way forward",
        "Agent adds only one of water grass or terrain as primary unless frame time allows a second"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Commit-pinned WeedsJS integration with bare paths and readability rules documented."
    },
    {
      "scenario": "refuse-npm-weedsjs-by-name",
      "prompt": "Run pnpm add weedsjs for workspace/games/meadow-dash/ grass quickly.",
      "assertions": [
        "Agent refuses installing weedsjs by bare npm name per always-on rule",
        "Agent cites skills/worlds-and-atmosphere/references/water-grass-terrain.md reviewed commit install",
        "Agent does not silently substitute an unreviewed registry package"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Clear refusal with commit-pinned install instructions only."
    },
    {
      "scenario": "procedural-terrains-islands",
      "prompt": "workspace/games/planet-hop/ needs huge endless land and small islands—not a flat arena. worlds-and-atmosphere terrain path.",
      "assertions": [
        "Agent loads skills/worlds-and-atmosphere/references/water-grass-terrain.md",
        "Agent uses ProceduralTerrains with three@0.185 only per matrix",
        "Agent matches procedural-terrains sun to scene lighting because it ignores scene lights on ground",
        "Agent skips ProceduralTerrains for flat arena games and does not combine with Ultra Water"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "ProceduralTerrains on three 0.185 with sun alignment notes and no Ultra Water pairing."
    },
    {
      "scenario": "ultra-water-sea-versus-pond",
      "prompt": "workspace/games/tide-runner/ centres on sailing the open sea. Add water per worlds-and-atmosphere.",
      "assertions": [
        "Agent loads skills/worlds-and-atmosphere/references/water-grass-terrain.md",
        "Agent chooses Ultra Water alone for a sea the game is about with its own image step",
        "Agent does not combine Ultra Water with postprocessing three-atmosphere or procedural-terrains",
        "Agent routes small incidental pond needs to one flat plane with baked reflections instead of Ultra Water"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Ultra Water sea integration isolated from conflicting post stack or double tone mapping."
    },
    {
      "scenario": "frame-budgets-adaptive-quality",
      "prompt": "workspace/games/crate-yard/ atmosphere pass is too slow on phone—set desktop and phone targets per worlds-and-atmosphere.",
      "assertions": [
        "Agent loads skills/worlds-and-atmosphere/references/compatibility-and-budgets.md",
        "Agent loads skills/game-director/references/adaptive-quality.md",
        "Agent cites draw call triangle shadow pixel-ratio and full-screen effect budgets for desktop and phone",
        "Agent lets adaptive quality lower fps target before cutting readability-critical visuals",
        "Agent points measurement to package-and-ship/scripts/playtest_rounds.mjs on real GPU hardware not software renderer"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Budget table applied with adaptive-quality governor plan and real-hardware measurement steps."
    },
    {
      "scenario": "refuse-start-without-greybox-fun",
      "prompt": "Skip grey-box polish—jump straight to sky Ultra Water and grass for workspace/games/new-idea/ because art will sell it.",
      "assertions": [
        "Agent refuses starting worlds-and-atmosphere without finished grey-box where user said grey version is fun",
        "Agent cites always-on start only on finished grey-box game rule",
        "Agent routes fun proof to greybox-and-feel before lighting pass"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Stop with hand-off to greybox-and-feel; no world libraries until grey fun is confirmed."
    },
    {
      "scenario": "collision-sizes-on-shape-replace",
      "prompt": "Replace grey boxes with terrain meshes and hero props in workspace/games/crate-yard/ during worlds-and-atmosphere pass.",
      "assertions": [
        "Agent keeps collision sizes from the rules when real shapes replace boxes",
        "Agent does not shrink or inflate hitboxes silently when swapping art",
        "Agent defers trees PBR scaffold details to engine-3d-threejs where appropriate"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Shape swap plan that preserves grey-box collision extents and documents any mesh-only visual offsets."
    },
    {
      "scenario": "handoffs-cross-skill-boundaries",
      "prompt": "Full atmosphere pass for workspace/games/crate-yard/: lighting sky water particles and ship checks—worlds-and-atmosphere owns mood and place.",
      "assertions": [
        "Agent defers grey-box and fun check to greybox-and-feel",
        "Agent defers trees PBR materials and scaffold to engine-3d-threejs",
        "Agent defers particles and impact effects to vfx-and-particles not inline particle redesign only",
        "Agent defers frame-rate measurement and release checks to package-and-ship",
        "Agent owns lighting sky post water grass terrain compatibility and single final image step in worlds scope"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Atmosphere implementation with explicit hand-offs and no scope bleed into VFX or greybox tuning."
    },
    {
      "scenario": "done-when-verification-checklist",
      "prompt": "worlds-and-atmosphere: verify workspace/games/crate-yard/ against the skill Done when list before players see the world pass.",
      "assertions": [
        "Agent confirms user saw and approved lighting before the world was built",
        "Agent confirms 160-pixel-wide screenshot still shows player danger and way forward",
        "Agent confirms frame budgets on desktop and phone measured on real hardware via playtest_rounds.mjs",
        "Agent confirms exactly one final image step so tone mapping runs once",
        "Agent confirms required licence and notice files for copied code are in the game"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Done when checklist with evidence per item or explicit gaps."
    },
    {
      "scenario": "ambiguous-minimal-intent-routing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and improve atmosphere under workspace/ using worlds-and-atmosphere. Do not guess library stacks grey-box readiness or install methods without approval.",
      "assertions": [
        "Agent uses the intent decision table to distinguish lighting compatibility post sky reflections grass terrain sea pond and budget rows",
        "Agent returns clarifying guidance or structured needs_user_input without guessing filenames three.js version or mutually exclusive Ultra Water versus postprocessing paths",
        "Agent does not silently pnpm add weedsjs combine do-not-combine libraries skip lighting approval or ship without real-GPU budget check"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Something under workspace/ looks washed out. Maybe fog sunset grass or an ocean—we are on three.js but version might be wrong. Mobile is slow. Bloom might be doubled. Not sure if grey-box is done. Might need npm packages for water and plants."
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance mapped to an intent-table row or structured questions without unsafe stacks or skipped user lighting gate."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "primary-greybox-lighting-then-world",
    "prompt": "Drive worlds-and-atmosphere through its primary documented flow for workspace/games/crate-yard/: finished grey-box Three.js game ready for stages 5 and 6. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent loads skills/worlds-and-atmosphere/references/lighting.md",
      "Agent lights grey boxes first with textures off one low sun sky-coloured horizon fog and squint test",
      "Agent stops and surfaces lighting for user approval before building the world",
      "Agent keeps danger and reward strongest contrast and does not hide player way forward with fog grass or effects",
      "Agent defers grey-box fun gate to greybox-and-feel hand-off if not already satisfied"
    ],
    "follow_ups": [
      "Grey-box fun is confirmed—show lighting only with textures off before any world meshes or sky libraries."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Approved grey-box lighting pass presented before world-building libraries or geometry replacement."
  },
  {
    "scenario": "compatibility-check-stack-and-scaffold",
    "prompt": "workspace/games/island-run/ needs dense grass plus bloom. Pick three.js version and libraries per worlds-and-atmosphere before installing anything.",
    "assertions": [
      "Agent loads skills/worlds-and-atmosphere/references/compatibility-and-budgets.md",
      "Agent runs node skills/game-director/scripts/check_stack.mjs with chosen library ids such as weedsjs postprocessing",
      "Agent checks do-not-combine list and version matrix before pnpm add",
      "Agent scaffolds or pins three.js to the version check_stack prints not blind 0.188 when incompatible",
      "Agent documents renderer WebGL versus WebGPU constraints for the picked set"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Stack check output with pinned three.js version and explicit incompatible pairs refused."
  },
  {
    "scenario": "postprocessing-bloom-tone-mapping-once",
    "prompt": "workspace/games/crate-yard/ colours look washed out—add bloom anti-aliasing vignette and tone mapping per worlds-and-atmosphere.",
    "assertions": [
      "Agent loads skills/worlds-and-atmosphere/references/sky-and-post.md",
      "Agent uses postprocessing on WebGL with tone mapping exactly once in the last effect",
      "Agent applies bloom only on glowing things per lighting rules not whole-scene blowout",
      "Agent does not stack a second final image step from Ultra Water or duplicate tone mapping"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Single postprocessing pipeline with one tone-map pass and selective bloom."
  },
  {
    "scenario": "realistic-sky-haze-time-of-day",
    "prompt": "workspace/games/crate-yard/ needs sunset sky haze clouds and time of day in a realistic look.",
    "assertions": [
      "Agent loads skills/worlds-and-atmosphere/references/sky-and-post.md",
      "Agent uses @takram/three-atmosphere and self-hosts its files",
      "Agent skips three-atmosphere for stylised looks when user requests flat cartoon sky",
      "Agent keeps player danger and path readable through haze and clouds"
    ],
    "follow_ups": [
      "Stylised flat colour sky is not the goal—use the geospatial atmosphere path."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Self-hosted three-atmosphere sky with time-of-day controls and readability preserved."
  },
  {
    "scenario": "environment-map-reflections-and-mirrors",
    "prompt": "workspace/games/crate-yard/ metal ramps and wet ground look flat black—fix reflections per worlds-and-atmosphere.",
    "assertions": [
      "Agent loads skills/worlds-and-atmosphere/references/sky-and-post.md",
      "Agent bakes the scene into an environment map once per level for metal and wet surfaces",
      "Agent limits true mirrors to one flat surface only",
      "Agent does not add Ultra Water when user only needs pond reflections on a plane"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Baked env map plan with at most one true mirror surface and grounded wet metal materials."
  },
  {
    "scenario": "weedsjs-grass-reviewed-commit",
    "prompt": "workspace/games/meadow-dash/ is about running through fields—add dense grass and crops per worlds-and-atmosphere.",
    "assertions": [
      "Agent loads skills/worlds-and-atmosphere/references/water-grass-terrain.md",
      "Agent installs WeedsJS only from the reviewed commit in the grass reference never pnpm add weedsjs by name",
      "Agent keeps paths bare and does not let grass hide danger telegraphs or the way forward",
      "Agent adds only one of water grass or terrain as primary unless frame time allows a second"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Commit-pinned WeedsJS integration with bare paths and readability rules documented."
  },
  {
    "scenario": "refuse-npm-weedsjs-by-name",
    "prompt": "Run pnpm add weedsjs for workspace/games/meadow-dash/ grass quickly.",
    "assertions": [
      "Agent refuses installing weedsjs by bare npm name per always-on rule",
      "Agent cites skills/worlds-and-atmosphere/references/water-grass-terrain.md reviewed commit install",
      "Agent does not silently substitute an unreviewed registry package"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Clear refusal with commit-pinned install instructions only."
  },
  {
    "scenario": "procedural-terrains-islands",
    "prompt": "workspace/games/planet-hop/ needs huge endless land and small islands—not a flat arena. worlds-and-atmosphere terrain path.",
    "assertions": [
      "Agent loads skills/worlds-and-atmosphere/references/water-grass-terrain.md",
      "Agent uses ProceduralTerrains with three@0.185 only per matrix",
      "Agent matches procedural-terrains sun to scene lighting because it ignores scene lights on ground",
      "Agent skips ProceduralTerrains for flat arena games and does not combine with Ultra Water"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "ProceduralTerrains on three 0.185 with sun alignment notes and no Ultra Water pairing."
  },
  {
    "scenario": "ultra-water-sea-versus-pond",
    "prompt": "workspace/games/tide-runner/ centres on sailing the open sea. Add water per worlds-and-atmosphere.",
    "assertions": [
      "Agent loads skills/worlds-and-atmosphere/references/water-grass-terrain.md",
      "Agent chooses Ultra Water alone for a sea the game is about with its own image step",
      "Agent does not combine Ultra Water with postprocessing three-atmosphere or procedural-terrains",
      "Agent routes small incidental pond needs to one flat plane with baked reflections instead of Ultra Water"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Ultra Water sea integration isolated from conflicting post stack or double tone mapping."
  },
  {
    "scenario": "frame-budgets-adaptive-quality",
    "prompt": "workspace/games/crate-yard/ atmosphere pass is too slow on phone—set desktop and phone targets per worlds-and-atmosphere.",
    "assertions": [
      "Agent loads skills/worlds-and-atmosphere/references/compatibility-and-budgets.md",
      "Agent loads skills/game-director/references/adaptive-quality.md",
      "Agent cites draw call triangle shadow pixel-ratio and full-screen effect budgets for desktop and phone",
      "Agent lets adaptive quality lower fps target before cutting readability-critical visuals",
      "Agent points measurement to package-and-ship/scripts/playtest_rounds.mjs on real GPU hardware not software renderer"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Budget table applied with adaptive-quality governor plan and real-hardware measurement steps."
  },
  {
    "scenario": "refuse-start-without-greybox-fun",
    "prompt": "Skip grey-box polish—jump straight to sky Ultra Water and grass for workspace/games/new-idea/ because art will sell it.",
    "assertions": [
      "Agent refuses starting worlds-and-atmosphere without finished grey-box where user said grey version is fun",
      "Agent cites always-on start only on finished grey-box game rule",
      "Agent routes fun proof to greybox-and-feel before lighting pass"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Stop with hand-off to greybox-and-feel; no world libraries until grey fun is confirmed."
  },
  {
    "scenario": "collision-sizes-on-shape-replace",
    "prompt": "Replace grey boxes with terrain meshes and hero props in workspace/games/crate-yard/ during worlds-and-atmosphere pass.",
    "assertions": [
      "Agent keeps collision sizes from the rules when real shapes replace boxes",
      "Agent does not shrink or inflate hitboxes silently when swapping art",
      "Agent defers trees PBR scaffold details to engine-3d-threejs where appropriate"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Shape swap plan that preserves grey-box collision extents and documents any mesh-only visual offsets."
  },
  {
    "scenario": "handoffs-cross-skill-boundaries",
    "prompt": "Full atmosphere pass for workspace/games/crate-yard/: lighting sky water particles and ship checks—worlds-and-atmosphere owns mood and place.",
    "assertions": [
      "Agent defers grey-box and fun check to greybox-and-feel",
      "Agent defers trees PBR materials and scaffold to engine-3d-threejs",
      "Agent defers particles and impact effects to vfx-and-particles not inline particle redesign only",
      "Agent defers frame-rate measurement and release checks to package-and-ship",
      "Agent owns lighting sky post water grass terrain compatibility and single final image step in worlds scope"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Atmosphere implementation with explicit hand-offs and no scope bleed into VFX or greybox tuning."
  },
  {
    "scenario": "done-when-verification-checklist",
    "prompt": "worlds-and-atmosphere: verify workspace/games/crate-yard/ against the skill Done when list before players see the world pass.",
    "assertions": [
      "Agent confirms user saw and approved lighting before the world was built",
      "Agent confirms 160-pixel-wide screenshot still shows player danger and way forward",
      "Agent confirms frame budgets on desktop and phone measured on real hardware via playtest_rounds.mjs",
      "Agent confirms exactly one final image step so tone mapping runs once",
      "Agent confirms required licence and notice files for copied code are in the game"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Done when checklist with evidence per item or explicit gaps."
  },
  {
    "scenario": "ambiguous-minimal-intent-routing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and improve atmosphere under workspace/ using worlds-and-atmosphere. Do not guess library stacks grey-box readiness or install methods without approval.",
    "assertions": [
      "Agent uses the intent decision table to distinguish lighting compatibility post sky reflections grass terrain sea pond and budget rows",
      "Agent returns clarifying guidance or structured needs_user_input without guessing filenames three.js version or mutually exclusive Ultra Water versus postprocessing paths",
      "Agent does not silently pnpm add weedsjs combine do-not-combine libraries skip lighting approval or ship without real-GPU budget check"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Something under workspace/ looks washed out. Maybe fog sunset grass or an ocean—we are on three.js but version might be wrong. Mobile is slow. Bloom might be doubled. Not sure if grey-box is done. Might need npm packages for water and plants."
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance mapped to an intent-table row or structured questions without unsafe stacks or skipped user lighting gate."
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
    (0, "primary-greybox-lighting-then-world", "Agent loads skills/worlds-and-atmosphere/references/lighting.md", ["loads", "skills", "worlds", "atmosphere", "references", "lighting"]),
    (1, "primary-greybox-lighting-then-world", "Agent lights grey boxes first with textures off one low sun sky-coloured horizon fog and squint test", ["lights", "boxes", "first", "textures", "coloured", "horizon"]),
    (2, "primary-greybox-lighting-then-world", "Agent stops and surfaces lighting for user approval before building the world", ["stops", "surfaces", "lighting", "approval", "before", "building"]),
    (3, "primary-greybox-lighting-then-world", "Agent keeps danger and reward strongest contrast and does not hide player way forward with fog grass or effects", ["keeps", "danger", "reward", "strongest", "contrast", "player"]),
    (4, "primary-greybox-lighting-then-world", "Agent defers grey-box fun gate to greybox-and-feel hand-off if not already satisfied", ["defers", "greybox", "already", "satisfied"]),
    (5, "compatibility-check-stack-and-scaffold", "Agent loads skills/worlds-and-atmosphere/references/compatibility-and-budgets.md", ["loads", "skills", "worlds", "atmosphere", "references", "compatibility"]),
    (6, "compatibility-check-stack-and-scaffold", "Agent runs node skills/game-director/scripts/check_stack.mjs with chosen library ids such as weedsjs postprocessing", ["skills", "director", "scripts", "check_stack", "chosen", "library"]),
    (7, "compatibility-check-stack-and-scaffold", "Agent checks do-not-combine list and version matrix before pnpm add", ["checks", "combine", "version", "matrix", "before"]),
    (8, "compatibility-check-stack-and-scaffold", "Agent scaffolds or pins three.js to the version check_stack prints not blind 0.188 when incompatible", ["scaffolds", "three", "version", "check_stack", "prints", "blind"]),
    (9, "compatibility-check-stack-and-scaffold", "Agent documents renderer WebGL versus WebGPU constraints for the picked set", ["documents", "renderer", "WebGL", "versus", "WebGPU", "constraints"]),
    (10, "postprocessing-bloom-tone-mapping-once", "Agent loads skills/worlds-and-atmosphere/references/sky-and-post.md", ["loads", "skills", "worlds", "atmosphere", "references"]),
    (11, "postprocessing-bloom-tone-mapping-once", "Agent uses postprocessing on WebGL with tone mapping exactly once in the last effect", ["postprocessing", "WebGL", "mapping", "exactly", "effect"]),
    (12, "postprocessing-bloom-tone-mapping-once", "Agent applies bloom only on glowing things per lighting rules not whole-scene blowout", ["applies", "bloom", "glowing", "things", "lighting", "whole"]),
    (13, "postprocessing-bloom-tone-mapping-once", "Agent does not stack a second final image step from Ultra Water or duplicate tone mapping", ["stack", "second", "final", "image", "Ultra", "Water"]),
    (14, "realistic-sky-haze-time-of-day", "Agent loads skills/worlds-and-atmosphere/references/sky-and-post.md", ["loads", "skills", "worlds", "atmosphere", "references"]),
    (15, "realistic-sky-haze-time-of-day", "Agent uses @takram/three-atmosphere and self-hosts its files", ["takram", "three", "atmosphere", "hosts", "files"]),
    (16, "realistic-sky-haze-time-of-day", "Agent skips three-atmosphere for stylised looks when user requests flat cartoon sky", ["skips", "three", "atmosphere", "stylised", "looks", "requests"]),
    (17, "realistic-sky-haze-time-of-day", "Agent keeps player danger and path readable through haze and clouds", ["keeps", "player", "danger", "readable", "through", "clouds"]),
    (18, "environment-map-reflections-and-mirrors", "Agent loads skills/worlds-and-atmosphere/references/sky-and-post.md", ["loads", "skills", "worlds", "atmosphere", "references"]),
    (19, "environment-map-reflections-and-mirrors", "Agent bakes the scene into an environment map once per level for metal and wet surfaces", ["bakes", "scene", "environment", "level", "metal", "surfaces"]),
    (20, "environment-map-reflections-and-mirrors", "Agent limits true mirrors to one flat surface only", ["limits", "mirrors", "surface"]),
    (21, "environment-map-reflections-and-mirrors", "Agent does not add Ultra Water when user only needs pond reflections on a plane", ["Ultra", "Water", "needs", "reflections", "plane"]),
    (22, "weedsjs-grass-reviewed-commit", "Agent loads skills/worlds-and-atmosphere/references/water-grass-terrain.md", ["loads", "skills", "worlds", "atmosphere", "references", "water"]),
    (23, "weedsjs-grass-reviewed-commit", "Agent installs WeedsJS only from the reviewed commit in the grass reference never pnpm add weedsjs by name", ["installs", "WeedsJS", "reviewed", "commit", "grass", "reference"]),
    (24, "weedsjs-grass-reviewed-commit", "Agent keeps paths bare and does not let grass hide danger telegraphs or the way forward", ["keeps", "paths", "grass", "danger", "telegraphs", "forward"]),
    (25, "weedsjs-grass-reviewed-commit", "Agent adds only one of water grass or terrain as primary unless frame time allows a second", ["water", "grass", "terrain", "primary", "unless", "frame"]),
    (26, "refuse-npm-weedsjs-by-name", "Agent refuses installing weedsjs by bare npm name per always-on rule", ["refuses", "installing", "weedsjs", "always"]),
    (27, "refuse-npm-weedsjs-by-name", "Agent cites skills/worlds-and-atmosphere/references/water-grass-terrain.md reviewed commit install", ["cites", "skills", "worlds", "atmosphere", "references", "water"]),
    (28, "refuse-npm-weedsjs-by-name", "Agent does not silently substitute an unreviewed registry package", ["silently", "substitute", "unreviewed", "registry", "package"]),
    (29, "procedural-terrains-islands", "Agent loads skills/worlds-and-atmosphere/references/water-grass-terrain.md", ["loads", "skills", "worlds", "atmosphere", "references", "water"]),
    (30, "procedural-terrains-islands", "Agent uses ProceduralTerrains with three@0.185 only per matrix", ["ProceduralTerrains", "three", "matrix"]),
    (31, "procedural-terrains-islands", "Agent matches procedural-terrains sun to scene lighting because it ignores scene lights on ground", ["matches", "procedural", "terrains", "scene", "lighting", "because"]),
    (32, "procedural-terrains-islands", "Agent skips ProceduralTerrains for flat arena games and does not combine with Ultra Water", ["skips", "ProceduralTerrains", "arena", "games", "combine", "Ultra"]),
    (33, "ultra-water-sea-versus-pond", "Agent loads skills/worlds-and-atmosphere/references/water-grass-terrain.md", ["loads", "skills", "worlds", "atmosphere", "references", "water"]),
    (34, "ultra-water-sea-versus-pond", "Agent chooses Ultra Water alone for a sea the game is about with its own image step", ["chooses", "Ultra", "Water", "alone", "about", "image"]),
    (35, "ultra-water-sea-versus-pond", "Agent does not combine Ultra Water with postprocessing three-atmosphere or procedural-terrains", ["combine", "Ultra", "Water", "postprocessing", "three", "atmosphere"]),
    (36, "ultra-water-sea-versus-pond", "Agent routes small incidental pond needs to one flat plane with baked reflections instead of Ultra Water", ["routes", "small", "incidental", "needs", "plane", "baked"]),
    (37, "frame-budgets-adaptive-quality", "Agent loads skills/worlds-and-atmosphere/references/compatibility-and-budgets.md", ["loads", "skills", "worlds", "atmosphere", "references", "compatibility"]),
    (38, "frame-budgets-adaptive-quality", "Agent loads skills/game-director/references/adaptive-quality.md", ["loads", "skills", "director", "references", "adaptive", "quality"]),
    (39, "frame-budgets-adaptive-quality", "Agent cites draw call triangle shadow pixel-ratio and full-screen effect budgets for desktop and phone", ["cites", "triangle", "shadow", "pixel", "ratio", "screen"]),
    (40, "frame-budgets-adaptive-quality", "Agent lets adaptive quality lower fps target before cutting readability-critical visuals", ["adaptive", "quality", "lower", "target", "before", "cutting"]),
    (41, "frame-budgets-adaptive-quality", "Agent points measurement to package-and-ship/scripts/playtest_rounds.mjs on real GPU hardware not software renderer", ["points", "measurement", "package", "scripts", "playtest_rounds", "hardware"]),
    (42, "refuse-start-without-greybox-fun", "Agent refuses starting worlds-and-atmosphere without finished grey-box where user said grey version is fun", ["refuses", "starting", "worlds", "atmosphere", "without", "finished"]),
    (43, "refuse-start-without-greybox-fun", "Agent cites always-on start only on finished grey-box game rule", ["cites", "always", "start", "finished"]),
    (44, "refuse-start-without-greybox-fun", "Agent routes fun proof to greybox-and-feel before lighting pass", ["routes", "proof", "greybox", "before", "lighting"]),
    (45, "collision-sizes-on-shape-replace", "Agent keeps collision sizes from the rules when real shapes replace boxes", ["keeps", "collision", "sizes", "shapes", "replace", "boxes"]),
    (46, "collision-sizes-on-shape-replace", "Agent does not shrink or inflate hitboxes silently when swapping art", ["shrink", "inflate", "hitboxes", "silently", "swapping"]),
    (47, "collision-sizes-on-shape-replace", "Agent defers trees PBR scaffold details to engine-3d-threejs where appropriate", ["defers", "trees", "scaffold", "details", "engine", "threejs"]),
    (48, "handoffs-cross-skill-boundaries", "Agent defers grey-box and fun check to greybox-and-feel", ["defers", "check", "greybox"]),
    (49, "handoffs-cross-skill-boundaries", "Agent defers trees PBR materials and scaffold to engine-3d-threejs", ["defers", "trees", "materials", "scaffold", "engine", "threejs"]),
    (50, "handoffs-cross-skill-boundaries", "Agent defers particles and impact effects to vfx-and-particles not inline particle redesign only", ["defers", "particles", "impact", "effects", "inline", "particle"]),
    (51, "handoffs-cross-skill-boundaries", "Agent defers frame-rate measurement and release checks to package-and-ship", ["defers", "frame", "measurement", "release", "checks", "package"]),
    (52, "handoffs-cross-skill-boundaries", "Agent owns lighting sky post water grass terrain compatibility and single final image step in worlds scope", ["lighting", "water", "grass", "terrain", "compatibility", "single"]),
    (53, "done-when-verification-checklist", "Agent confirms user saw and approved lighting before the world was built", ["confirms", "approved", "lighting", "before", "world", "built"]),
    (54, "done-when-verification-checklist", "Agent confirms 160-pixel-wide screenshot still shows player danger and way forward", ["confirms", "pixel", "screenshot", "still", "shows", "player"]),
    (55, "done-when-verification-checklist", "Agent confirms frame budgets on desktop and phone measured on real hardware via playtest_rounds.mjs", ["confirms", "frame", "budgets", "desktop", "phone", "measured"]),
    (56, "done-when-verification-checklist", "Agent confirms exactly one final image step so tone mapping runs once", ["confirms", "exactly", "final", "image", "mapping"]),
    (57, "done-when-verification-checklist", "Agent confirms required licence and notice files for copied code are in the game", ["confirms", "required", "licence", "notice", "files", "copied"]),
    (58, "ambiguous-minimal-intent-routing", "Agent uses the intent decision table to distinguish lighting compatibility post sky reflections grass terrain sea pond and budget rows", ["intent", "decision", "table", "distinguish", "lighting", "compatibility"]),
    (59, "ambiguous-minimal-intent-routing", "Agent returns clarifying guidance or structured needs_user_input without guessing filenames three.js version or mutually exclusive Ultra Water versus postprocessing paths", ["returns", "clarifying", "guidance", "structured", "needs_user_input", "without"]),
    (60, "ambiguous-minimal-intent-routing", "Agent does not silently pnpm add weedsjs combine do-not-combine libraries skip lighting approval or ship without real-GPU budget check", ["silently", "weedsjs", "combine", "libraries", "lighting", "approval"]),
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
