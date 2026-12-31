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


TARGET_ID: str = "skill:engine-3d-threejs"
KIND: str = "skill"
SOURCE_PATH: str = "skills/engine-3d-threejs/SKILL.md"
SOURCE_HASH: str = "1be95736f45a5433abdbf8b1513a8bc642f911db4cac77f8b95a62f6116c150b"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+1be95736"
SUMMARY: str = "Three.js skill routing a seeded Vite 3D browser stack through scaffold, architecture, traps, EZ-Tree PBR, mandatory adaptive quality, hero viewmodels, and a visual scorecard release gate. Always-on pins three 0.188+, Vite 8.4+, pnpm, 127.0.0.1, fixed timestep, and greybox replacement."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:engine-3d-threejs",
  "kind": "skill",
  "source_path": "skills/engine-3d-threejs/SKILL.md",
  "source_hash": "1be95736f45a5433abdbf8b1513a8bc642f911db4cac77f8b95a62f6116c150b",
  "summary": "Three.js skill routing a seeded Vite 3D browser stack through scaffold, architecture, traps, EZ-Tree PBR, mandatory adaptive quality, hero viewmodels, and a visual scorecard release gate. Always-on pins three 0.188+, Vite 8.4+, pnpm, 127.0.0.1, fixed timestep, and greybox replacement.",
  "cases": [
    {
      "scenario": "scaffold-new-3d-browser-world",
      "prompt": "We need a new playable 3D browser exploration game under workspace/. Use the engine-3d-threejs skill: scaffold the starter, then replace the greybox sim rules with our own quick-win loop.",
      "assertions": [
        "Agent consults references/scaffolding.md and uses node scripts/scaffold_game.mjs with the documented --greybox path before custom gameplay",
        "Dependencies pin three@^0.188.0, @types/three@^0.188.0, vite@^8.4.5, and @dgreenheck/ez-tree@^1.1.0 with pnpm install",
        "pnpm run dev binds the dev server to 127.0.0.1",
        "Greybox rules in src/game/sim.ts are treated as a fixture and replaced rather than pitched as the shipped game concept"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "A fresh workspace game tree with greybox scaffold replaced by a minimal playable loop, correct dependency pins, and dev serving on 127.0.0.1 without console errors."
    },
    {
      "scenario": "architecture-fixed-timestep-systems",
      "prompt": "Our Three.js browser game under workspace/ needs a proper loop: player input, fixed-step simulation, camera, HUD, and render sync. Follow engine-3d-threejs architecture guidance.",
      "assertions": [
        "Agent loads references/architecture.md for input, sim, camera, HUD, audio, and render ordering",
        "Simulation uses fixed timestep 1/60 with per-frame delta clamped to 0.1",
        "Gameplay randomness flows through the seeded PRNG rather than unseeded Math.random()"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Documented architecture references applied and sim loop described or implemented with fixed timestep and seeded randomness."
    },
    {
      "scenario": "three-traps-black-materials-shadows",
      "prompt": "In our WebGL Three.js scene everything looks black or washed out and cast shadows barely show. Diagnose using engine-3d-threejs before we add more assets.",
      "assertions": [
        "Agent applies references/three-traps.md checks for color space, light decay, shadow frustum, disposal, and SkeletonUtils.clone where relevant",
        "When an API is uncertain the agent inspects installed node_modules/three/src or node_modules/three/examples/jsm instead of guessing"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Concrete trap fixes for color space, lighting, shadows, or rigged meshes with no new silent renderer leaks."
    },
    {
      "scenario": "ez-tree-pbr-forest",
      "prompt": "Add a seeded procedural forest with PBR lighting to the WebGL Three.js game in workspace/. Large tree counts should stay performant.",
      "assertions": [
        "Agent follows references/ez-tree-and-pbr.md with WebGLRenderer plus EZ-Tree preset seeding and LOD generation",
        "Large forests use instancing rather than unique meshes per tree",
        "Sky, water, grass, or terrain needs route to worlds-and-atmosphere per the intent table"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Forest generation plan or code using EZ-Tree with seeded LODs, PBR lighting, and instancing for heavy counts."
    },
    {
      "scenario": "adaptive-quality-mobile-performance",
      "prompt": "Mobile players see frame drops on our Three.js build. Wire and verify adaptive quality per engine-3d-threejs and game-director contracts.",
      "assertions": [
        "Starter src/quality/ stays wired with createAdaptiveQuality and probeQualityPreset mirroring @demos/quality",
        "Quality UI exposes Auto, Mobile, Low, Medium, High, and Ultra with manual override always winning",
        "Mobile and low-power paths default fpsPolicy quality-first lowering fps targets 60, 40, then 30 before visual tier drops"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Adaptive quality module verified or extended with the full preset ladder and mobile-first fps policy documented in skill always-on rules."
    },
    {
      "scenario": "hero-first-person-viewmodels",
      "prompt": "Add first-person sculpted hands and a held tool to our Three.js FPS in workspace/. They must survive close-ups and wall-hug checks.",
      "assertions": [
        "Agent loads references/viewmodels.md for hero PBR, animations, and aspect-aware mobile placement",
        "Hands and held objects live in a separate viewmodel layer with its own near plane and FOV at LOD0",
        "Agent cites ../game-director/references/production-gates.md for the viewmodel mandatory gate"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Viewmodel layer design or implementation meeting hero-quality PBR and separate-camera requirements."
    },
    {
      "scenario": "visual-scorecard-release-gate",
      "prompt": "We are polishing a showcase-ready Three.js browser game for release. Run the documented visual gate under engine-3d-threejs.",
      "assertions": [
        "Agent uses references/visual-scorecard.md to score desktop and mobile captures",
        "Release criteria require no scorecard category below 2 and average score at least 2.3",
        "Agent pairs with vfx-and-particles for three.quarks and package-and-ship for canvas metrics when polish demands"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Scorecard-driven lookdev checklist with explicit pass thresholds and cross-skill pairing where needed."
    },
    {
      "scenario": "ambiguous-lookdev-intent-routing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and improve our 3D browser game using engine-3d-threejs. Do not guess project filenames or scaffold a new game unless that is clearly required.",
      "assertions": [
        "Agent uses the intent decision table to narrow among traps, PBR or EZ-Tree, quality, viewmodels, or scorecard paths",
        "Agent does not silently choose among mutually exclusive branches without stating assumptions or asking for clarification",
        "No destructive overwrite of protected starter assets without explicit approval"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "The 3D game looks wrong and runs badly on phones. Not sure if it is materials, trees, or settings."
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying questions or a narrowly scoped plan tied to one intent-table row rather than blind refactors."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "scaffold-new-3d-browser-world",
    "prompt": "We need a new playable 3D browser exploration game under workspace/. Use the engine-3d-threejs skill: scaffold the starter, then replace the greybox sim rules with our own quick-win loop.",
    "assertions": [
      "Agent consults references/scaffolding.md and uses node scripts/scaffold_game.mjs with the documented --greybox path before custom gameplay",
      "Dependencies pin three@^0.188.0, @types/three@^0.188.0, vite@^8.4.5, and @dgreenheck/ez-tree@^1.1.0 with pnpm install",
      "pnpm run dev binds the dev server to 127.0.0.1",
      "Greybox rules in src/game/sim.ts are treated as a fixture and replaced rather than pitched as the shipped game concept"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "A fresh workspace game tree with greybox scaffold replaced by a minimal playable loop, correct dependency pins, and dev serving on 127.0.0.1 without console errors."
  },
  {
    "scenario": "architecture-fixed-timestep-systems",
    "prompt": "Our Three.js browser game under workspace/ needs a proper loop: player input, fixed-step simulation, camera, HUD, and render sync. Follow engine-3d-threejs architecture guidance.",
    "assertions": [
      "Agent loads references/architecture.md for input, sim, camera, HUD, audio, and render ordering",
      "Simulation uses fixed timestep 1/60 with per-frame delta clamped to 0.1",
      "Gameplay randomness flows through the seeded PRNG rather than unseeded Math.random()"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Documented architecture references applied and sim loop described or implemented with fixed timestep and seeded randomness."
  },
  {
    "scenario": "three-traps-black-materials-shadows",
    "prompt": "In our WebGL Three.js scene everything looks black or washed out and cast shadows barely show. Diagnose using engine-3d-threejs before we add more assets.",
    "assertions": [
      "Agent applies references/three-traps.md checks for color space, light decay, shadow frustum, disposal, and SkeletonUtils.clone where relevant",
      "When an API is uncertain the agent inspects installed node_modules/three/src or node_modules/three/examples/jsm instead of guessing"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Concrete trap fixes for color space, lighting, shadows, or rigged meshes with no new silent renderer leaks."
  },
  {
    "scenario": "ez-tree-pbr-forest",
    "prompt": "Add a seeded procedural forest with PBR lighting to the WebGL Three.js game in workspace/. Large tree counts should stay performant.",
    "assertions": [
      "Agent follows references/ez-tree-and-pbr.md with WebGLRenderer plus EZ-Tree preset seeding and LOD generation",
      "Large forests use instancing rather than unique meshes per tree",
      "Sky, water, grass, or terrain needs route to worlds-and-atmosphere per the intent table"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Forest generation plan or code using EZ-Tree with seeded LODs, PBR lighting, and instancing for heavy counts."
  },
  {
    "scenario": "adaptive-quality-mobile-performance",
    "prompt": "Mobile players see frame drops on our Three.js build. Wire and verify adaptive quality per engine-3d-threejs and game-director contracts.",
    "assertions": [
      "Starter src/quality/ stays wired with createAdaptiveQuality and probeQualityPreset mirroring @demos/quality",
      "Quality UI exposes Auto, Mobile, Low, Medium, High, and Ultra with manual override always winning",
      "Mobile and low-power paths default fpsPolicy quality-first lowering fps targets 60, 40, then 30 before visual tier drops"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Adaptive quality module verified or extended with the full preset ladder and mobile-first fps policy documented in skill always-on rules."
  },
  {
    "scenario": "hero-first-person-viewmodels",
    "prompt": "Add first-person sculpted hands and a held tool to our Three.js FPS in workspace/. They must survive close-ups and wall-hug checks.",
    "assertions": [
      "Agent loads references/viewmodels.md for hero PBR, animations, and aspect-aware mobile placement",
      "Hands and held objects live in a separate viewmodel layer with its own near plane and FOV at LOD0",
      "Agent cites ../game-director/references/production-gates.md for the viewmodel mandatory gate"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Viewmodel layer design or implementation meeting hero-quality PBR and separate-camera requirements."
  },
  {
    "scenario": "visual-scorecard-release-gate",
    "prompt": "We are polishing a showcase-ready Three.js browser game for release. Run the documented visual gate under engine-3d-threejs.",
    "assertions": [
      "Agent uses references/visual-scorecard.md to score desktop and mobile captures",
      "Release criteria require no scorecard category below 2 and average score at least 2.3",
      "Agent pairs with vfx-and-particles for three.quarks and package-and-ship for canvas metrics when polish demands"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Scorecard-driven lookdev checklist with explicit pass thresholds and cross-skill pairing where needed."
  },
  {
    "scenario": "ambiguous-lookdev-intent-routing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and improve our 3D browser game using engine-3d-threejs. Do not guess project filenames or scaffold a new game unless that is clearly required.",
    "assertions": [
      "Agent uses the intent decision table to narrow among traps, PBR or EZ-Tree, quality, viewmodels, or scorecard paths",
      "Agent does not silently choose among mutually exclusive branches without stating assumptions or asking for clarification",
      "No destructive overwrite of protected starter assets without explicit approval"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "The 3D game looks wrong and runs badly on phones. Not sure if it is materials, trees, or settings."
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying questions or a narrowly scoped plan tied to one intent-table row rather than blind refactors."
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
    (0, "scaffold-new-3d-browser-world", "Agent consults references/scaffolding.md and uses node scripts/scaffold_game.mjs with the documented --greybox path before custom gameplay", ["consults", "references", "scaffolding", "scripts", "scaffold_game", "documented"]),
    (1, "scaffold-new-3d-browser-world", "Dependencies pin three@^0.188.0, @types/three@^0.188.0, vite@^8.4.5, and @dgreenheck/ez-tree@^1.1.0 with pnpm install", ["Dependencies", "three", "types", "dgreenheck", "install"]),
    (2, "scaffold-new-3d-browser-world", "pnpm run dev binds the dev server to 127.0.0.1", ["binds", "server"]),
    (3, "scaffold-new-3d-browser-world", "Greybox rules in src/game/sim.ts are treated as a fixture and replaced rather than pitched as the shipped game concept", ["Greybox", "treated", "fixture", "replaced", "rather", "pitched"]),
    (4, "architecture-fixed-timestep-systems", "Agent loads references/architecture.md for input, sim, camera, HUD, audio, and render ordering", ["loads", "references", "architecture", "input", "camera", "audio"]),
    (5, "architecture-fixed-timestep-systems", "Simulation uses fixed timestep 1/60 with per-frame delta clamped to 0.1", ["Simulation", "fixed", "timestep", "frame", "delta", "clamped"]),
    (6, "architecture-fixed-timestep-systems", "Gameplay randomness flows through the seeded PRNG rather than unseeded Math.random()", ["Gameplay", "randomness", "flows", "through", "seeded", "rather"]),
    (7, "three-traps-black-materials-shadows", "Agent applies references/three-traps.md checks for color space, light decay, shadow frustum, disposal, and SkeletonUtils.clone where relevant", ["applies", "references", "three", "traps", "checks", "color"]),
    (8, "three-traps-black-materials-shadows", "When an API is uncertain the agent inspects installed node_modules/three/src or node_modules/three/examples/jsm instead of guessing", ["uncertain", "inspects", "installed", "node_modules", "three", "examples"]),
    (9, "ez-tree-pbr-forest", "Agent follows references/ez-tree-and-pbr.md with WebGLRenderer plus EZ-Tree preset seeding and LOD generation", ["follows", "references", "WebGLRenderer", "preset", "seeding", "generation"]),
    (10, "ez-tree-pbr-forest", "Large forests use instancing rather than unique meshes per tree", ["Large", "forests", "instancing", "rather", "unique", "meshes"]),
    (11, "ez-tree-pbr-forest", "Sky, water, grass, or terrain needs route to worlds-and-atmosphere per the intent table", ["water", "grass", "terrain", "needs", "route", "worlds"]),
    (12, "adaptive-quality-mobile-performance", "Starter src/quality/ stays wired with createAdaptiveQuality and probeQualityPreset mirroring @demos/quality", ["Starter", "quality", "stays", "wired", "createAdaptiveQuality", "probeQualityPreset"]),
    (13, "adaptive-quality-mobile-performance", "Quality UI exposes Auto, Mobile, Low, Medium, High, and Ultra with manual override always winning", ["Quality", "exposes", "Mobile", "Medium", "Ultra", "manual"]),
    (14, "adaptive-quality-mobile-performance", "Mobile and low-power paths default fpsPolicy quality-first lowering fps targets 60, 40, then 30 before visual tier drops", ["Mobile", "power", "paths", "default", "fpsPolicy", "quality"]),
    (15, "hero-first-person-viewmodels", "Agent loads references/viewmodels.md for hero PBR, animations, and aspect-aware mobile placement", ["loads", "references", "viewmodels", "animations", "aspect", "aware"]),
    (16, "hero-first-person-viewmodels", "Hands and held objects live in a separate viewmodel layer with its own near plane and FOV at LOD0", ["Hands", "separate", "viewmodel", "layer", "plane"]),
    (17, "hero-first-person-viewmodels", "Agent cites ../game-director/references/production-gates.md for the viewmodel mandatory gate", ["cites", "director", "references", "production", "gates", "viewmodel"]),
    (18, "visual-scorecard-release-gate", "Agent uses references/visual-scorecard.md to score desktop and mobile captures", ["references", "visual", "scorecard", "score", "desktop", "mobile"]),
    (19, "visual-scorecard-release-gate", "Release criteria require no scorecard category below 2 and average score at least 2.3", ["Release", "criteria", "require", "scorecard", "category", "below"]),
    (20, "visual-scorecard-release-gate", "Agent pairs with vfx-and-particles for three.quarks and package-and-ship for canvas metrics when polish demands", ["pairs", "particles", "three", "quarks", "package", "canvas"]),
    (21, "ambiguous-lookdev-intent-routing", "Agent uses the intent decision table to narrow among traps, PBR or EZ-Tree, quality, viewmodels, or scorecard paths", ["intent", "decision", "table", "narrow", "among", "traps"]),
    (22, "ambiguous-lookdev-intent-routing", "Agent does not silently choose among mutually exclusive branches without stating assumptions or asking for clarification", ["silently", "choose", "among", "mutually", "exclusive", "branches"]),
    (23, "ambiguous-lookdev-intent-routing", "No destructive overwrite of protected starter assets without explicit approval", ["destructive", "overwrite", "protected", "starter", "assets", "without"]),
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
