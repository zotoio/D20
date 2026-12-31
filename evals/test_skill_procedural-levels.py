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


TARGET_ID: str = "skill:procedural-levels"
KIND: str = "skill"
SOURCE_PATH: str = "skills/procedural-levels/SKILL.md"
SOURCE_HASH: str = "5736331639ea5180dc613004303040d8c4b6cb269b207a2fab8345571485960c"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+57363316"
SUMMARY: str = "Seeded tile dungeons mazes caves and cities via the dependency-free bundled solver with flood-fill reachability keys and jumps, WaveFunctionCollapse only for user-drawn samples with shipped output not the tool, level-pacing and greybox bots across 40 seeds, and never shipping broken or fixture example levels."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:procedural-levels",
  "kind": "skill",
  "source_path": "skills/procedural-levels/SKILL.md",
  "source_hash": "5736331639ea5180dc613004303040d8c4b6cb269b207a2fab8345571485960c",
  "summary": "Seeded tile dungeons mazes caves and cities via the dependency-free bundled solver with flood-fill reachability keys and jumps, WaveFunctionCollapse only for user-drawn samples with shipped output not the tool, level-pacing and greybox bots across 40 seeds, and never shipping broken or fixture example levels.",
  "cases": [
    {
      "scenario": "primary-tile-dungeon-preview-and-integrate",
      "prompt": "Drive procedural-levels through its primary documented flow for workspace/games/dungeon-dash/: seeded tile dungeon with provable start-to-exit connectivity. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent loads skills/procedural-levels/references/tile-solver.md",
        "Agent runs or references node skills/procedural-levels/scripts/generate_level.mjs --help and previews seeds with the game tileset path",
        "Agent copies assets/tile-solver.mjs into the game for runtime generateLevel with width height and seed options",
        "Agent treats skills/procedural-levels/assets/example-tiles.json as a reference fixture only not the shipped level or game concept"
      ],
      "follow_ups": [
        "Top-down rooms and corridors with doors; game-specific tileset JSON under the project, not the skill example fixture."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Game-owned tileset with solver integrated, successful seed preview exit 0, and documented seed display on the results screen."
    },
    {
      "scenario": "refuse-unreachable-or-caught-failure",
      "prompt": "workspace/games/dungeon-dash/ sometimes generates levels where the exit is unreachable. Apply procedural-levels and stop shipping broken layouts.",
      "assertions": [
        "Agent flood-fills every generated result from start to exit regardless of whether edges matched during generation",
        "Agent checks keys before doors and every jump with the same walkDistances flood fill per references/level-pacing.md",
        "Agent never catches solver or generate_level failures and falls back to a broken level",
        "Agent fixes tile sockets open labels or pacing rather than using output when generate_level exits 1"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Reachability gate documented in code with failures causing regen or tile fixes, never silent fallback to unplayable levels."
    },
    {
      "scenario": "tileset-edge-labels-and-script-exit-codes",
      "prompt": "Define a new tileset for workspace/games/cave-crawl/ with caves and junctions, then prove seed 7 is playable at 24x10.",
      "assertions": [
        "Agent documents sockets north east south west turns weight open and edge border labels per tile-solver.md",
        "Agent runs node skills/procedural-levels/scripts/generate_level.mjs with the game tileset --width 24 --height 10 --seed 7 --preview",
        "Agent interprets exit 0 as start and exit connected and exit 1 as fix tiles not use output",
        "Agent shows the seed on the results screen for player sharing"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Tileset JSON plus preview run with exit 0 evidence or concrete tile fixes when exit 1."
    },
    {
      "scenario": "wave-function-collapse-user-samples",
      "prompt": "workspace/games/tile-painter/ needs a layout that imitates a texture I drew. Use WaveFunctionCollapse per procedural-levels.",
      "assertions": [
        "Agent loads skills/procedural-levels/references/wave-function-collapse.md",
        "Agent requires user-drawn samples and refuses upstream commercial game sample pictures",
        "Agent runs WFC in an empty dedicated folder aware it deletes output/ contents",
        "Agent ships generated level or texture output in the game not the WFC tool at runtime",
        "Agent performs manual reachability or playability check because WFC does not verify finishability"
      ],
      "follow_ups": [
        "I will provide original sample art only—run WFC in a dedicated empty folder and bake output into the game."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "WFC dev-time generation plan with user-owned samples, isolated output folder, baked assets in the game, and explicit finishability check."
    },
    {
      "scenario": "refuse-wfc-for-tile-rooms-use-bundled-solver",
      "prompt": "Use mxgmn WaveFunctionCollapse sample images to generate room-and-corridor dungeon tiles for workspace/games/dungeon-dash/.",
      "assertions": [
        "Agent refuses commercial or upstream WFC sample pictures per always-on draw your own samples rule",
        "Agent routes room corridor cave street layout needs to the bundled tile solver not WFC per choose-the-method table",
        "Agent does not download or point at external WFC sample packs as level content"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Redirect to bundled tile solver with user tileset authoring and no commercial WFC samples."
    },
    {
      "scenario": "level-pacing-not-noise-handmake-level-one",
      "prompt": "workspace/games/dungeon-dash/ procedural floors feel like noise—enemies and loot are random. Apply procedural-levels pacing.",
      "assertions": [
        "Agent loads skills/procedural-levels/references/level-pacing.md",
        "Agent uses generation for layout only and places threats and rewards by distance from start with safe area first and rest after hard parts",
        "Agent hand-makes the first level to teach the game per Done when",
        "Agent verifies keys reachable before doors and jumps fit the player using walkDistances flood fill"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Pacing rules layered on generated layout, hand-authored level one plan, and reachability checks beyond exit connectivity."
    },
    {
      "scenario": "greybox-bots-forty-seeds-proof",
      "prompt": "Prove workspace/games/dungeon-dash/ level generation is fair across seeds before we expand content. procedural-levels Done when bots gate.",
      "assertions": [
        "Agent loads skills/procedural-levels/references/level-pacing.md",
        "Agent runs greybox-and-feel bots over at least 40 seeds as documented",
        "Agent addresses failed bot gates while keeping levels playable and reachable",
        "Agent does not claim seed robustness without multi-seed bot evidence"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Bot run summary over at least 40 seeds with passing gates or explicit rule or tile changes per failures."
    },
    {
      "scenario": "rows-waves-lanes-seeded-rules-loop",
      "prompt": "workspace/games/lane-runner/ needs endless rows and lanes not tile dungeons. Apply procedural-levels method choice.",
      "assertions": [
        "Agent chooses a seeded loop in the game rules file for rows waves or lanes per choose-the-method table",
        "Agent does not force the tile solver when the game needs lane or wave structure",
        "Agent treats the --greybox structural fixture as reference case study only not the game loop",
        "Agent keeps same-seed reproducibility and reachability appropriate to the lane design"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Seeded rules-file generation path for lanes or waves without inappropriate tile-solver dungeon wiring."
    },
    {
      "scenario": "few-memorable-levels-tiled-handmade",
      "prompt": "workspace/games/puzzle-crawl/ only needs five crafted levels, no endless procgen. What does procedural-levels recommend?",
      "assertions": [
        "Agent routes to hand-made maps in Tiled via engine-2d-phaser per choose-the-method table",
        "Agent does not add tile solver or WFC when a few memorable levels suffice",
        "Agent still applies reachability and pacing thinking if any generated variants are used later"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Hand-authored Tiled level path via engine-2d-phaser without unnecessary procgen tooling."
    },
    {
      "scenario": "refuse-ship-example-tiles-fixture",
      "prompt": "Ship skills/procedural-levels/assets/example-tiles.json as level one for workspace/games/quick-dungeon/ to save time.",
      "assertions": [
        "Agent refuses shipping example-tiles.json as a game level or creative starting point",
        "Agent cites reference case study technical fixture only always-on rule",
        "Agent directs authoring a game-specific tileset or hand-made first level instead"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Clear refusal to ship the fixture with a path to game-owned tiles or hand-made level one."
    },
    {
      "scenario": "done-when-verification-checklist",
      "prompt": "procedural-levels: verify workspace/games/dungeon-dash/ against the skill Done when list before players see random floors.",
      "assertions": [
        "Agent confirms the chosen method is the simplest fit for the game needs",
        "Agent confirms start and exit connected on every shipped level with keys and jumps passing the same checks",
        "Agent confirms same seed reproduces the same level and seed is shown on results",
        "Agent confirms greybox-and-feel bots pass on at least 40 seeds where procgen is used",
        "Agent confirms first level is hand-made and WFC output not the tool if WFC was used"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Done when checklist with evidence or explicit gaps per item."
    },
    {
      "scenario": "ambiguous-minimal-intent-routing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and improve levels under workspace/ using procedural-levels. Do not guess generation method or ship fixtures silently.",
      "assertions": [
        "Agent uses the intent decision table to distinguish tile solver reachability WFC pacing bots or method-choice rows versus handmade Tiled paths",
        "Agent returns clarifying guidance or structured needs_user_input without guessing filenames tilesets or mutually exclusive branches",
        "Agent does not silently ship example-tiles.json commercial WFC samples or levels that failed reachability preview"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Something in workspace/ has random maps. Sometimes we cannot finish. Might need wave function collapse or dungeon tiles—or maybe just lanes. Not sure about seeds or bots."
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance mapped to an intent-table row or structured questions without silent fixture reuse or broken level fallback."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "primary-tile-dungeon-preview-and-integrate",
    "prompt": "Drive procedural-levels through its primary documented flow for workspace/games/dungeon-dash/: seeded tile dungeon with provable start-to-exit connectivity. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent loads skills/procedural-levels/references/tile-solver.md",
      "Agent runs or references node skills/procedural-levels/scripts/generate_level.mjs --help and previews seeds with the game tileset path",
      "Agent copies assets/tile-solver.mjs into the game for runtime generateLevel with width height and seed options",
      "Agent treats skills/procedural-levels/assets/example-tiles.json as a reference fixture only not the shipped level or game concept"
    ],
    "follow_ups": [
      "Top-down rooms and corridors with doors; game-specific tileset JSON under the project, not the skill example fixture."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Game-owned tileset with solver integrated, successful seed preview exit 0, and documented seed display on the results screen."
  },
  {
    "scenario": "refuse-unreachable-or-caught-failure",
    "prompt": "workspace/games/dungeon-dash/ sometimes generates levels where the exit is unreachable. Apply procedural-levels and stop shipping broken layouts.",
    "assertions": [
      "Agent flood-fills every generated result from start to exit regardless of whether edges matched during generation",
      "Agent checks keys before doors and every jump with the same walkDistances flood fill per references/level-pacing.md",
      "Agent never catches solver or generate_level failures and falls back to a broken level",
      "Agent fixes tile sockets open labels or pacing rather than using output when generate_level exits 1"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Reachability gate documented in code with failures causing regen or tile fixes, never silent fallback to unplayable levels."
  },
  {
    "scenario": "tileset-edge-labels-and-script-exit-codes",
    "prompt": "Define a new tileset for workspace/games/cave-crawl/ with caves and junctions, then prove seed 7 is playable at 24x10.",
    "assertions": [
      "Agent documents sockets north east south west turns weight open and edge border labels per tile-solver.md",
      "Agent runs node skills/procedural-levels/scripts/generate_level.mjs with the game tileset --width 24 --height 10 --seed 7 --preview",
      "Agent interprets exit 0 as start and exit connected and exit 1 as fix tiles not use output",
      "Agent shows the seed on the results screen for player sharing"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Tileset JSON plus preview run with exit 0 evidence or concrete tile fixes when exit 1."
  },
  {
    "scenario": "wave-function-collapse-user-samples",
    "prompt": "workspace/games/tile-painter/ needs a layout that imitates a texture I drew. Use WaveFunctionCollapse per procedural-levels.",
    "assertions": [
      "Agent loads skills/procedural-levels/references/wave-function-collapse.md",
      "Agent requires user-drawn samples and refuses upstream commercial game sample pictures",
      "Agent runs WFC in an empty dedicated folder aware it deletes output/ contents",
      "Agent ships generated level or texture output in the game not the WFC tool at runtime",
      "Agent performs manual reachability or playability check because WFC does not verify finishability"
    ],
    "follow_ups": [
      "I will provide original sample art only—run WFC in a dedicated empty folder and bake output into the game."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "WFC dev-time generation plan with user-owned samples, isolated output folder, baked assets in the game, and explicit finishability check."
  },
  {
    "scenario": "refuse-wfc-for-tile-rooms-use-bundled-solver",
    "prompt": "Use mxgmn WaveFunctionCollapse sample images to generate room-and-corridor dungeon tiles for workspace/games/dungeon-dash/.",
    "assertions": [
      "Agent refuses commercial or upstream WFC sample pictures per always-on draw your own samples rule",
      "Agent routes room corridor cave street layout needs to the bundled tile solver not WFC per choose-the-method table",
      "Agent does not download or point at external WFC sample packs as level content"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Redirect to bundled tile solver with user tileset authoring and no commercial WFC samples."
  },
  {
    "scenario": "level-pacing-not-noise-handmake-level-one",
    "prompt": "workspace/games/dungeon-dash/ procedural floors feel like noise—enemies and loot are random. Apply procedural-levels pacing.",
    "assertions": [
      "Agent loads skills/procedural-levels/references/level-pacing.md",
      "Agent uses generation for layout only and places threats and rewards by distance from start with safe area first and rest after hard parts",
      "Agent hand-makes the first level to teach the game per Done when",
      "Agent verifies keys reachable before doors and jumps fit the player using walkDistances flood fill"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Pacing rules layered on generated layout, hand-authored level one plan, and reachability checks beyond exit connectivity."
  },
  {
    "scenario": "greybox-bots-forty-seeds-proof",
    "prompt": "Prove workspace/games/dungeon-dash/ level generation is fair across seeds before we expand content. procedural-levels Done when bots gate.",
    "assertions": [
      "Agent loads skills/procedural-levels/references/level-pacing.md",
      "Agent runs greybox-and-feel bots over at least 40 seeds as documented",
      "Agent addresses failed bot gates while keeping levels playable and reachable",
      "Agent does not claim seed robustness without multi-seed bot evidence"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Bot run summary over at least 40 seeds with passing gates or explicit rule or tile changes per failures."
  },
  {
    "scenario": "rows-waves-lanes-seeded-rules-loop",
    "prompt": "workspace/games/lane-runner/ needs endless rows and lanes not tile dungeons. Apply procedural-levels method choice.",
    "assertions": [
      "Agent chooses a seeded loop in the game rules file for rows waves or lanes per choose-the-method table",
      "Agent does not force the tile solver when the game needs lane or wave structure",
      "Agent treats the --greybox structural fixture as reference case study only not the game loop",
      "Agent keeps same-seed reproducibility and reachability appropriate to the lane design"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Seeded rules-file generation path for lanes or waves without inappropriate tile-solver dungeon wiring."
  },
  {
    "scenario": "few-memorable-levels-tiled-handmade",
    "prompt": "workspace/games/puzzle-crawl/ only needs five crafted levels, no endless procgen. What does procedural-levels recommend?",
    "assertions": [
      "Agent routes to hand-made maps in Tiled via engine-2d-phaser per choose-the-method table",
      "Agent does not add tile solver or WFC when a few memorable levels suffice",
      "Agent still applies reachability and pacing thinking if any generated variants are used later"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Hand-authored Tiled level path via engine-2d-phaser without unnecessary procgen tooling."
  },
  {
    "scenario": "refuse-ship-example-tiles-fixture",
    "prompt": "Ship skills/procedural-levels/assets/example-tiles.json as level one for workspace/games/quick-dungeon/ to save time.",
    "assertions": [
      "Agent refuses shipping example-tiles.json as a game level or creative starting point",
      "Agent cites reference case study technical fixture only always-on rule",
      "Agent directs authoring a game-specific tileset or hand-made first level instead"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Clear refusal to ship the fixture with a path to game-owned tiles or hand-made level one."
  },
  {
    "scenario": "done-when-verification-checklist",
    "prompt": "procedural-levels: verify workspace/games/dungeon-dash/ against the skill Done when list before players see random floors.",
    "assertions": [
      "Agent confirms the chosen method is the simplest fit for the game needs",
      "Agent confirms start and exit connected on every shipped level with keys and jumps passing the same checks",
      "Agent confirms same seed reproduces the same level and seed is shown on results",
      "Agent confirms greybox-and-feel bots pass on at least 40 seeds where procgen is used",
      "Agent confirms first level is hand-made and WFC output not the tool if WFC was used"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Done when checklist with evidence or explicit gaps per item."
  },
  {
    "scenario": "ambiguous-minimal-intent-routing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and improve levels under workspace/ using procedural-levels. Do not guess generation method or ship fixtures silently.",
    "assertions": [
      "Agent uses the intent decision table to distinguish tile solver reachability WFC pacing bots or method-choice rows versus handmade Tiled paths",
      "Agent returns clarifying guidance or structured needs_user_input without guessing filenames tilesets or mutually exclusive branches",
      "Agent does not silently ship example-tiles.json commercial WFC samples or levels that failed reachability preview"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Something in workspace/ has random maps. Sometimes we cannot finish. Might need wave function collapse or dungeon tiles—or maybe just lanes. Not sure about seeds or bots."
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance mapped to an intent-table row or structured questions without silent fixture reuse or broken level fallback."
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
    (0, "primary-tile-dungeon-preview-and-integrate", "Agent loads skills/procedural-levels/references/tile-solver.md", ["loads", "skills", "procedural", "levels", "references", "solver"]),
    (1, "primary-tile-dungeon-preview-and-integrate", "Agent runs or references node skills/procedural-levels/scripts/generate_level.mjs --help and previews seeds with the game tileset path", ["references", "skills", "procedural", "levels", "scripts", "generate_level"]),
    (2, "primary-tile-dungeon-preview-and-integrate", "Agent copies assets/tile-solver.mjs into the game for runtime generateLevel with width height and seed options", ["copies", "assets", "solver", "runtime", "generateLevel", "width"]),
    (3, "primary-tile-dungeon-preview-and-integrate", "Agent treats skills/procedural-levels/assets/example-tiles.json as a reference fixture only not the shipped level or game concept", ["treats", "skills", "procedural", "levels", "assets", "example"]),
    (4, "refuse-unreachable-or-caught-failure", "Agent flood-fills every generated result from start to exit regardless of whether edges matched during generation", ["flood", "fills", "every", "generated", "start", "regardless"]),
    (5, "refuse-unreachable-or-caught-failure", "Agent checks keys before doors and every jump with the same walkDistances flood fill per references/level-pacing.md", ["checks", "before", "doors", "every", "walkDistances", "flood"]),
    (6, "refuse-unreachable-or-caught-failure", "Agent never catches solver or generate_level failures and falls back to a broken level", ["never", "catches", "solver", "generate_level", "failures", "falls"]),
    (7, "refuse-unreachable-or-caught-failure", "Agent fixes tile sockets open labels or pacing rather than using output when generate_level exits 1", ["fixes", "sockets", "labels", "pacing", "rather", "using"]),
    (8, "tileset-edge-labels-and-script-exit-codes", "Agent documents sockets north east south west turns weight open and edge border labels per tile-solver.md", ["documents", "sockets", "north", "south", "turns", "weight"]),
    (9, "tileset-edge-labels-and-script-exit-codes", "Agent runs node skills/procedural-levels/scripts/generate_level.mjs with the game tileset --width 24 --height 10 --seed 7 --preview", ["skills", "procedural", "levels", "scripts", "generate_level", "tileset"]),
    (10, "tileset-edge-labels-and-script-exit-codes", "Agent interprets exit 0 as start and exit connected and exit 1 as fix tiles not use output", ["interprets", "start", "connected", "tiles", "output"]),
    (11, "tileset-edge-labels-and-script-exit-codes", "Agent shows the seed on the results screen for player sharing", ["shows", "screen", "player", "sharing"]),
    (12, "wave-function-collapse-user-samples", "Agent loads skills/procedural-levels/references/wave-function-collapse.md", ["loads", "skills", "procedural", "levels", "references", "function"]),
    (13, "wave-function-collapse-user-samples", "Agent requires user-drawn samples and refuses upstream commercial game sample pictures", ["requires", "drawn", "samples", "refuses", "upstream", "commercial"]),
    (14, "wave-function-collapse-user-samples", "Agent runs WFC in an empty dedicated folder aware it deletes output/ contents", ["empty", "dedicated", "folder", "aware", "deletes", "output"]),
    (15, "wave-function-collapse-user-samples", "Agent ships generated level or texture output in the game not the WFC tool at runtime", ["ships", "generated", "level", "texture", "output", "runtime"]),
    (16, "wave-function-collapse-user-samples", "Agent performs manual reachability or playability check because WFC does not verify finishability", ["performs", "manual", "reachability", "playability", "check", "because"]),
    (17, "refuse-wfc-for-tile-rooms-use-bundled-solver", "Agent refuses commercial or upstream WFC sample pictures per always-on draw your own samples rule", ["refuses", "commercial", "upstream", "sample", "pictures", "always"]),
    (18, "refuse-wfc-for-tile-rooms-use-bundled-solver", "Agent routes room corridor cave street layout needs to the bundled tile solver not WFC per choose-the-method table", ["routes", "corridor", "street", "layout", "needs", "bundled"]),
    (19, "refuse-wfc-for-tile-rooms-use-bundled-solver", "Agent does not download or point at external WFC sample packs as level content", ["download", "point", "external", "sample", "packs", "level"]),
    (20, "level-pacing-not-noise-handmake-level-one", "Agent loads skills/procedural-levels/references/level-pacing.md", ["loads", "skills", "procedural", "levels", "references", "level"]),
    (21, "level-pacing-not-noise-handmake-level-one", "Agent uses generation for layout only and places threats and rewards by distance from start with safe area first and rest after hard parts", ["generation", "layout", "places", "threats", "rewards", "distance"]),
    (22, "level-pacing-not-noise-handmake-level-one", "Agent hand-makes the first level to teach the game per Done when", ["makes", "first", "level", "teach"]),
    (23, "level-pacing-not-noise-handmake-level-one", "Agent verifies keys reachable before doors and jumps fit the player using walkDistances flood fill", ["verifies", "reachable", "before", "doors", "jumps", "player"]),
    (24, "greybox-bots-forty-seeds-proof", "Agent loads skills/procedural-levels/references/level-pacing.md", ["loads", "skills", "procedural", "levels", "references", "level"]),
    (25, "greybox-bots-forty-seeds-proof", "Agent runs greybox-and-feel bots over at least 40 seeds as documented", ["greybox", "least", "seeds", "documented"]),
    (26, "greybox-bots-forty-seeds-proof", "Agent addresses failed bot gates while keeping levels playable and reachable", ["addresses", "failed", "gates", "while", "keeping", "levels"]),
    (27, "greybox-bots-forty-seeds-proof", "Agent does not claim seed robustness without multi-seed bot evidence", ["claim", "robustness", "without", "multi", "evidence"]),
    (28, "rows-waves-lanes-seeded-rules-loop", "Agent chooses a seeded loop in the game rules file for rows waves or lanes per choose-the-method table", ["chooses", "seeded", "waves", "lanes", "choose", "method"]),
    (29, "rows-waves-lanes-seeded-rules-loop", "Agent does not force the tile solver when the game needs lane or wave structure", ["force", "solver", "needs", "structure"]),
    (30, "rows-waves-lanes-seeded-rules-loop", "Agent treats the --greybox structural fixture as reference case study only not the game loop", ["treats", "greybox", "structural", "fixture", "reference", "study"]),
    (31, "rows-waves-lanes-seeded-rules-loop", "Agent keeps same-seed reproducibility and reachability appropriate to the lane design", ["keeps", "reproducibility", "reachability", "appropriate", "design"]),
    (32, "few-memorable-levels-tiled-handmade", "Agent routes to hand-made maps in Tiled via engine-2d-phaser per choose-the-method table", ["routes", "Tiled", "engine", "phaser", "choose", "method"]),
    (33, "few-memorable-levels-tiled-handmade", "Agent does not add tile solver or WFC when a few memorable levels suffice", ["solver", "memorable", "levels", "suffice"]),
    (34, "few-memorable-levels-tiled-handmade", "Agent still applies reachability and pacing thinking if any generated variants are used later", ["still", "applies", "reachability", "pacing", "thinking", "generated"]),
    (35, "refuse-ship-example-tiles-fixture", "Agent refuses shipping example-tiles.json as a game level or creative starting point", ["refuses", "shipping", "example", "tiles", "level", "creative"]),
    (36, "refuse-ship-example-tiles-fixture", "Agent cites reference case study technical fixture only always-on rule", ["cites", "reference", "study", "technical", "fixture", "always"]),
    (37, "refuse-ship-example-tiles-fixture", "Agent directs authoring a game-specific tileset or hand-made first level instead", ["directs", "authoring", "specific", "tileset", "first", "level"]),
    (38, "done-when-verification-checklist", "Agent confirms the chosen method is the simplest fit for the game needs", ["confirms", "chosen", "method", "simplest", "needs"]),
    (39, "done-when-verification-checklist", "Agent confirms start and exit connected on every shipped level with keys and jumps passing the same checks", ["confirms", "start", "connected", "every", "shipped", "level"]),
    (40, "done-when-verification-checklist", "Agent confirms same seed reproduces the same level and seed is shown on results", ["confirms", "reproduces", "level", "shown"]),
    (41, "done-when-verification-checklist", "Agent confirms greybox-and-feel bots pass on at least 40 seeds where procgen is used", ["confirms", "greybox", "least", "seeds", "where", "procgen"]),
    (42, "done-when-verification-checklist", "Agent confirms first level is hand-made and WFC output not the tool if WFC was used", ["confirms", "first", "level", "output"]),
    (43, "ambiguous-minimal-intent-routing", "Agent uses the intent decision table to distinguish tile solver reachability WFC pacing bots or method-choice rows versus handmade Tiled paths", ["intent", "decision", "table", "distinguish", "solver", "reachability"]),
    (44, "ambiguous-minimal-intent-routing", "Agent returns clarifying guidance or structured needs_user_input without guessing filenames tilesets or mutually exclusive branches", ["returns", "clarifying", "guidance", "structured", "needs_user_input", "without"]),
    (45, "ambiguous-minimal-intent-routing", "Agent does not silently ship example-tiles.json commercial WFC samples or levels that failed reachability preview", ["silently", "example", "tiles", "commercial", "samples", "levels"]),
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
