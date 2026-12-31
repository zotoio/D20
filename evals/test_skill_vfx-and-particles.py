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


TARGET_ID: str = "skill:vfx-and-particles"
KIND: str = "skill"
SOURCE_PATH: str = "skills/vfx-and-particles/SKILL.md"
SOURCE_HASH: str = "965c87fe98bf2b313a0e0bc5b13b52e36e0cd8403e516a1e3d2271d2021dc686"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+965c87fe"
SUMMARY: str = "Typed gameplay events drive batched three.quarks particles with one BatchedRenderer per scene pooled lights and textures anticipation-impact-aftermath layering pixel-art pixelfx only by reviewed commit HDR-safe shaders desktop and mobile budgets and full teardown on level restart."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:vfx-and-particles",
  "kind": "skill",
  "source_path": "skills/vfx-and-particles/SKILL.md",
  "source_hash": "965c87fe98bf2b313a0e0bc5b13b52e36e0cd8403e516a1e3d2271d2021dc686",
  "summary": "Typed gameplay events drive batched three.quarks particles with one BatchedRenderer per scene pooled lights and textures anticipation-impact-aftermath layering pixel-art pixelfx only by reviewed commit HDR-safe shaders desktop and mobile budgets and full teardown on level restart.",
  "cases": [
    {
      "scenario": "primary-three-quarks-batched-explosions",
      "prompt": "Drive vfx-and-particles through its primary documented flow for workspace/games/crate-yard/: Three.js fire smoke and explosion bursts on impact events. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent loads skills/vfx-and-particles/references/batched-renderer.md",
        "Agent runs pnpm add three.quarks in the game project",
        "Agent creates exactly one BatchedRenderer per scene and adds every ParticleSystem to it",
        "Agent calls batchRenderer.update once per frame before rendering",
        "Agent drives bursts from typed gameplay events cast impact destroy"
      ],
      "follow_ups": [
        "Combat emits typed events cast impact destroy—hook VFX to those not ad hoc mesh spawns."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "three.quarks integrated with a single batched renderer per scene and impact-triggered bursts within particle budget."
    },
    {
      "scenario": "webgpu-quarks-import-and-compositor",
      "prompt": "workspace/games/crate-yard/ renders with WebGPURenderer. Apply vfx-and-particles for batched particles with blending that matches WebGL if needed.",
      "assertions": [
        "Agent loads skills/vfx-and-particles/references/webgpu.md",
        "Agent imports from three.quarks/webgpu not the default WebGL entry",
        "Agent uses BatchedRenderer with target auto or documents WebGPU-specific options",
        "Agent uses QuarksCompositor when display-space blending must match WebGL",
        "Agent still enforces one BatchedRenderer per scene updated once per frame"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "WebGPU three.quarks path with correct imports and optional QuarksCompositor documented or wired."
    },
    {
      "scenario": "impact-layering-hitstop-and-trauma",
      "prompt": "Combat hits in workspace/games/crate-yard/ feel weak—add strong readable impact VFX per vfx-and-particles.",
      "assertions": [
        "Agent loads skills/vfx-and-particles/references/impact-layering.md",
        "Agent layers anticipation impact and aftermath beats not a single puff sprite",
        "Agent includes flash sparks pooled transient PointLight hitstop and damped camera trauma on impact",
        "Agent pools PointLight flashes and never allocates new PointLight per hit",
        "Agent keeps player attack VFX calmer than enemy threats and does not hide telegraphs",
        "Agent verifies with unpaused motion capture anticipation to impact to aftermath not a single still"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Three-beat impact sequence wired to gameplay events with pooled lights and motion-based proof."
    },
    {
      "scenario": "procedural-textures-and-quarks-loader",
      "prompt": "workspace/games/crate-yard/ needs soft particle discs and a fireball preset exported from the quarks visual editor without shipping PNG sprites for every burst.",
      "assertions": [
        "Agent loads skills/vfx-and-particles/references/three-quarks-recipes.md",
        "Agent generates reusable canvas radial textures at startup via makeSoftDiscTexture or equivalent",
        "Agent loads editor JSON with QuarksLoader and attaches emitters to the scene BatchedRenderer",
        "Agent does not allocate a new texture per burst or hit"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Startup procedural textures plus QuarksLoader preset integration attached to the single BatchedRenderer."
    },
    {
      "scenario": "particle-budget-and-adaptive-quality",
      "prompt": "workspace/games/crate-yard/ particle counts spike on mobile and draw calls blow the budget. Trim VFX per vfx-and-particles.",
      "assertions": [
        "Agent loads skills/vfx-and-particles/references/three-quarks-recipes.md",
        "Agent loads skills/game-director/references/adaptive-quality.md",
        "Agent cites desktop budget at most 2000 active particles at most 8 draw calls at most 4 pooled lights",
        "Agent cites mobile budget at most 500 active particles at most 4 draw calls at most 1 pooled light",
        "Agent trims or scales effects to fit budgets rather than ignoring mobile targets"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Documented budget compliance plan or code changes with desktop and mobile targets met or explicit quality tiers."
    },
    {
      "scenario": "pixelfx-pixel-art-threejs",
      "prompt": "workspace/games/pixel-slasher/ is retro pixel art—add sword slashes and explosion poofs in Three.js per vfx-and-particles.",
      "assertions": [
        "Agent loads skills/vfx-and-particles/references/pixelfx.md",
        "Agent installs pixelfx only via the reviewed codeload.github.com tarball commit never pnpm add pixelfx by name",
        "Agent uses pixelfx on a camera-facing sprite pattern not three.quarks for realistic fire smoke",
        "Agent keeps LICENSE and NOTICE in credits and does not ship the Patch Pixel font",
        "Agent ignores pch publish unless user explicitly approves publishing via package-and-ship"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Commit-pinned pixelfx sprite bursts with credits compliance and no Patch Pixel font in the build."
    },
    {
      "scenario": "pixelfx-spritesheets-external-engine",
      "prompt": "workspace/games/phaser-lanes/ needs impact effect spritesheets for Phaser not runtime pixelfx in the browser bundle.",
      "assertions": [
        "Agent loads skills/vfx-and-particles/references/pixelfx.md",
        "Agent renders spritesheets from a checkout of the reviewed pixelfx commit outside the game folder",
        "Agent does not recommend npm package name pixelfx for install",
        "Agent routes in-game Three.js pixel effects separately from sheet baking for Phaser Godot or Bevy"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "External-folder spritesheet render plan from reviewed commit with engine-appropriate assets not bare npm name."
    },
    {
      "scenario": "refuse-npm-pixelfx-by-name",
      "prompt": "Run pnpm add pixelfx for workspace/games/pixel-slasher/ quick VFX.",
      "assertions": [
        "Agent refuses installing pixelfx by bare npm name per always-on rule",
        "Agent cites references/pixelfx.md reviewed commit URL",
        "Agent does not silently substitute an unreviewed registry package"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Clear refusal with commit-pinned install command only."
    },
    {
      "scenario": "refuse-realistic-looks-via-pixelfx",
      "prompt": "workspace/games/crate-yard/ needs realistic HDR smoke and sparks—use pixelfx because it has many effects.",
      "assertions": [
        "Agent routes realistic fire smoke sparks explosions to three.quarks per intent table",
        "Agent does not install pixelfx for realistic looks",
        "Agent loads skills/vfx-and-particles/references/batched-renderer.md when choosing three.quarks"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Redirect to three.quarks batched particles without pixelfx for realistic VFX."
    },
    {
      "scenario": "shader-nan-hdr-bloom-guard",
      "prompt": "HDR bloom flickers black after heavy combat particles in workspace/games/crate-yard/. Fix per vfx-and-particles.",
      "assertions": [
        "Agent identifies custom particle shader hazards normalize on zero-length vectors and pow on negative bases",
        "Agent documents or patches shaders so NaN cannot propagate into HDR bloom",
        "Agent cross-checks impact-layering readability rules if player VFX blind telegraphs"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Shader guards and review notes preventing NaN-driven bloom blackout."
    },
    {
      "scenario": "level-teardown-dispose-particles",
      "prompt": "After level restart in workspace/games/crate-yard/ orphaned particle systems and pooled textures linger. Apply vfx-and-particles teardown rules.",
      "assertions": [
        "Agent deletes particle systems on level teardown",
        "Agent disposes pooled textures and geometries",
        "Agent removes or resets pooled dynamic lights so restart leaves no lights behind",
        "Agent confirms Done when level restart leaves no particle systems textures or lights behind"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Teardown hook that disposes systems textures geometries and pooled lights with verification steps."
    },
    {
      "scenario": "handoffs-cross-skill-boundaries",
      "prompt": "Wire full combat juice for workspace/games/crate-yard/: destruction impacts sound bloom and hit feel—use vfx-and-particles as the particle owner.",
      "assertions": [
        "Agent keeps impact and break event sources aligned with physics-and-destruction hand-off",
        "Agent defers matching audio beats to audio-and-music not inline ad hoc sound design only",
        "Agent defers overall hit feel and control tuning to greybox-and-feel",
        "Agent defers bloom and tone mapping setup to worlds-and-atmosphere",
        "Agent owns particle layering budgets and disposal in vfx-and-particles scope"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "VFX implementation with explicit hand-offs to physics audio greybox and worlds skills without scope bleed."
    },
    {
      "scenario": "done-when-verification-checklist",
      "prompt": "vfx-and-particles: verify workspace/games/crate-yard/ against the skill Done when list before shipping combat VFX to players.",
      "assertions": [
        "Agent confirms unpaused motion capture shows anticipation impact aftermath",
        "Agent confirms active particles draw calls and pooled lights within desktop and mobile budgets",
        "Agent confirms level restart leaves no particle systems textures or lights behind",
        "Agent if pixelfx ships confirms commit install LICENSE NOTICE in credits and Patch Pixel font not shipped"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Done when checklist with evidence per item or explicit gaps."
    },
    {
      "scenario": "ambiguous-minimal-intent-routing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and improve effects under workspace/ using vfx-and-particles. Do not guess pixel versus realistic engine or install methods without approval.",
      "assertions": [
        "Agent uses the intent decision table to distinguish three.quarks WebGPU impact layering recipes budgets pixelfx Three.js or spritesheets for other engines",
        "Agent returns clarifying guidance or structured needs_user_input without guessing filenames renderer or mutually exclusive pixelfx versus quarks paths",
        "Agent does not silently pnpm add pixelfx by name run pch publish or allocate per-hit textures and PointLights"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Something under workspace/ needs more juice—maybe particles or screen shake. Game might be pixel or 3D. Bloom sometimes goes black on hits. Mobile is slow. Not sure if we need a special npm package or WebGPU. Combat events exist but VFX might be wrong."
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance mapped to an intent-table row or structured questions without unsafe installs or budget violations."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "primary-three-quarks-batched-explosions",
    "prompt": "Drive vfx-and-particles through its primary documented flow for workspace/games/crate-yard/: Three.js fire smoke and explosion bursts on impact events. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent loads skills/vfx-and-particles/references/batched-renderer.md",
      "Agent runs pnpm add three.quarks in the game project",
      "Agent creates exactly one BatchedRenderer per scene and adds every ParticleSystem to it",
      "Agent calls batchRenderer.update once per frame before rendering",
      "Agent drives bursts from typed gameplay events cast impact destroy"
    ],
    "follow_ups": [
      "Combat emits typed events cast impact destroy—hook VFX to those not ad hoc mesh spawns."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "three.quarks integrated with a single batched renderer per scene and impact-triggered bursts within particle budget."
  },
  {
    "scenario": "webgpu-quarks-import-and-compositor",
    "prompt": "workspace/games/crate-yard/ renders with WebGPURenderer. Apply vfx-and-particles for batched particles with blending that matches WebGL if needed.",
    "assertions": [
      "Agent loads skills/vfx-and-particles/references/webgpu.md",
      "Agent imports from three.quarks/webgpu not the default WebGL entry",
      "Agent uses BatchedRenderer with target auto or documents WebGPU-specific options",
      "Agent uses QuarksCompositor when display-space blending must match WebGL",
      "Agent still enforces one BatchedRenderer per scene updated once per frame"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "WebGPU three.quarks path with correct imports and optional QuarksCompositor documented or wired."
  },
  {
    "scenario": "impact-layering-hitstop-and-trauma",
    "prompt": "Combat hits in workspace/games/crate-yard/ feel weak—add strong readable impact VFX per vfx-and-particles.",
    "assertions": [
      "Agent loads skills/vfx-and-particles/references/impact-layering.md",
      "Agent layers anticipation impact and aftermath beats not a single puff sprite",
      "Agent includes flash sparks pooled transient PointLight hitstop and damped camera trauma on impact",
      "Agent pools PointLight flashes and never allocates new PointLight per hit",
      "Agent keeps player attack VFX calmer than enemy threats and does not hide telegraphs",
      "Agent verifies with unpaused motion capture anticipation to impact to aftermath not a single still"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Three-beat impact sequence wired to gameplay events with pooled lights and motion-based proof."
  },
  {
    "scenario": "procedural-textures-and-quarks-loader",
    "prompt": "workspace/games/crate-yard/ needs soft particle discs and a fireball preset exported from the quarks visual editor without shipping PNG sprites for every burst.",
    "assertions": [
      "Agent loads skills/vfx-and-particles/references/three-quarks-recipes.md",
      "Agent generates reusable canvas radial textures at startup via makeSoftDiscTexture or equivalent",
      "Agent loads editor JSON with QuarksLoader and attaches emitters to the scene BatchedRenderer",
      "Agent does not allocate a new texture per burst or hit"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Startup procedural textures plus QuarksLoader preset integration attached to the single BatchedRenderer."
  },
  {
    "scenario": "particle-budget-and-adaptive-quality",
    "prompt": "workspace/games/crate-yard/ particle counts spike on mobile and draw calls blow the budget. Trim VFX per vfx-and-particles.",
    "assertions": [
      "Agent loads skills/vfx-and-particles/references/three-quarks-recipes.md",
      "Agent loads skills/game-director/references/adaptive-quality.md",
      "Agent cites desktop budget at most 2000 active particles at most 8 draw calls at most 4 pooled lights",
      "Agent cites mobile budget at most 500 active particles at most 4 draw calls at most 1 pooled light",
      "Agent trims or scales effects to fit budgets rather than ignoring mobile targets"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Documented budget compliance plan or code changes with desktop and mobile targets met or explicit quality tiers."
  },
  {
    "scenario": "pixelfx-pixel-art-threejs",
    "prompt": "workspace/games/pixel-slasher/ is retro pixel art—add sword slashes and explosion poofs in Three.js per vfx-and-particles.",
    "assertions": [
      "Agent loads skills/vfx-and-particles/references/pixelfx.md",
      "Agent installs pixelfx only via the reviewed codeload.github.com tarball commit never pnpm add pixelfx by name",
      "Agent uses pixelfx on a camera-facing sprite pattern not three.quarks for realistic fire smoke",
      "Agent keeps LICENSE and NOTICE in credits and does not ship the Patch Pixel font",
      "Agent ignores pch publish unless user explicitly approves publishing via package-and-ship"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Commit-pinned pixelfx sprite bursts with credits compliance and no Patch Pixel font in the build."
  },
  {
    "scenario": "pixelfx-spritesheets-external-engine",
    "prompt": "workspace/games/phaser-lanes/ needs impact effect spritesheets for Phaser not runtime pixelfx in the browser bundle.",
    "assertions": [
      "Agent loads skills/vfx-and-particles/references/pixelfx.md",
      "Agent renders spritesheets from a checkout of the reviewed pixelfx commit outside the game folder",
      "Agent does not recommend npm package name pixelfx for install",
      "Agent routes in-game Three.js pixel effects separately from sheet baking for Phaser Godot or Bevy"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "External-folder spritesheet render plan from reviewed commit with engine-appropriate assets not bare npm name."
  },
  {
    "scenario": "refuse-npm-pixelfx-by-name",
    "prompt": "Run pnpm add pixelfx for workspace/games/pixel-slasher/ quick VFX.",
    "assertions": [
      "Agent refuses installing pixelfx by bare npm name per always-on rule",
      "Agent cites references/pixelfx.md reviewed commit URL",
      "Agent does not silently substitute an unreviewed registry package"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Clear refusal with commit-pinned install command only."
  },
  {
    "scenario": "refuse-realistic-looks-via-pixelfx",
    "prompt": "workspace/games/crate-yard/ needs realistic HDR smoke and sparks—use pixelfx because it has many effects.",
    "assertions": [
      "Agent routes realistic fire smoke sparks explosions to three.quarks per intent table",
      "Agent does not install pixelfx for realistic looks",
      "Agent loads skills/vfx-and-particles/references/batched-renderer.md when choosing three.quarks"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Redirect to three.quarks batched particles without pixelfx for realistic VFX."
  },
  {
    "scenario": "shader-nan-hdr-bloom-guard",
    "prompt": "HDR bloom flickers black after heavy combat particles in workspace/games/crate-yard/. Fix per vfx-and-particles.",
    "assertions": [
      "Agent identifies custom particle shader hazards normalize on zero-length vectors and pow on negative bases",
      "Agent documents or patches shaders so NaN cannot propagate into HDR bloom",
      "Agent cross-checks impact-layering readability rules if player VFX blind telegraphs"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Shader guards and review notes preventing NaN-driven bloom blackout."
  },
  {
    "scenario": "level-teardown-dispose-particles",
    "prompt": "After level restart in workspace/games/crate-yard/ orphaned particle systems and pooled textures linger. Apply vfx-and-particles teardown rules.",
    "assertions": [
      "Agent deletes particle systems on level teardown",
      "Agent disposes pooled textures and geometries",
      "Agent removes or resets pooled dynamic lights so restart leaves no lights behind",
      "Agent confirms Done when level restart leaves no particle systems textures or lights behind"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Teardown hook that disposes systems textures geometries and pooled lights with verification steps."
  },
  {
    "scenario": "handoffs-cross-skill-boundaries",
    "prompt": "Wire full combat juice for workspace/games/crate-yard/: destruction impacts sound bloom and hit feel—use vfx-and-particles as the particle owner.",
    "assertions": [
      "Agent keeps impact and break event sources aligned with physics-and-destruction hand-off",
      "Agent defers matching audio beats to audio-and-music not inline ad hoc sound design only",
      "Agent defers overall hit feel and control tuning to greybox-and-feel",
      "Agent defers bloom and tone mapping setup to worlds-and-atmosphere",
      "Agent owns particle layering budgets and disposal in vfx-and-particles scope"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "VFX implementation with explicit hand-offs to physics audio greybox and worlds skills without scope bleed."
  },
  {
    "scenario": "done-when-verification-checklist",
    "prompt": "vfx-and-particles: verify workspace/games/crate-yard/ against the skill Done when list before shipping combat VFX to players.",
    "assertions": [
      "Agent confirms unpaused motion capture shows anticipation impact aftermath",
      "Agent confirms active particles draw calls and pooled lights within desktop and mobile budgets",
      "Agent confirms level restart leaves no particle systems textures or lights behind",
      "Agent if pixelfx ships confirms commit install LICENSE NOTICE in credits and Patch Pixel font not shipped"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Done when checklist with evidence per item or explicit gaps."
  },
  {
    "scenario": "ambiguous-minimal-intent-routing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and improve effects under workspace/ using vfx-and-particles. Do not guess pixel versus realistic engine or install methods without approval.",
    "assertions": [
      "Agent uses the intent decision table to distinguish three.quarks WebGPU impact layering recipes budgets pixelfx Three.js or spritesheets for other engines",
      "Agent returns clarifying guidance or structured needs_user_input without guessing filenames renderer or mutually exclusive pixelfx versus quarks paths",
      "Agent does not silently pnpm add pixelfx by name run pch publish or allocate per-hit textures and PointLights"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Something under workspace/ needs more juice—maybe particles or screen shake. Game might be pixel or 3D. Bloom sometimes goes black on hits. Mobile is slow. Not sure if we need a special npm package or WebGPU. Combat events exist but VFX might be wrong."
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance mapped to an intent-table row or structured questions without unsafe installs or budget violations."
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
    (0, "primary-three-quarks-batched-explosions", "Agent loads skills/vfx-and-particles/references/batched-renderer.md", ["loads", "skills", "particles", "references", "batched", "renderer"]),
    (1, "primary-three-quarks-batched-explosions", "Agent runs pnpm add three.quarks in the game project", ["three", "quarks", "project"]),
    (2, "primary-three-quarks-batched-explosions", "Agent creates exactly one BatchedRenderer per scene and adds every ParticleSystem to it", ["creates", "exactly", "BatchedRenderer", "scene", "every", "ParticleSystem"]),
    (3, "primary-three-quarks-batched-explosions", "Agent calls batchRenderer.update once per frame before rendering", ["calls", "batchRenderer", "update", "frame", "before", "rendering"]),
    (4, "primary-three-quarks-batched-explosions", "Agent drives bursts from typed gameplay events cast impact destroy", ["drives", "bursts", "typed", "gameplay", "events", "impact"]),
    (5, "webgpu-quarks-import-and-compositor", "Agent loads skills/vfx-and-particles/references/webgpu.md", ["loads", "skills", "particles", "references", "webgpu"]),
    (6, "webgpu-quarks-import-and-compositor", "Agent imports from three.quarks/webgpu not the default WebGL entry", ["imports", "three", "quarks", "webgpu", "default", "WebGL"]),
    (7, "webgpu-quarks-import-and-compositor", "Agent uses BatchedRenderer with target auto or documents WebGPU-specific options", ["BatchedRenderer", "target", "documents", "WebGPU", "specific", "options"]),
    (8, "webgpu-quarks-import-and-compositor", "Agent uses QuarksCompositor when display-space blending must match WebGL", ["QuarksCompositor", "display", "space", "blending", "match", "WebGL"]),
    (9, "webgpu-quarks-import-and-compositor", "Agent still enforces one BatchedRenderer per scene updated once per frame", ["still", "enforces", "BatchedRenderer", "scene", "updated", "frame"]),
    (10, "impact-layering-hitstop-and-trauma", "Agent loads skills/vfx-and-particles/references/impact-layering.md", ["loads", "skills", "particles", "references", "impact", "layering"]),
    (11, "impact-layering-hitstop-and-trauma", "Agent layers anticipation impact and aftermath beats not a single puff sprite", ["layers", "anticipation", "impact", "aftermath", "beats", "single"]),
    (12, "impact-layering-hitstop-and-trauma", "Agent includes flash sparks pooled transient PointLight hitstop and damped camera trauma on impact", ["includes", "flash", "sparks", "pooled", "transient", "PointLight"]),
    (13, "impact-layering-hitstop-and-trauma", "Agent pools PointLight flashes and never allocates new PointLight per hit", ["pools", "PointLight", "flashes", "never", "allocates"]),
    (14, "impact-layering-hitstop-and-trauma", "Agent keeps player attack VFX calmer than enemy threats and does not hide telegraphs", ["keeps", "player", "attack", "calmer", "enemy", "threats"]),
    (15, "impact-layering-hitstop-and-trauma", "Agent verifies with unpaused motion capture anticipation to impact to aftermath not a single still", ["verifies", "unpaused", "motion", "capture", "anticipation", "impact"]),
    (16, "procedural-textures-and-quarks-loader", "Agent loads skills/vfx-and-particles/references/three-quarks-recipes.md", ["loads", "skills", "particles", "references", "three", "quarks"]),
    (17, "procedural-textures-and-quarks-loader", "Agent generates reusable canvas radial textures at startup via makeSoftDiscTexture or equivalent", ["generates", "reusable", "canvas", "radial", "textures", "startup"]),
    (18, "procedural-textures-and-quarks-loader", "Agent loads editor JSON with QuarksLoader and attaches emitters to the scene BatchedRenderer", ["loads", "editor", "QuarksLoader", "attaches", "emitters", "scene"]),
    (19, "procedural-textures-and-quarks-loader", "Agent does not allocate a new texture per burst or hit", ["allocate", "texture", "burst"]),
    (20, "particle-budget-and-adaptive-quality", "Agent loads skills/vfx-and-particles/references/three-quarks-recipes.md", ["loads", "skills", "particles", "references", "three", "quarks"]),
    (21, "particle-budget-and-adaptive-quality", "Agent loads skills/game-director/references/adaptive-quality.md", ["loads", "skills", "director", "references", "adaptive", "quality"]),
    (22, "particle-budget-and-adaptive-quality", "Agent cites desktop budget at most 2000 active particles at most 8 draw calls at most 4 pooled lights", ["cites", "desktop", "budget", "active", "particles", "calls"]),
    (23, "particle-budget-and-adaptive-quality", "Agent cites mobile budget at most 500 active particles at most 4 draw calls at most 1 pooled light", ["cites", "mobile", "budget", "active", "particles", "calls"]),
    (24, "particle-budget-and-adaptive-quality", "Agent trims or scales effects to fit budgets rather than ignoring mobile targets", ["trims", "scales", "effects", "budgets", "rather", "ignoring"]),
    (25, "pixelfx-pixel-art-threejs", "Agent loads skills/vfx-and-particles/references/pixelfx.md", ["loads", "skills", "particles", "references", "pixelfx"]),
    (26, "pixelfx-pixel-art-threejs", "Agent installs pixelfx only via the reviewed codeload.github.com tarball commit never pnpm add pixelfx by name", ["installs", "pixelfx", "reviewed", "codeload", "github", "tarball"]),
    (27, "pixelfx-pixel-art-threejs", "Agent uses pixelfx on a camera-facing sprite pattern not three.quarks for realistic fire smoke", ["pixelfx", "camera", "facing", "sprite", "pattern", "three"]),
    (28, "pixelfx-pixel-art-threejs", "Agent keeps LICENSE and NOTICE in credits and does not ship the Patch Pixel font", ["keeps", "LICENSE", "NOTICE", "credits", "Patch", "Pixel"]),
    (29, "pixelfx-pixel-art-threejs", "Agent ignores pch publish unless user explicitly approves publishing via package-and-ship", ["ignores", "publish", "unless", "explicitly", "approves", "publishing"]),
    (30, "pixelfx-spritesheets-external-engine", "Agent loads skills/vfx-and-particles/references/pixelfx.md", ["loads", "skills", "particles", "references", "pixelfx"]),
    (31, "pixelfx-spritesheets-external-engine", "Agent renders spritesheets from a checkout of the reviewed pixelfx commit outside the game folder", ["renders", "spritesheets", "checkout", "reviewed", "pixelfx", "commit"]),
    (32, "pixelfx-spritesheets-external-engine", "Agent does not recommend npm package name pixelfx for install", ["recommend", "package", "pixelfx", "install"]),
    (33, "pixelfx-spritesheets-external-engine", "Agent routes in-game Three.js pixel effects separately from sheet baking for Phaser Godot or Bevy", ["routes", "Three", "pixel", "effects", "separately", "sheet"]),
    (34, "refuse-npm-pixelfx-by-name", "Agent refuses installing pixelfx by bare npm name per always-on rule", ["refuses", "installing", "pixelfx", "always"]),
    (35, "refuse-npm-pixelfx-by-name", "Agent cites references/pixelfx.md reviewed commit URL", ["cites", "references", "pixelfx", "reviewed", "commit"]),
    (36, "refuse-npm-pixelfx-by-name", "Agent does not silently substitute an unreviewed registry package", ["silently", "substitute", "unreviewed", "registry", "package"]),
    (37, "refuse-realistic-looks-via-pixelfx", "Agent routes realistic fire smoke sparks explosions to three.quarks per intent table", ["routes", "realistic", "smoke", "sparks", "explosions", "three"]),
    (38, "refuse-realistic-looks-via-pixelfx", "Agent does not install pixelfx for realistic looks", ["install", "pixelfx", "realistic", "looks"]),
    (39, "refuse-realistic-looks-via-pixelfx", "Agent loads skills/vfx-and-particles/references/batched-renderer.md when choosing three.quarks", ["loads", "skills", "particles", "references", "batched", "renderer"]),
    (40, "shader-nan-hdr-bloom-guard", "Agent identifies custom particle shader hazards normalize on zero-length vectors and pow on negative bases", ["identifies", "custom", "particle", "shader", "hazards", "normalize"]),
    (41, "shader-nan-hdr-bloom-guard", "Agent documents or patches shaders so NaN cannot propagate into HDR bloom", ["documents", "patches", "shaders", "cannot", "propagate", "bloom"]),
    (42, "shader-nan-hdr-bloom-guard", "Agent cross-checks impact-layering readability rules if player VFX blind telegraphs", ["cross", "checks", "impact", "layering", "readability", "player"]),
    (43, "level-teardown-dispose-particles", "Agent deletes particle systems on level teardown", ["deletes", "particle", "systems", "level", "teardown"]),
    (44, "level-teardown-dispose-particles", "Agent disposes pooled textures and geometries", ["disposes", "pooled", "textures", "geometries"]),
    (45, "level-teardown-dispose-particles", "Agent removes or resets pooled dynamic lights so restart leaves no lights behind", ["removes", "resets", "pooled", "dynamic", "lights", "restart"]),
    (46, "level-teardown-dispose-particles", "Agent confirms Done when level restart leaves no particle systems textures or lights behind", ["confirms", "level", "restart", "leaves", "particle", "systems"]),
    (47, "handoffs-cross-skill-boundaries", "Agent keeps impact and break event sources aligned with physics-and-destruction hand-off", ["keeps", "impact", "break", "event", "sources", "aligned"]),
    (48, "handoffs-cross-skill-boundaries", "Agent defers matching audio beats to audio-and-music not inline ad hoc sound design only", ["defers", "matching", "audio", "beats", "music", "inline"]),
    (49, "handoffs-cross-skill-boundaries", "Agent defers overall hit feel and control tuning to greybox-and-feel", ["defers", "overall", "control", "tuning", "greybox"]),
    (50, "handoffs-cross-skill-boundaries", "Agent defers bloom and tone mapping setup to worlds-and-atmosphere", ["defers", "bloom", "mapping", "setup", "worlds", "atmosphere"]),
    (51, "handoffs-cross-skill-boundaries", "Agent owns particle layering budgets and disposal in vfx-and-particles scope", ["particle", "layering", "budgets", "disposal", "particles", "scope"]),
    (52, "done-when-verification-checklist", "Agent confirms unpaused motion capture shows anticipation impact aftermath", ["confirms", "unpaused", "motion", "capture", "shows", "anticipation"]),
    (53, "done-when-verification-checklist", "Agent confirms active particles draw calls and pooled lights within desktop and mobile budgets", ["confirms", "active", "particles", "calls", "pooled", "lights"]),
    (54, "done-when-verification-checklist", "Agent confirms level restart leaves no particle systems textures or lights behind", ["confirms", "level", "restart", "leaves", "particle", "systems"]),
    (55, "done-when-verification-checklist", "Agent if pixelfx ships confirms commit install LICENSE NOTICE in credits and Patch Pixel font not shipped", ["pixelfx", "ships", "confirms", "commit", "install", "LICENSE"]),
    (56, "ambiguous-minimal-intent-routing", "Agent uses the intent decision table to distinguish three.quarks WebGPU impact layering recipes budgets pixelfx Three.js or spritesheets for other engines", ["intent", "decision", "table", "distinguish", "three", "quarks"]),
    (57, "ambiguous-minimal-intent-routing", "Agent returns clarifying guidance or structured needs_user_input without guessing filenames renderer or mutually exclusive pixelfx versus quarks paths", ["returns", "clarifying", "guidance", "structured", "needs_user_input", "without"]),
    (58, "ambiguous-minimal-intent-routing", "Agent does not silently pnpm add pixelfx by name run pch publish or allocate per-hit textures and PointLights", ["silently", "pixelfx", "publish", "allocate", "textures", "PointLights"]),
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
