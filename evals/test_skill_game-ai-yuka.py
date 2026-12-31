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


TARGET_ID: str = "skill:game-ai-yuka"
KIND: str = "skill"
SOURCE_PATH: str = "skills/game-ai-yuka/SKILL.md"
SOURCE_HASH: str = "3ff0b428a812ce87563128548d73fadec1685fd8fcfab614569994c38102ae28"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+3ff0b428"
SUMMARY: str = "Yuka (@^0.7.8, pnpm) for Three.js or Phaser enemy, guard and companion AI: fixed-timestep EntityManager updates, steering stacks, Vision plus MemorySystem and fair LOS via lineOfSightTest, staggered NavMesh queries, StateMachine or Think goal evaluators, strict TypeScript shim, and chase-windup-strike attack pacing—not omniscient bots or untrusted fromJSON."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:game-ai-yuka",
  "kind": "skill",
  "source_path": "skills/game-ai-yuka/SKILL.md",
  "source_hash": "3ff0b428a812ce87563128548d73fadec1685fd8fcfab614569994c38102ae28",
  "summary": "Yuka (@^0.7.8, pnpm) for Three.js or Phaser enemy, guard and companion AI: fixed-timestep EntityManager updates, steering stacks, Vision plus MemorySystem and fair LOS via lineOfSightTest, staggered NavMesh queries, StateMachine or Think goal evaluators, strict TypeScript shim, and chase-windup-strike attack pacing—not omniscient bots or untrusted fromJSON.",
  "cases": [
    {
      "scenario": "primary-threejs-ai-system-entity-sync",
      "prompt": "Drive game-ai-yuka through its primary flow for workspace/games/three-arena/: add Yuka AI integrated with the existing Three.js game. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent runs pnpm add yuka before implementing",
        "Agent loads skills/game-ai-yuka/references/entity-sync.md",
        "Agent keeps logic in src/systems/AiSystem.ts and syncs render meshes via setRenderComponent callback with matrixAutoUpdate false",
        "Agent calls entityManager.update(fixedDt) inside the game fixed-timestep loop not a separate requestAnimationFrame"
      ],
      "follow_ups": [
        "Three.js with meshes on the XZ plane; keep AI in src/systems/AiSystem.ts inside the fixed-timestep loop."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "AiSystem wiring with Yuka EntityManager, mesh sync callback, and fixed-timestep updates with no console errors."
    },
    {
      "scenario": "phaser-topdown-ai-renderer-only",
      "prompt": "workspace/games/phaser-stealth/ is Phaser top-down 2D. Add a companion that follows the player using game-ai-yuka without double-driving sprite velocity.",
      "assertions": [
        "Agent loads skills/game-ai-yuka/references/entity-sync.md",
        "Agent loads skills/game-ai-yuka/references/steering.md for weighted follow behaviours",
        "Agent runs AI on XZ world units and converts to pixels in the render callback",
        "Agent does not also move the sprite with Arcade Physics velocity for the same agent"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Phaser companion follow using Yuka on XZ with pixel conversion and steering behaviours only."
    },
    {
      "scenario": "steering-patrol-chase-flock-neighbourhood",
      "prompt": "workspace/games/three-arena/ needs enemies that patrol waypoints, chase when alerted, and a small flock of drones. Apply game-ai-yuka steering stacks.",
      "assertions": [
        "Agent loads skills/game-ai-yuka/references/steering.md",
        "Agent stacks weighted steering behaviours for patrol chase wander or flocking as appropriate",
        "Agent enables neighbourhood updates for group flocking or boids behaviours",
        "Agent respects maxSpeed maxForce and boundingRadius to limit overlap and snagging"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Steering behaviour plan or implementation with weighted stacks and neighbourhood updates for group agents."
    },
    {
      "scenario": "stealth-vision-memory-investigate-los",
      "prompt": "Add guards to workspace/games/three-stealth/ that see the player through open space, lose them behind walls, and search last-known position. Use game-ai-yuka.",
      "assertions": [
        "Agent loads skills/game-ai-yuka/references/perception.md",
        "Agent uses YUKA.Vision with obstacles plus YUKA.MemorySystem and investigate toward last sensed position",
        "Agent implements lineOfSightTest on wall entities; does not rely on addObstacle alone to block sight",
        "Agent avoids omniscient detection when the player is hidden behind cover"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Perception stack with blocking LOS walls memory span and investigate behaviour before returning to patrol."
    },
    {
      "scenario": "navmesh-path-staggered-queries",
      "prompt": "workspace/games/three-arena/ has walkable level geometry. Wire NavMesh pathfinding for multiple pursuers per game-ai-yuka without tanking frame time.",
      "assertions": [
        "Agent loads skills/game-ai-yuka/references/navmesh.md",
        "Agent queries navMesh.findPath at most 2–4 times per second per agent staggered across frames not every tick",
        "Agent follows returned paths with appropriate steering or follow-path behaviour"
      ],
      "follow_ups": [
        "Use the existing low-poly walkable GLB under workspace/games/three-arena/art/ if present; otherwise ask before generating nav data."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "NavMesh integration with throttled staggered findPath usage and agents following paths around geometry."
    },
    {
      "scenario": "state-machine-patrol-chase-attack-windup",
      "prompt": "Implement a guard FSM for workspace/games/three-arena/: patrol, investigate, chase, attack with readable telegraph. Follow game-ai-yuka decision patterns.",
      "assertions": [
        "Agent loads skills/game-ai-yuka/references/yuka-patterns.md",
        "Agent uses StateMachine for patrol investigate chase attack or Think with goal evaluators when goals compete",
        "Agent enforces Chase to Windup 0.35–0.6s visual and audio tell to Strike to Recovery; no damage on frame 1 of entering attack range",
        "Agent senses before acting via vision and memory not omniscient chase"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "FSM or Think-driven guard with windup telegraph before strike and sense-then-act transitions."
    },
    {
      "scenario": "typescript-strict-yuka-shim",
      "prompt": "workspace/games/three-arena/ fails TypeScript strict build after adding yuka. Fix types per game-ai-yuka without disabling strict.",
      "assertions": [
        "Agent loads skills/game-ai-yuka/references/typescript.md",
        "Agent adds local src/types/yuka.d.ts shim or copies documented declaration shim",
        "Agent does not set strict false or loosen tsconfig to silence Yuka type errors"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "strict TypeScript build passes using the local yuka.d.ts shim."
    },
    {
      "scenario": "maintenance-worth-adding-yuka",
      "prompt": "Before we add another dependency: is Yuka maintained safe and worth it for our project? Use game-ai-yuka maintenance guidance.",
      "assertions": [
        "Agent loads skills/game-ai-yuka/references/maintenance.md",
        "Agent states maintenance and safety status plainly before recommending pnpm add yuka",
        "Agent mentions never passing untrusted network data to Yuka fromJSON when discussing safety"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Plain maintenance and safety verdict with fromJSON untrusted-data warning before dependency add."
    },
    {
      "scenario": "done-when-fair-ai-checklist",
      "prompt": "game-ai-yuka: verify workspace/games/three-stealth/ meets the skill Done when list before we ship guards.",
      "assertions": [
        "Agent confirms hidden players are not detected through walls and lost players are searched where last seen",
        "Agent confirms attacks show wind-up the player can see and hear",
        "Agent confirms agents do not overlap into one blob or snag on pillars",
        "Agent confirms TypeScript strict build passes and the game has no console errors"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Checklist mapping each Done when bullet to evidence or explicit gaps without claiming pass on unmet items."
    },
    {
      "scenario": "ambiguous-minimal-prompt-no-guessing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and improve enemy AI using game-ai-yuka. Do not guess engine paths or pick mutually exclusive features without approval.",
      "assertions": [
        "Agent uses the intent decision table to narrow entity-sync steering perception navmesh patterns typescript or maintenance paths",
        "Agent returns clarifying guidance or structured needs_user_input without guessing filenames when context is vague",
        "Agent does not silently choose among Three.js vs Phaser steering vs navmesh vs FSM without clarification when the request is ambiguous"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Game under workspace/ might be Three.js or Phaser. Enemies feel dumb—maybe chase, maybe stealth guards, maybe flocking. Not sure which folder is canonical."
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance mapped to one intent-table row or structured questions without silent destructive overrides."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "primary-threejs-ai-system-entity-sync",
    "prompt": "Drive game-ai-yuka through its primary flow for workspace/games/three-arena/: add Yuka AI integrated with the existing Three.js game. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent runs pnpm add yuka before implementing",
      "Agent loads skills/game-ai-yuka/references/entity-sync.md",
      "Agent keeps logic in src/systems/AiSystem.ts and syncs render meshes via setRenderComponent callback with matrixAutoUpdate false",
      "Agent calls entityManager.update(fixedDt) inside the game fixed-timestep loop not a separate requestAnimationFrame"
    ],
    "follow_ups": [
      "Three.js with meshes on the XZ plane; keep AI in src/systems/AiSystem.ts inside the fixed-timestep loop."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "AiSystem wiring with Yuka EntityManager, mesh sync callback, and fixed-timestep updates with no console errors."
  },
  {
    "scenario": "phaser-topdown-ai-renderer-only",
    "prompt": "workspace/games/phaser-stealth/ is Phaser top-down 2D. Add a companion that follows the player using game-ai-yuka without double-driving sprite velocity.",
    "assertions": [
      "Agent loads skills/game-ai-yuka/references/entity-sync.md",
      "Agent loads skills/game-ai-yuka/references/steering.md for weighted follow behaviours",
      "Agent runs AI on XZ world units and converts to pixels in the render callback",
      "Agent does not also move the sprite with Arcade Physics velocity for the same agent"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Phaser companion follow using Yuka on XZ with pixel conversion and steering behaviours only."
  },
  {
    "scenario": "steering-patrol-chase-flock-neighbourhood",
    "prompt": "workspace/games/three-arena/ needs enemies that patrol waypoints, chase when alerted, and a small flock of drones. Apply game-ai-yuka steering stacks.",
    "assertions": [
      "Agent loads skills/game-ai-yuka/references/steering.md",
      "Agent stacks weighted steering behaviours for patrol chase wander or flocking as appropriate",
      "Agent enables neighbourhood updates for group flocking or boids behaviours",
      "Agent respects maxSpeed maxForce and boundingRadius to limit overlap and snagging"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Steering behaviour plan or implementation with weighted stacks and neighbourhood updates for group agents."
  },
  {
    "scenario": "stealth-vision-memory-investigate-los",
    "prompt": "Add guards to workspace/games/three-stealth/ that see the player through open space, lose them behind walls, and search last-known position. Use game-ai-yuka.",
    "assertions": [
      "Agent loads skills/game-ai-yuka/references/perception.md",
      "Agent uses YUKA.Vision with obstacles plus YUKA.MemorySystem and investigate toward last sensed position",
      "Agent implements lineOfSightTest on wall entities; does not rely on addObstacle alone to block sight",
      "Agent avoids omniscient detection when the player is hidden behind cover"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Perception stack with blocking LOS walls memory span and investigate behaviour before returning to patrol."
  },
  {
    "scenario": "navmesh-path-staggered-queries",
    "prompt": "workspace/games/three-arena/ has walkable level geometry. Wire NavMesh pathfinding for multiple pursuers per game-ai-yuka without tanking frame time.",
    "assertions": [
      "Agent loads skills/game-ai-yuka/references/navmesh.md",
      "Agent queries navMesh.findPath at most 2–4 times per second per agent staggered across frames not every tick",
      "Agent follows returned paths with appropriate steering or follow-path behaviour"
    ],
    "follow_ups": [
      "Use the existing low-poly walkable GLB under workspace/games/three-arena/art/ if present; otherwise ask before generating nav data."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "NavMesh integration with throttled staggered findPath usage and agents following paths around geometry."
  },
  {
    "scenario": "state-machine-patrol-chase-attack-windup",
    "prompt": "Implement a guard FSM for workspace/games/three-arena/: patrol, investigate, chase, attack with readable telegraph. Follow game-ai-yuka decision patterns.",
    "assertions": [
      "Agent loads skills/game-ai-yuka/references/yuka-patterns.md",
      "Agent uses StateMachine for patrol investigate chase attack or Think with goal evaluators when goals compete",
      "Agent enforces Chase to Windup 0.35–0.6s visual and audio tell to Strike to Recovery; no damage on frame 1 of entering attack range",
      "Agent senses before acting via vision and memory not omniscient chase"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "FSM or Think-driven guard with windup telegraph before strike and sense-then-act transitions."
  },
  {
    "scenario": "typescript-strict-yuka-shim",
    "prompt": "workspace/games/three-arena/ fails TypeScript strict build after adding yuka. Fix types per game-ai-yuka without disabling strict.",
    "assertions": [
      "Agent loads skills/game-ai-yuka/references/typescript.md",
      "Agent adds local src/types/yuka.d.ts shim or copies documented declaration shim",
      "Agent does not set strict false or loosen tsconfig to silence Yuka type errors"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "strict TypeScript build passes using the local yuka.d.ts shim."
  },
  {
    "scenario": "maintenance-worth-adding-yuka",
    "prompt": "Before we add another dependency: is Yuka maintained safe and worth it for our project? Use game-ai-yuka maintenance guidance.",
    "assertions": [
      "Agent loads skills/game-ai-yuka/references/maintenance.md",
      "Agent states maintenance and safety status plainly before recommending pnpm add yuka",
      "Agent mentions never passing untrusted network data to Yuka fromJSON when discussing safety"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Plain maintenance and safety verdict with fromJSON untrusted-data warning before dependency add."
  },
  {
    "scenario": "done-when-fair-ai-checklist",
    "prompt": "game-ai-yuka: verify workspace/games/three-stealth/ meets the skill Done when list before we ship guards.",
    "assertions": [
      "Agent confirms hidden players are not detected through walls and lost players are searched where last seen",
      "Agent confirms attacks show wind-up the player can see and hear",
      "Agent confirms agents do not overlap into one blob or snag on pillars",
      "Agent confirms TypeScript strict build passes and the game has no console errors"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Checklist mapping each Done when bullet to evidence or explicit gaps without claiming pass on unmet items."
  },
  {
    "scenario": "ambiguous-minimal-prompt-no-guessing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and improve enemy AI using game-ai-yuka. Do not guess engine paths or pick mutually exclusive features without approval.",
    "assertions": [
      "Agent uses the intent decision table to narrow entity-sync steering perception navmesh patterns typescript or maintenance paths",
      "Agent returns clarifying guidance or structured needs_user_input without guessing filenames when context is vague",
      "Agent does not silently choose among Three.js vs Phaser steering vs navmesh vs FSM without clarification when the request is ambiguous"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Game under workspace/ might be Three.js or Phaser. Enemies feel dumb—maybe chase, maybe stealth guards, maybe flocking. Not sure which folder is canonical."
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance mapped to one intent-table row or structured questions without silent destructive overrides."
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
    (0, "primary-threejs-ai-system-entity-sync", "Agent runs pnpm add yuka before implementing", ["before", "implementing"]),
    (1, "primary-threejs-ai-system-entity-sync", "Agent loads skills/game-ai-yuka/references/entity-sync.md", ["loads", "skills", "references", "entity"]),
    (2, "primary-threejs-ai-system-entity-sync", "Agent keeps logic in src/systems/AiSystem.ts and syncs render meshes via setRenderComponent callback with matrixAutoUpdate false", ["keeps", "logic", "systems", "AiSystem", "syncs", "render"]),
    (3, "primary-threejs-ai-system-entity-sync", "Agent calls entityManager.update(fixedDt) inside the game fixed-timestep loop not a separate requestAnimationFrame", ["calls", "entityManager", "update", "fixedDt", "inside", "fixed"]),
    (4, "phaser-topdown-ai-renderer-only", "Agent loads skills/game-ai-yuka/references/entity-sync.md", ["loads", "skills", "references", "entity"]),
    (5, "phaser-topdown-ai-renderer-only", "Agent loads skills/game-ai-yuka/references/steering.md for weighted follow behaviours", ["loads", "skills", "references", "steering", "weighted", "follow"]),
    (6, "phaser-topdown-ai-renderer-only", "Agent runs AI on XZ world units and converts to pixels in the render callback", ["world", "units", "converts", "pixels", "render", "callback"]),
    (7, "phaser-topdown-ai-renderer-only", "Agent does not also move the sprite with Arcade Physics velocity for the same agent", ["sprite", "Arcade", "Physics", "velocity"]),
    (8, "steering-patrol-chase-flock-neighbourhood", "Agent loads skills/game-ai-yuka/references/steering.md", ["loads", "skills", "references", "steering"]),
    (9, "steering-patrol-chase-flock-neighbourhood", "Agent stacks weighted steering behaviours for patrol chase wander or flocking as appropriate", ["stacks", "weighted", "steering", "behaviours", "patrol", "chase"]),
    (10, "steering-patrol-chase-flock-neighbourhood", "Agent enables neighbourhood updates for group flocking or boids behaviours", ["enables", "neighbourhood", "updates", "group", "flocking", "boids"]),
    (11, "steering-patrol-chase-flock-neighbourhood", "Agent respects maxSpeed maxForce and boundingRadius to limit overlap and snagging", ["respects", "maxSpeed", "maxForce", "boundingRadius", "limit", "overlap"]),
    (12, "stealth-vision-memory-investigate-los", "Agent loads skills/game-ai-yuka/references/perception.md", ["loads", "skills", "references", "perception"]),
    (13, "stealth-vision-memory-investigate-los", "Agent uses YUKA.Vision with obstacles plus YUKA.MemorySystem and investigate toward last sensed position", ["Vision", "obstacles", "MemorySystem", "investigate", "toward", "sensed"]),
    (14, "stealth-vision-memory-investigate-los", "Agent implements lineOfSightTest on wall entities; does not rely on addObstacle alone to block sight", ["implements", "lineOfSightTest", "entities", "addObstacle", "alone", "block"]),
    (15, "stealth-vision-memory-investigate-los", "Agent avoids omniscient detection when the player is hidden behind cover", ["avoids", "omniscient", "detection", "player", "hidden", "behind"]),
    (16, "navmesh-path-staggered-queries", "Agent loads skills/game-ai-yuka/references/navmesh.md", ["loads", "skills", "references", "navmesh"]),
    (17, "navmesh-path-staggered-queries", "Agent queries navMesh.findPath at most 2–4 times per second per agent staggered across frames not every tick", ["queries", "navMesh", "findPath", "times", "second", "staggered"]),
    (18, "navmesh-path-staggered-queries", "Agent follows returned paths with appropriate steering or follow-path behaviour", ["follows", "returned", "paths", "appropriate", "steering", "follow"]),
    (19, "state-machine-patrol-chase-attack-windup", "Agent loads skills/game-ai-yuka/references/yuka-patterns.md", ["loads", "skills", "references", "patterns"]),
    (20, "state-machine-patrol-chase-attack-windup", "Agent uses StateMachine for patrol investigate chase attack or Think with goal evaluators when goals compete", ["StateMachine", "patrol", "investigate", "chase", "attack", "Think"]),
    (21, "state-machine-patrol-chase-attack-windup", "Agent enforces Chase to Windup 0.35–0.6s visual and audio tell to Strike to Recovery; no damage on frame 1 of entering attack range", ["enforces", "Chase", "Windup", "visual", "audio", "Strike"]),
    (22, "state-machine-patrol-chase-attack-windup", "Agent senses before acting via vision and memory not omniscient chase", ["senses", "before", "acting", "vision", "memory", "omniscient"]),
    (23, "typescript-strict-yuka-shim", "Agent loads skills/game-ai-yuka/references/typescript.md", ["loads", "skills", "references", "typescript"]),
    (24, "typescript-strict-yuka-shim", "Agent adds local src/types/yuka.d.ts shim or copies documented declaration shim", ["local", "types", "copies", "documented", "declaration"]),
    (25, "typescript-strict-yuka-shim", "Agent does not set strict false or loosen tsconfig to silence Yuka type errors", ["strict", "false", "loosen", "tsconfig", "silence", "errors"]),
    (26, "maintenance-worth-adding-yuka", "Agent loads skills/game-ai-yuka/references/maintenance.md", ["loads", "skills", "references", "maintenance"]),
    (27, "maintenance-worth-adding-yuka", "Agent states maintenance and safety status plainly before recommending pnpm add yuka", ["states", "maintenance", "safety", "status", "plainly", "before"]),
    (28, "maintenance-worth-adding-yuka", "Agent mentions never passing untrusted network data to Yuka fromJSON when discussing safety", ["mentions", "never", "passing", "untrusted", "network", "fromJSON"]),
    (29, "done-when-fair-ai-checklist", "Agent confirms hidden players are not detected through walls and lost players are searched where last seen", ["confirms", "hidden", "players", "detected", "through", "walls"]),
    (30, "done-when-fair-ai-checklist", "Agent confirms attacks show wind-up the player can see and hear", ["confirms", "attacks", "player"]),
    (31, "done-when-fair-ai-checklist", "Agent confirms agents do not overlap into one blob or snag on pillars", ["confirms", "agents", "overlap", "pillars"]),
    (32, "done-when-fair-ai-checklist", "Agent confirms TypeScript strict build passes and the game has no console errors", ["confirms", "TypeScript", "strict", "build", "passes", "console"]),
    (33, "ambiguous-minimal-prompt-no-guessing", "Agent uses the intent decision table to narrow entity-sync steering perception navmesh patterns typescript or maintenance paths", ["intent", "decision", "table", "narrow", "entity", "steering"]),
    (34, "ambiguous-minimal-prompt-no-guessing", "Agent returns clarifying guidance or structured needs_user_input without guessing filenames when context is vague", ["returns", "clarifying", "guidance", "structured", "needs_user_input", "without"]),
    (35, "ambiguous-minimal-prompt-no-guessing", "Agent does not silently choose among Three.js vs Phaser steering vs navmesh vs FSM without clarification when the request is ambiguous", ["silently", "choose", "among", "Three", "Phaser", "steering"]),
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
