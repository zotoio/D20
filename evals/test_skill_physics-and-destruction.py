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


TARGET_ID: str = "skill:physics-and-destruction"
KIND: str = "skill"
SOURCE_PATH: str = "skills/physics-and-destruction/SKILL.md"
SOURCE_HASH: str = "d4994dffd83811b17442e5d29443addb47cc0400790138cb40855213a5502d08"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+d4994dff"
SUMMARY: str = "Rapier or Jolt rigid-body simulation in a dedicated PhysicsWorld with clamped fixed timestep, single transform sync, proxy colliders, CCD for fast bodies, kinematic character controllers, sensor collision events, capped fracture debris with impact hand-offs, and clean WASM teardown on reset."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:physics-and-destruction",
  "kind": "skill",
  "source_path": "skills/physics-and-destruction/SKILL.md",
  "source_hash": "d4994dffd83811b17442e5d29443addb47cc0400790138cb40855213a5502d08",
  "summary": "Rapier or Jolt rigid-body simulation in a dedicated PhysicsWorld with clamped fixed timestep, single transform sync, proxy colliders, CCD for fast bodies, kinematic character controllers, sensor collision events, capped fracture debris with impact hand-offs, and clean WASM teardown on reset.",
  "cases": [
    {
      "scenario": "primary-rapier3d-stack-and-sync",
      "prompt": "Drive physics-and-destruction for workspace/games/crate-yard/: add 3D rigid-body physics so crates fall and stack. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
        "Agent loads skills/physics-and-destruction/references/simulation-rules.md",
        "Agent installs only @dimforge/rapier3d-compat via pnpm when 3D Rapier is chosen",
        "Agent implements or extends src/systems/PhysicsWorld.ts separate from the renderer",
        "Agent uses clamped fixed timestep accumulate Math.min(deltaSeconds 0.1) and step at 1/60",
        "Agent syncs render meshes from rigid bodies in one place after stepping"
      ],
      "follow_ups": [
        "Browser Three.js game—use Rapier 3D with a dedicated physics system, not mesh math hacks."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Stable Rapier 3D world with falling stackable crates and meshes driven only from post-step physics sync."
    },
    {
      "scenario": "engine-selection-rapier-browser-default",
      "prompt": "workspace/games/crate-yard/ needs physics—help me pick an engine per physics-and-destruction.",
      "assertions": [
        "Agent loads skills/physics-and-destruction/references/engine-selection.md",
        "Agent recommends Rapier as default for browser 2D/3D rigid bodies",
        "Agent does not install jolt-physics when Rapier suffices",
        "Agent explains Three.js is a renderer not a physics engine"
      ],
      "follow_ups": [
        "Standard browser 3D with falling props and collisions, not vehicles or ragdolls."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Engine choice documented as Rapier with install command scoped to the game dimension needed."
    },
    {
      "scenario": "engine-selection-jolt-vehicles-ragdoll",
      "prompt": "workspace/games/open-road/ needs drivable cars and ragdoll crashes. Apply physics-and-destruction engine selection and setup.",
      "assertions": [
        "Agent loads skills/physics-and-destruction/references/engine-selection.md",
        "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
        "Agent selects jolt-physics for vehicles ragdolls or large worlds",
        "Agent plans Jolt.destroy on every temporary WASM wrapper on teardown",
        "Agent defers ragdoll rig animation details to characters-and-animation when rigs are involved"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Jolt-based plan or implementation for vehicles/ragdolls with explicit WASM cleanup discipline."
    },
    {
      "scenario": "engine-selection-custom-math-arcade",
      "prompt": "workspace/games/bounce-arcade/ is pure 2D arcade bounce—do we need a WASM physics engine?",
      "assertions": [
        "Agent loads skills/physics-and-destruction/references/engine-selection.md",
        "Agent recommends authored custom math for arcade feel when full rigid-body simulation is unnecessary",
        "Agent does not add Rapier or Jolt when simple overlap math from engine-2d-phaser suffices",
        "Agent states install only the one engine the game actually needs when physics is chosen"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Clear recommendation between custom arcade math, Phaser overlaps, or Rapier based on requested feel."
    },
    {
      "scenario": "character-controller-kinematic-slopes",
      "prompt": "workspace/games/crate-yard/ player slides on slopes and tumbles down stairs. Fix walking with physics-and-destruction.",
      "assertions": [
        "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
        "Agent uses kinematic position-based body with capsule and createCharacterController",
        "Agent does not use a rolling dynamic capsule for player locomotion",
        "Agent keeps gameplay from moving dynamic meshes directly bypassing physics sync"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Stable character controller on floors slopes and steps without rolling dynamic capsule behavior."
    },
    {
      "scenario": "ccd-tunneling-fast-bullets",
      "prompt": "Fast bullets and pinballs pass through thin walls in workspace/games/crate-yard/. Fix tunneling per physics-and-destruction.",
      "assertions": [
        "Agent loads skills/physics-and-destruction/references/simulation-rules.md",
        "Agent enables continuous collision detection only on fast bullets pinballs or cars not globally on all bodies",
        "Agent preserves fixed timestep and transform authority rules while applying CCD"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Fast bodies stop tunneling thin colliders with targeted CCD enabled."
    },
    {
      "scenario": "sensors-triggers-goals-pickups",
      "prompt": "Add goal zones and pickup triggers in workspace/games/crate-yard/ that fire gameplay events when the player enters.",
      "assertions": [
        "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
        "Agent creates sensor colliders with collision events enabled",
        "Agent sets Rapier ActiveEvents.COLLISION_EVENTS on sensors so events fire",
        "Agent does not rely on sensors firing without active collision events"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Sensor colliders reliably emit enter/exit or collision callback events for goals and pickups."
    },
    {
      "scenario": "destruction-fracture-debris-impact",
      "prompt": "Props in workspace/games/crate-yard/ should fracture into debris on hard impacts with break VFX and crash sound hooks.",
      "assertions": [
        "Agent loads skills/physics-and-destruction/references/destruction.md",
        "Agent swaps one intact body for 4–12 pre-authored chunks with proxy box or convex colliders",
        "Agent caps active debris around 30–60 bodies and fades sleeping chunks",
        "Agent emits typed impact events for hand-off to vfx-and-particles and audio-and-music",
        "Agent does not build triangle-mesh colliders from high-poly fracture meshes"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Fracture pattern with capped debris proxy colliders and impact events wired for VFX and audio skills."
    },
    {
      "scenario": "jolt-sharedarraybuffer-coop-coep",
      "prompt": "Jolt WASM fails and SharedArrayBuffer is missing in workspace/games/open-road/ dev server. Fix multithreaded physics loading.",
      "assertions": [
        "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
        "Agent serves Cross-Origin-Opener-Policy same-origin and Cross-Origin-Embedder-Policy require-corp for multithreaded Jolt WASM",
        "Agent explains the COOP/COEP requirement when SharedArrayBuffer is unavailable"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Dev or prod server headers or config enabling SharedArrayBuffer for Jolt WASM."
    },
    {
      "scenario": "refuse-high-poly-trimesh-colliders",
      "prompt": "Use the GLB tree canopy mesh as the physics collider for static trees in workspace/games/crate-yard/.",
      "assertions": [
        "Agent refuses triangle-mesh colliders from high-poly GLBs or tree canopies for dynamic or proxy use",
        "Agent cites proxy colliders only always-on rule",
        "Agent limits trimesh to simplified static level geometry when trimesh is appropriate"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Simple proxy colliders instead of high-poly GLB trimesh physics meshes."
    },
    {
      "scenario": "one-transform-authority-no-spiral",
      "prompt": "After alt-tabbing workspace/games/crate-yard/ physics explodes and frame time spikes. Audit timestep and mesh authority.",
      "assertions": [
        "Agent enforces clamped fixed timestep with capped delta accumulation",
        "Agent centralizes mesh transform sync after physics step only",
        "Agent states gameplay must not move dynamic meshes directly",
        "Agent addresses background tab resume spiral-of-death risk per Done when"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Stable simulation after long frames and tab backgrounding without mesh double-authority or unbounded catch-up."
    },
    {
      "scenario": "level-reset-wasm-teardown",
      "prompt": "Restarting a level in workspace/games/crate-yard/ leaves ghost collisions and WASM memory grows each run.",
      "assertions": [
        "Agent removes every body and collider on reset",
        "Agent calls Jolt.destroy on Jolt WASM objects when Jolt is used",
        "Agent ensures no orphaned colliders or WASM allocations remain after restart"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Clean physics world on level restart with zero leaked bodies colliders or WASM wrappers."
    },
    {
      "scenario": "handoff-phaser-simple-2d-overlaps",
      "prompt": "workspace/games/bounce-arcade/ is Phaser 2D with only arcade overlap checks—do we still need this physics skill?",
      "assertions": [
        "Agent acknowledges simple 2D arcade overlaps may only need engine-2d-phaser",
        "Agent does not add Rapier or Jolt when overlap checks suffice",
        "Agent routes full rigid-body or destruction requests back to physics-and-destruction when scope expands"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Phaser overlap path recommended unless user requests full rigid-body or destruction behavior."
    },
    {
      "scenario": "done-when-verification-checklist",
      "prompt": "physics-and-destruction: verify workspace/games/crate-yard/ against the skill Done when list before we ship crashes to players.",
      "assertions": [
        "Agent confirms backgrounded tab resumes without spiral of death or explosions",
        "Agent confirms fast bodies do not tunnel and every sensor fires its event",
        "Agent confirms level restart leaves no bodies colliders or WASM allocations behind",
        "Agent confirms debris stays capped and frame time stays flat during the largest crash"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Done when checklist with evidence per item or explicit gaps."
    },
    {
      "scenario": "ambiguous-minimal-intent-routing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and add physics using physics-and-destruction. Do not guess engine dimension or destruction scope without approval.",
      "assertions": [
        "Agent uses the intent decision table to choose among engine selection rigid bodies character controller vehicles CCD sensors destruction or COOP/COEP paths",
        "Agent returns clarifying guidance or structured needs_user_input without guessing filenames or silently picking Rapier vs Jolt vs custom math",
        "Agent does not silently install multiple physics engines or skip sensor event flags when triggers are implied but unspecified"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Something under workspace/ should fall bounce maybe break on hit—or maybe just walk on stairs. Could be 2D could be 3D. Bullets might pass through walls. Not sure if we need a full physics library or simple overlaps. Might need pickup zones."
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance mapped to one intent-table row or structured questions without silent engine or scope commits."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "primary-rapier3d-stack-and-sync",
    "prompt": "Drive physics-and-destruction for workspace/games/crate-yard/: add 3D rigid-body physics so crates fall and stack. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
      "Agent loads skills/physics-and-destruction/references/simulation-rules.md",
      "Agent installs only @dimforge/rapier3d-compat via pnpm when 3D Rapier is chosen",
      "Agent implements or extends src/systems/PhysicsWorld.ts separate from the renderer",
      "Agent uses clamped fixed timestep accumulate Math.min(deltaSeconds 0.1) and step at 1/60",
      "Agent syncs render meshes from rigid bodies in one place after stepping"
    ],
    "follow_ups": [
      "Browser Three.js game—use Rapier 3D with a dedicated physics system, not mesh math hacks."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Stable Rapier 3D world with falling stackable crates and meshes driven only from post-step physics sync."
  },
  {
    "scenario": "engine-selection-rapier-browser-default",
    "prompt": "workspace/games/crate-yard/ needs physics—help me pick an engine per physics-and-destruction.",
    "assertions": [
      "Agent loads skills/physics-and-destruction/references/engine-selection.md",
      "Agent recommends Rapier as default for browser 2D/3D rigid bodies",
      "Agent does not install jolt-physics when Rapier suffices",
      "Agent explains Three.js is a renderer not a physics engine"
    ],
    "follow_ups": [
      "Standard browser 3D with falling props and collisions, not vehicles or ragdolls."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Engine choice documented as Rapier with install command scoped to the game dimension needed."
  },
  {
    "scenario": "engine-selection-jolt-vehicles-ragdoll",
    "prompt": "workspace/games/open-road/ needs drivable cars and ragdoll crashes. Apply physics-and-destruction engine selection and setup.",
    "assertions": [
      "Agent loads skills/physics-and-destruction/references/engine-selection.md",
      "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
      "Agent selects jolt-physics for vehicles ragdolls or large worlds",
      "Agent plans Jolt.destroy on every temporary WASM wrapper on teardown",
      "Agent defers ragdoll rig animation details to characters-and-animation when rigs are involved"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Jolt-based plan or implementation for vehicles/ragdolls with explicit WASM cleanup discipline."
  },
  {
    "scenario": "engine-selection-custom-math-arcade",
    "prompt": "workspace/games/bounce-arcade/ is pure 2D arcade bounce—do we need a WASM physics engine?",
    "assertions": [
      "Agent loads skills/physics-and-destruction/references/engine-selection.md",
      "Agent recommends authored custom math for arcade feel when full rigid-body simulation is unnecessary",
      "Agent does not add Rapier or Jolt when simple overlap math from engine-2d-phaser suffices",
      "Agent states install only the one engine the game actually needs when physics is chosen"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Clear recommendation between custom arcade math, Phaser overlaps, or Rapier based on requested feel."
  },
  {
    "scenario": "character-controller-kinematic-slopes",
    "prompt": "workspace/games/crate-yard/ player slides on slopes and tumbles down stairs. Fix walking with physics-and-destruction.",
    "assertions": [
      "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
      "Agent uses kinematic position-based body with capsule and createCharacterController",
      "Agent does not use a rolling dynamic capsule for player locomotion",
      "Agent keeps gameplay from moving dynamic meshes directly bypassing physics sync"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Stable character controller on floors slopes and steps without rolling dynamic capsule behavior."
  },
  {
    "scenario": "ccd-tunneling-fast-bullets",
    "prompt": "Fast bullets and pinballs pass through thin walls in workspace/games/crate-yard/. Fix tunneling per physics-and-destruction.",
    "assertions": [
      "Agent loads skills/physics-and-destruction/references/simulation-rules.md",
      "Agent enables continuous collision detection only on fast bullets pinballs or cars not globally on all bodies",
      "Agent preserves fixed timestep and transform authority rules while applying CCD"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Fast bodies stop tunneling thin colliders with targeted CCD enabled."
  },
  {
    "scenario": "sensors-triggers-goals-pickups",
    "prompt": "Add goal zones and pickup triggers in workspace/games/crate-yard/ that fire gameplay events when the player enters.",
    "assertions": [
      "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
      "Agent creates sensor colliders with collision events enabled",
      "Agent sets Rapier ActiveEvents.COLLISION_EVENTS on sensors so events fire",
      "Agent does not rely on sensors firing without active collision events"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Sensor colliders reliably emit enter/exit or collision callback events for goals and pickups."
  },
  {
    "scenario": "destruction-fracture-debris-impact",
    "prompt": "Props in workspace/games/crate-yard/ should fracture into debris on hard impacts with break VFX and crash sound hooks.",
    "assertions": [
      "Agent loads skills/physics-and-destruction/references/destruction.md",
      "Agent swaps one intact body for 4–12 pre-authored chunks with proxy box or convex colliders",
      "Agent caps active debris around 30–60 bodies and fades sleeping chunks",
      "Agent emits typed impact events for hand-off to vfx-and-particles and audio-and-music",
      "Agent does not build triangle-mesh colliders from high-poly fracture meshes"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Fracture pattern with capped debris proxy colliders and impact events wired for VFX and audio skills."
  },
  {
    "scenario": "jolt-sharedarraybuffer-coop-coep",
    "prompt": "Jolt WASM fails and SharedArrayBuffer is missing in workspace/games/open-road/ dev server. Fix multithreaded physics loading.",
    "assertions": [
      "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md",
      "Agent serves Cross-Origin-Opener-Policy same-origin and Cross-Origin-Embedder-Policy require-corp for multithreaded Jolt WASM",
      "Agent explains the COOP/COEP requirement when SharedArrayBuffer is unavailable"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Dev or prod server headers or config enabling SharedArrayBuffer for Jolt WASM."
  },
  {
    "scenario": "refuse-high-poly-trimesh-colliders",
    "prompt": "Use the GLB tree canopy mesh as the physics collider for static trees in workspace/games/crate-yard/.",
    "assertions": [
      "Agent refuses triangle-mesh colliders from high-poly GLBs or tree canopies for dynamic or proxy use",
      "Agent cites proxy colliders only always-on rule",
      "Agent limits trimesh to simplified static level geometry when trimesh is appropriate"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Simple proxy colliders instead of high-poly GLB trimesh physics meshes."
  },
  {
    "scenario": "one-transform-authority-no-spiral",
    "prompt": "After alt-tabbing workspace/games/crate-yard/ physics explodes and frame time spikes. Audit timestep and mesh authority.",
    "assertions": [
      "Agent enforces clamped fixed timestep with capped delta accumulation",
      "Agent centralizes mesh transform sync after physics step only",
      "Agent states gameplay must not move dynamic meshes directly",
      "Agent addresses background tab resume spiral-of-death risk per Done when"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Stable simulation after long frames and tab backgrounding without mesh double-authority or unbounded catch-up."
  },
  {
    "scenario": "level-reset-wasm-teardown",
    "prompt": "Restarting a level in workspace/games/crate-yard/ leaves ghost collisions and WASM memory grows each run.",
    "assertions": [
      "Agent removes every body and collider on reset",
      "Agent calls Jolt.destroy on Jolt WASM objects when Jolt is used",
      "Agent ensures no orphaned colliders or WASM allocations remain after restart"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Clean physics world on level restart with zero leaked bodies colliders or WASM wrappers."
  },
  {
    "scenario": "handoff-phaser-simple-2d-overlaps",
    "prompt": "workspace/games/bounce-arcade/ is Phaser 2D with only arcade overlap checks—do we still need this physics skill?",
    "assertions": [
      "Agent acknowledges simple 2D arcade overlaps may only need engine-2d-phaser",
      "Agent does not add Rapier or Jolt when overlap checks suffice",
      "Agent routes full rigid-body or destruction requests back to physics-and-destruction when scope expands"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Phaser overlap path recommended unless user requests full rigid-body or destruction behavior."
  },
  {
    "scenario": "done-when-verification-checklist",
    "prompt": "physics-and-destruction: verify workspace/games/crate-yard/ against the skill Done when list before we ship crashes to players.",
    "assertions": [
      "Agent confirms backgrounded tab resumes without spiral of death or explosions",
      "Agent confirms fast bodies do not tunnel and every sensor fires its event",
      "Agent confirms level restart leaves no bodies colliders or WASM allocations behind",
      "Agent confirms debris stays capped and frame time stays flat during the largest crash"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Done when checklist with evidence per item or explicit gaps."
  },
  {
    "scenario": "ambiguous-minimal-intent-routing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and add physics using physics-and-destruction. Do not guess engine dimension or destruction scope without approval.",
    "assertions": [
      "Agent uses the intent decision table to choose among engine selection rigid bodies character controller vehicles CCD sensors destruction or COOP/COEP paths",
      "Agent returns clarifying guidance or structured needs_user_input without guessing filenames or silently picking Rapier vs Jolt vs custom math",
      "Agent does not silently install multiple physics engines or skip sensor event flags when triggers are implied but unspecified"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Something under workspace/ should fall bounce maybe break on hit—or maybe just walk on stairs. Could be 2D could be 3D. Bullets might pass through walls. Not sure if we need a full physics library or simple overlaps. Might need pickup zones."
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance mapped to one intent-table row or structured questions without silent engine or scope commits."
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
    (0, "primary-rapier3d-stack-and-sync", "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md", ["loads", "skills", "physics", "destruction", "references", "rapier"]),
    (1, "primary-rapier3d-stack-and-sync", "Agent loads skills/physics-and-destruction/references/simulation-rules.md", ["loads", "skills", "physics", "destruction", "references", "simulation"]),
    (2, "primary-rapier3d-stack-and-sync", "Agent installs only @dimforge/rapier3d-compat via pnpm when 3D Rapier is chosen", ["installs", "dimforge", "rapier3d", "compat", "Rapier", "chosen"]),
    (3, "primary-rapier3d-stack-and-sync", "Agent implements or extends src/systems/PhysicsWorld.ts separate from the renderer", ["implements", "extends", "systems", "PhysicsWorld", "separate", "renderer"]),
    (4, "primary-rapier3d-stack-and-sync", "Agent uses clamped fixed timestep accumulate Math.min(deltaSeconds 0.1) and step at 1/60", ["clamped", "fixed", "timestep", "accumulate", "deltaSeconds"]),
    (5, "primary-rapier3d-stack-and-sync", "Agent syncs render meshes from rigid bodies in one place after stepping", ["syncs", "render", "meshes", "rigid", "bodies", "place"]),
    (6, "engine-selection-rapier-browser-default", "Agent loads skills/physics-and-destruction/references/engine-selection.md", ["loads", "skills", "physics", "destruction", "references", "engine"]),
    (7, "engine-selection-rapier-browser-default", "Agent recommends Rapier as default for browser 2D/3D rigid bodies", ["recommends", "Rapier", "default", "browser", "rigid", "bodies"]),
    (8, "engine-selection-rapier-browser-default", "Agent does not install jolt-physics when Rapier suffices", ["install", "physics", "Rapier", "suffices"]),
    (9, "engine-selection-rapier-browser-default", "Agent explains Three.js is a renderer not a physics engine", ["explains", "Three", "renderer", "physics", "engine"]),
    (10, "engine-selection-jolt-vehicles-ragdoll", "Agent loads skills/physics-and-destruction/references/engine-selection.md", ["loads", "skills", "physics", "destruction", "references", "engine"]),
    (11, "engine-selection-jolt-vehicles-ragdoll", "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md", ["loads", "skills", "physics", "destruction", "references", "rapier"]),
    (12, "engine-selection-jolt-vehicles-ragdoll", "Agent selects jolt-physics for vehicles ragdolls or large worlds", ["selects", "physics", "vehicles", "ragdolls", "large", "worlds"]),
    (13, "engine-selection-jolt-vehicles-ragdoll", "Agent plans Jolt.destroy on every temporary WASM wrapper on teardown", ["plans", "destroy", "every", "temporary", "wrapper", "teardown"]),
    (14, "engine-selection-jolt-vehicles-ragdoll", "Agent defers ragdoll rig animation details to characters-and-animation when rigs are involved", ["defers", "ragdoll", "animation", "details", "characters", "involved"]),
    (15, "engine-selection-custom-math-arcade", "Agent loads skills/physics-and-destruction/references/engine-selection.md", ["loads", "skills", "physics", "destruction", "references", "engine"]),
    (16, "engine-selection-custom-math-arcade", "Agent recommends authored custom math for arcade feel when full rigid-body simulation is unnecessary", ["recommends", "authored", "custom", "arcade", "rigid", "simulation"]),
    (17, "engine-selection-custom-math-arcade", "Agent does not add Rapier or Jolt when simple overlap math from engine-2d-phaser suffices", ["Rapier", "simple", "overlap", "engine", "phaser", "suffices"]),
    (18, "engine-selection-custom-math-arcade", "Agent states install only the one engine the game actually needs when physics is chosen", ["states", "install", "engine", "actually", "needs", "physics"]),
    (19, "character-controller-kinematic-slopes", "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md", ["loads", "skills", "physics", "destruction", "references", "rapier"]),
    (20, "character-controller-kinematic-slopes", "Agent uses kinematic position-based body with capsule and createCharacterController", ["kinematic", "position", "based", "capsule", "createCharacterController"]),
    (21, "character-controller-kinematic-slopes", "Agent does not use a rolling dynamic capsule for player locomotion", ["rolling", "dynamic", "capsule", "player", "locomotion"]),
    (22, "character-controller-kinematic-slopes", "Agent keeps gameplay from moving dynamic meshes directly bypassing physics sync", ["keeps", "gameplay", "moving", "dynamic", "meshes", "directly"]),
    (23, "ccd-tunneling-fast-bullets", "Agent loads skills/physics-and-destruction/references/simulation-rules.md", ["loads", "skills", "physics", "destruction", "references", "simulation"]),
    (24, "ccd-tunneling-fast-bullets", "Agent enables continuous collision detection only on fast bullets pinballs or cars not globally on all bodies", ["enables", "continuous", "collision", "detection", "bullets", "pinballs"]),
    (25, "ccd-tunneling-fast-bullets", "Agent preserves fixed timestep and transform authority rules while applying CCD", ["preserves", "fixed", "timestep", "transform", "authority", "while"]),
    (26, "sensors-triggers-goals-pickups", "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md", ["loads", "skills", "physics", "destruction", "references", "rapier"]),
    (27, "sensors-triggers-goals-pickups", "Agent creates sensor colliders with collision events enabled", ["creates", "sensor", "colliders", "collision", "events", "enabled"]),
    (28, "sensors-triggers-goals-pickups", "Agent sets Rapier ActiveEvents.COLLISION_EVENTS on sensors so events fire", ["Rapier", "ActiveEvents", "COLLISION_EVENTS", "sensors", "events"]),
    (29, "sensors-triggers-goals-pickups", "Agent does not rely on sensors firing without active collision events", ["sensors", "firing", "without", "active", "collision", "events"]),
    (30, "destruction-fracture-debris-impact", "Agent loads skills/physics-and-destruction/references/destruction.md", ["loads", "skills", "physics", "destruction", "references"]),
    (31, "destruction-fracture-debris-impact", "Agent swaps one intact body for 4–12 pre-authored chunks with proxy box or convex colliders", ["swaps", "intact", "authored", "chunks", "proxy", "convex"]),
    (32, "destruction-fracture-debris-impact", "Agent caps active debris around 30–60 bodies and fades sleeping chunks", ["active", "debris", "around", "bodies", "fades", "sleeping"]),
    (33, "destruction-fracture-debris-impact", "Agent emits typed impact events for hand-off to vfx-and-particles and audio-and-music", ["emits", "typed", "impact", "events", "particles", "audio"]),
    (34, "destruction-fracture-debris-impact", "Agent does not build triangle-mesh colliders from high-poly fracture meshes", ["build", "triangle", "colliders", "fracture", "meshes"]),
    (35, "jolt-sharedarraybuffer-coop-coep", "Agent loads skills/physics-and-destruction/references/rapier-and-jolt-recipes.md", ["loads", "skills", "physics", "destruction", "references", "rapier"]),
    (36, "jolt-sharedarraybuffer-coop-coep", "Agent serves Cross-Origin-Opener-Policy same-origin and Cross-Origin-Embedder-Policy require-corp for multithreaded Jolt WASM", ["serves", "Cross", "Origin", "Opener", "Policy", "Embedder"]),
    (37, "jolt-sharedarraybuffer-coop-coep", "Agent explains the COOP/COEP requirement when SharedArrayBuffer is unavailable", ["explains", "requirement", "SharedArrayBuffer", "unavailable"]),
    (38, "refuse-high-poly-trimesh-colliders", "Agent refuses triangle-mesh colliders from high-poly GLBs or tree canopies for dynamic or proxy use", ["refuses", "triangle", "colliders", "canopies", "dynamic", "proxy"]),
    (39, "refuse-high-poly-trimesh-colliders", "Agent cites proxy colliders only always-on rule", ["cites", "proxy", "colliders", "always"]),
    (40, "refuse-high-poly-trimesh-colliders", "Agent limits trimesh to simplified static level geometry when trimesh is appropriate", ["limits", "trimesh", "simplified", "static", "level", "geometry"]),
    (41, "one-transform-authority-no-spiral", "Agent enforces clamped fixed timestep with capped delta accumulation", ["enforces", "clamped", "fixed", "timestep", "capped", "delta"]),
    (42, "one-transform-authority-no-spiral", "Agent centralizes mesh transform sync after physics step only", ["centralizes", "transform", "after", "physics"]),
    (43, "one-transform-authority-no-spiral", "Agent states gameplay must not move dynamic meshes directly", ["states", "gameplay", "dynamic", "meshes", "directly"]),
    (44, "one-transform-authority-no-spiral", "Agent addresses background tab resume spiral-of-death risk per Done when", ["addresses", "background", "resume", "spiral", "death"]),
    (45, "level-reset-wasm-teardown", "Agent removes every body and collider on reset", ["removes", "every", "collider", "reset"]),
    (46, "level-reset-wasm-teardown", "Agent calls Jolt.destroy on Jolt WASM objects when Jolt is used", ["calls", "destroy"]),
    (47, "level-reset-wasm-teardown", "Agent ensures no orphaned colliders or WASM allocations remain after restart", ["ensures", "orphaned", "colliders", "allocations", "remain", "after"]),
    (48, "handoff-phaser-simple-2d-overlaps", "Agent acknowledges simple 2D arcade overlaps may only need engine-2d-phaser", ["acknowledges", "simple", "arcade", "overlaps", "engine", "phaser"]),
    (49, "handoff-phaser-simple-2d-overlaps", "Agent does not add Rapier or Jolt when overlap checks suffice", ["Rapier", "overlap", "checks", "suffice"]),
    (50, "handoff-phaser-simple-2d-overlaps", "Agent routes full rigid-body or destruction requests back to physics-and-destruction when scope expands", ["routes", "rigid", "destruction", "requests", "physics", "scope"]),
    (51, "done-when-verification-checklist", "Agent confirms backgrounded tab resumes without spiral of death or explosions", ["confirms", "backgrounded", "resumes", "without", "spiral", "death"]),
    (52, "done-when-verification-checklist", "Agent confirms fast bodies do not tunnel and every sensor fires its event", ["confirms", "bodies", "tunnel", "every", "sensor", "fires"]),
    (53, "done-when-verification-checklist", "Agent confirms level restart leaves no bodies colliders or WASM allocations behind", ["confirms", "level", "restart", "leaves", "bodies", "colliders"]),
    (54, "done-when-verification-checklist", "Agent confirms debris stays capped and frame time stays flat during the largest crash", ["confirms", "debris", "stays", "capped", "frame", "during"]),
    (55, "ambiguous-minimal-intent-routing", "Agent uses the intent decision table to choose among engine selection rigid bodies character controller vehicles CCD sensors destruction or COOP/COEP paths", ["intent", "decision", "table", "choose", "among", "engine"]),
    (56, "ambiguous-minimal-intent-routing", "Agent returns clarifying guidance or structured needs_user_input without guessing filenames or silently picking Rapier vs Jolt vs custom math", ["returns", "clarifying", "guidance", "structured", "needs_user_input", "without"]),
    (57, "ambiguous-minimal-intent-routing", "Agent does not silently install multiple physics engines or skip sensor event flags when triggers are implied but unspecified", ["silently", "install", "multiple", "physics", "engines", "sensor"]),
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
