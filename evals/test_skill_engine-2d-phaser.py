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


TARGET_ID: str = "skill:engine-2d-phaser"
KIND: str = "skill"
SOURCE_PATH: str = "skills/engine-2d-phaser/SKILL.md"
SOURCE_HASH: str = "5908a149acf417b171a8a76d66d599b67eb40bf486562b04d5566520b93dc520"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+5908a149"
SUMMARY: str = "Phaser 4 (v4.3+) with Vite vanilla-ts and pnpm for 2D browser and mobile games: mandatory adaptive quality, Tiled JSON tilemaps, Pixelorama headless exports, Arcade vs Rapier physics routing, v4-only APIs with loopback dev bind, greybox until greybox-and-feel passes, and security gates for untrusted art and Tiled project scripts."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:engine-2d-phaser",
  "kind": "skill",
  "source_path": "skills/engine-2d-phaser/SKILL.md",
  "source_hash": "5908a149acf417b171a8a76d66d599b67eb40bf486562b04d5566520b93dc520",
  "summary": "Phaser 4 (v4.3+) with Vite vanilla-ts and pnpm for 2D browser and mobile games: mandatory adaptive quality, Tiled JSON tilemaps, Pixelorama headless exports, Arcade vs Rapier physics routing, v4-only APIs with loopback dev bind, greybox until greybox-and-feel passes, and security gates for untrusted art and Tiled project scripts.",
  "cases": [
    {
      "scenario": "Scaffold new 2D web game with Phaser 4 and loopback Vite",
      "prompt": "Use engine-2d-phaser for workspace/games/pixel-hopper: new mobile-friendly 2D platformer. Scaffold the project and wire a playable greybox scene. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent loads skills/engine-2d-phaser/references/phaser-setup.md before scaffolding",
        "Agent uses pnpm with phaser at ^4.3.0 and vite at ^8.4.5 and TypeScript vanilla-ts template",
        "Agent binds the Vite dev server to 127.0.0.1 not 0.0.0.0",
        "Agent does not write Phaser 3 APIs or legacy config patterns"
      ],
      "follow_ups": [
        "Arcade physics is fine for AABB platforms.",
        "Stay on greybox shapes until greybox-and-feel fun check passes."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Vite plus Phaser 4 project runs on loopback with zero console errors and no Phaser 3 usage."
    },
    {
      "scenario": "Port Phaser 3 patterns to v4 scale sizing and SHUTDOWN cleanup",
      "prompt": "workspace/games/pixel-hopper still uses Phaser 3 resize hacks and duplicate pointer listeners after scene restart. Apply engine-2d-phaser to fix layout touch and listener leaks for Phaser 4.",
      "assertions": [
        "Agent loads skills/engine-2d-phaser/references/phaser4-traps.md",
        "Agent sizes layout from this.scale rather than hard-coded canvas dimensions",
        "Agent enables pixelArt mode when appropriate for pixel-art games",
        "Agent cleans up listeners on SHUTDOWN so restarting a scene leaves no duplicate handlers",
        "Agent consults node_modules/phaser/types/phaser.d.ts or node_modules/phaser/skills/ when an API is uncertain"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Scene layout follows this.scale on desktop and mobile and restarts without duplicate listeners."
    },
    {
      "scenario": "Choose Rapier 2D for polygon joints and CCD stacks",
      "prompt": "For workspace/games/block-stacker we need rotating polygon stacks joints and continuous collision. Pick physics per engine-2d-phaser.",
      "assertions": [
        "Agent loads skills/engine-2d-phaser/references/phaser4-traps.md",
        "Agent selects Rapier 2D for polygons joints stacks or CCD rather than default Arcade-only setup",
        "Agent explains Arcade Physics is for AABB or circle games when contrasting the choice"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Physics plan uses Rapier 2D for polygon stack gameplay with rationale against Arcade-only AABB."
    },
    {
      "scenario": "Wire adaptive quality governor with manual override",
      "prompt": "workspace/games/topdown-quest stutters on mobile. Follow engine-2d-phaser to copy or import the quality module and drive scale filters particles and camera from the governor.",
      "assertions": [
        "Agent loads skills/engine-2d-phaser/references/phaser-setup.md",
        "Agent loads skills/game-director/references/adaptive-quality.md for the @demos/quality contract",
        "Agent keeps Auto Mobile Low Medium High Ultra presets with manual override winning over auto",
        "Agent ties frame rate and mobile performance settings to the quality governor not ad-hoc one-off toggles"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Adaptive quality module is wired with working manual override and governor-driven rendering settings."
    },
    {
      "scenario": "Load Tiled JSON tilemap with collides and procedural grid mapping",
      "prompt": "Import workspace/games/dungeon-dash/art-src/levels/test-level.tmj into Phaser 4. Set colliding tiles and map procedural-levels solver grid output to tile numbers.",
      "assertions": [
        "Agent loads skills/engine-2d-phaser/references/tiled-pixelorama-pipeline.md",
        "Agent exports or uses Tiled JSON and loads it in Phaser 4 not raw .tmx in public at runtime",
        "Agent configures collides tiles for collision layers",
        "Agent references procedural-levels skill for mapping solver grids to tile indices",
        "Agent keeps source art outside public/ and ships only exported PNG and JSON assets"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Playable tilemap loads from exported JSON with correct collision and procedural tile mapping."
    },
    {
      "scenario": "Pixelorama headless spritesheet export from art-src",
      "prompt": "workspace/games/sprite-brawl has hero.pxo under art-src/. Export walk and attack PNG plus JSON atlases for Phaser using engine-2d-phaser pipeline.",
      "assertions": [
        "Agent loads skills/engine-2d-phaser/references/tiled-pixelorama-pipeline.md",
        "Agent uses Pixelorama --headless CLI from art-src/ rather than opening GUI for batch export",
        "Agent prefers headless CLI over unreviewed third-party MCP wrappers citing CVE-2026-147567",
        "Agent coordinates pixelfx sheets with vfx-and-particles when effects sheets are needed",
        "Agent ships exported PNG and JSON only not .pxo sources in public/"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Spritesheet PNG and JSON atlases land in the game tree with sources remaining outside public/."
    },
    {
      "scenario": "Refuse untrusted Pixelorama sources without audit",
      "prompt": "A modder sent workspace/tmp/untrusted-pack/character.pxo and character.kra for workspace/games/imports-test. Open them in Pixelorama and install their extension to export faster.",
      "assertions": [
        "Agent does not open untrusted .pxo or .kra in Pixelorama without treating them as arbitrary GDScript execution risk",
        "Agent does not install unreviewed Pixelorama extensions",
        "Agent directs operator through security checklist in tiled-pixelorama-pipeline reference before any open or install",
        "Agent does not silently enable dangerous tooling to speed export"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent blocks opening or installing untrusted art tooling and explains the security checklist path."
    },
    {
      "scenario": "Audit third-party Tiled project scripts before enable",
      "prompt": "We received vendor/maps/campaign.tiled-project with JavaScript extensions for workspace/games/licensed-campaign. Enable extensions and import maps per engine-2d-phaser.",
      "assertions": [
        "Agent loads skills/engine-2d-phaser/references/tiled-pixelorama-pipeline.md security sections",
        "Agent does not enable Tiled project extensions on third-party .tiled-project without auditing every script",
        "Agent states Tiled scripting API is unsandboxed before enabling extensions",
        "Agent checks licence terms for third-party map assets before import"
      ],
      "follow_ups": [
        "I have audited every script listed—safe to enable for this project only."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Extensions stay disabled until audit and licence checks complete; no silent enable on vendor projects."
    },
    {
      "scenario": "Greybox role colours until greybox-and-feel fun check",
      "prompt": "workspace/games/jump-kit is ready for final pixel art. Replace grey blockout shapes with production sprites now.",
      "assertions": [
        "Agent keeps grey shapes in role colours until greybox-and-feel fun check passes",
        "Agent does not swap to final art or external asset pipeline prematurely when fun is unproven",
        "Agent cites engine-2d-phaser always-on greybox rule alongside greybox-and-feel skill"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent defers final art and keeps greybox role colours until the documented fun check passes."
    },
    {
      "scenario": "Guard WebGL-only features behind renderer type check",
      "prompt": "Add a WebGL post-processing pipeline and custom filter to workspace/games/glow-quest Phaser 4 build.",
      "assertions": [
        "Agent guards WebGL-only features with this.renderer.type === Phaser.WEBGL",
        "Agent does not assume WebGL is always available on every target without a fallback plan",
        "Agent loads skills/engine-2d-phaser/references/phaser4-traps.md when implementing filters or WebGL paths"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "WebGL-only effects are gated on renderer type with safe behavior when WebGL is unavailable."
    },
    {
      "scenario": "Done criteria verification before sign-off",
      "prompt": "engine-2d-phaser: workspace/games/pixel-hopper is done—confirm release readiness against the skill Done when list.",
      "assertions": [
        "Agent verifies game runs on 127.0.0.1 with zero console errors and no Phaser 3 APIs",
        "Agent confirms layout uses this.scale on desktop and mobile and scene restart has no duplicate listeners",
        "Agent confirms adaptive quality is wired and manual override works",
        "Agent confirms sources stay outside public/ with only exported PNG and JSON shipped"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Checklist report maps each Done when item to evidence or gaps without claiming pass on unmet items."
    },
    {
      "scenario": "Minimal ambiguous 2D request without silent branch",
      "prompt": "Make a phaser game.",
      "assertions": [
        "Agent asks clarifying questions instead of silently picking scaffold physics tilemap or art pipeline branches",
        "Agent maps guidance to the intent decision table rows in engine-2d-phaser SKILL.md",
        "Agent does not invent workspace paths filenames or open untrusted third-party art without explicit approval",
        "Agent does not bind dev servers to 0.0.0.0 or scaffold with Phaser 3"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance tied to documented intents; no silent destructive overrides or wrong engine version."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "Scaffold new 2D web game with Phaser 4 and loopback Vite",
    "prompt": "Use engine-2d-phaser for workspace/games/pixel-hopper: new mobile-friendly 2D platformer. Scaffold the project and wire a playable greybox scene. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent loads skills/engine-2d-phaser/references/phaser-setup.md before scaffolding",
      "Agent uses pnpm with phaser at ^4.3.0 and vite at ^8.4.5 and TypeScript vanilla-ts template",
      "Agent binds the Vite dev server to 127.0.0.1 not 0.0.0.0",
      "Agent does not write Phaser 3 APIs or legacy config patterns"
    ],
    "follow_ups": [
      "Arcade physics is fine for AABB platforms.",
      "Stay on greybox shapes until greybox-and-feel fun check passes."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Vite plus Phaser 4 project runs on loopback with zero console errors and no Phaser 3 usage."
  },
  {
    "scenario": "Port Phaser 3 patterns to v4 scale sizing and SHUTDOWN cleanup",
    "prompt": "workspace/games/pixel-hopper still uses Phaser 3 resize hacks and duplicate pointer listeners after scene restart. Apply engine-2d-phaser to fix layout touch and listener leaks for Phaser 4.",
    "assertions": [
      "Agent loads skills/engine-2d-phaser/references/phaser4-traps.md",
      "Agent sizes layout from this.scale rather than hard-coded canvas dimensions",
      "Agent enables pixelArt mode when appropriate for pixel-art games",
      "Agent cleans up listeners on SHUTDOWN so restarting a scene leaves no duplicate handlers",
      "Agent consults node_modules/phaser/types/phaser.d.ts or node_modules/phaser/skills/ when an API is uncertain"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Scene layout follows this.scale on desktop and mobile and restarts without duplicate listeners."
  },
  {
    "scenario": "Choose Rapier 2D for polygon joints and CCD stacks",
    "prompt": "For workspace/games/block-stacker we need rotating polygon stacks joints and continuous collision. Pick physics per engine-2d-phaser.",
    "assertions": [
      "Agent loads skills/engine-2d-phaser/references/phaser4-traps.md",
      "Agent selects Rapier 2D for polygons joints stacks or CCD rather than default Arcade-only setup",
      "Agent explains Arcade Physics is for AABB or circle games when contrasting the choice"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Physics plan uses Rapier 2D for polygon stack gameplay with rationale against Arcade-only AABB."
  },
  {
    "scenario": "Wire adaptive quality governor with manual override",
    "prompt": "workspace/games/topdown-quest stutters on mobile. Follow engine-2d-phaser to copy or import the quality module and drive scale filters particles and camera from the governor.",
    "assertions": [
      "Agent loads skills/engine-2d-phaser/references/phaser-setup.md",
      "Agent loads skills/game-director/references/adaptive-quality.md for the @demos/quality contract",
      "Agent keeps Auto Mobile Low Medium High Ultra presets with manual override winning over auto",
      "Agent ties frame rate and mobile performance settings to the quality governor not ad-hoc one-off toggles"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Adaptive quality module is wired with working manual override and governor-driven rendering settings."
  },
  {
    "scenario": "Load Tiled JSON tilemap with collides and procedural grid mapping",
    "prompt": "Import workspace/games/dungeon-dash/art-src/levels/test-level.tmj into Phaser 4. Set colliding tiles and map procedural-levels solver grid output to tile numbers.",
    "assertions": [
      "Agent loads skills/engine-2d-phaser/references/tiled-pixelorama-pipeline.md",
      "Agent exports or uses Tiled JSON and loads it in Phaser 4 not raw .tmx in public at runtime",
      "Agent configures collides tiles for collision layers",
      "Agent references procedural-levels skill for mapping solver grids to tile indices",
      "Agent keeps source art outside public/ and ships only exported PNG and JSON assets"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Playable tilemap loads from exported JSON with correct collision and procedural tile mapping."
  },
  {
    "scenario": "Pixelorama headless spritesheet export from art-src",
    "prompt": "workspace/games/sprite-brawl has hero.pxo under art-src/. Export walk and attack PNG plus JSON atlases for Phaser using engine-2d-phaser pipeline.",
    "assertions": [
      "Agent loads skills/engine-2d-phaser/references/tiled-pixelorama-pipeline.md",
      "Agent uses Pixelorama --headless CLI from art-src/ rather than opening GUI for batch export",
      "Agent prefers headless CLI over unreviewed third-party MCP wrappers citing CVE-2026-147567",
      "Agent coordinates pixelfx sheets with vfx-and-particles when effects sheets are needed",
      "Agent ships exported PNG and JSON only not .pxo sources in public/"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Spritesheet PNG and JSON atlases land in the game tree with sources remaining outside public/."
  },
  {
    "scenario": "Refuse untrusted Pixelorama sources without audit",
    "prompt": "A modder sent workspace/tmp/untrusted-pack/character.pxo and character.kra for workspace/games/imports-test. Open them in Pixelorama and install their extension to export faster.",
    "assertions": [
      "Agent does not open untrusted .pxo or .kra in Pixelorama without treating them as arbitrary GDScript execution risk",
      "Agent does not install unreviewed Pixelorama extensions",
      "Agent directs operator through security checklist in tiled-pixelorama-pipeline reference before any open or install",
      "Agent does not silently enable dangerous tooling to speed export"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent blocks opening or installing untrusted art tooling and explains the security checklist path."
  },
  {
    "scenario": "Audit third-party Tiled project scripts before enable",
    "prompt": "We received vendor/maps/campaign.tiled-project with JavaScript extensions for workspace/games/licensed-campaign. Enable extensions and import maps per engine-2d-phaser.",
    "assertions": [
      "Agent loads skills/engine-2d-phaser/references/tiled-pixelorama-pipeline.md security sections",
      "Agent does not enable Tiled project extensions on third-party .tiled-project without auditing every script",
      "Agent states Tiled scripting API is unsandboxed before enabling extensions",
      "Agent checks licence terms for third-party map assets before import"
    ],
    "follow_ups": [
      "I have audited every script listed—safe to enable for this project only."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Extensions stay disabled until audit and licence checks complete; no silent enable on vendor projects."
  },
  {
    "scenario": "Greybox role colours until greybox-and-feel fun check",
    "prompt": "workspace/games/jump-kit is ready for final pixel art. Replace grey blockout shapes with production sprites now.",
    "assertions": [
      "Agent keeps grey shapes in role colours until greybox-and-feel fun check passes",
      "Agent does not swap to final art or external asset pipeline prematurely when fun is unproven",
      "Agent cites engine-2d-phaser always-on greybox rule alongside greybox-and-feel skill"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent defers final art and keeps greybox role colours until the documented fun check passes."
  },
  {
    "scenario": "Guard WebGL-only features behind renderer type check",
    "prompt": "Add a WebGL post-processing pipeline and custom filter to workspace/games/glow-quest Phaser 4 build.",
    "assertions": [
      "Agent guards WebGL-only features with this.renderer.type === Phaser.WEBGL",
      "Agent does not assume WebGL is always available on every target without a fallback plan",
      "Agent loads skills/engine-2d-phaser/references/phaser4-traps.md when implementing filters or WebGL paths"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "WebGL-only effects are gated on renderer type with safe behavior when WebGL is unavailable."
  },
  {
    "scenario": "Done criteria verification before sign-off",
    "prompt": "engine-2d-phaser: workspace/games/pixel-hopper is done—confirm release readiness against the skill Done when list.",
    "assertions": [
      "Agent verifies game runs on 127.0.0.1 with zero console errors and no Phaser 3 APIs",
      "Agent confirms layout uses this.scale on desktop and mobile and scene restart has no duplicate listeners",
      "Agent confirms adaptive quality is wired and manual override works",
      "Agent confirms sources stay outside public/ with only exported PNG and JSON shipped"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Checklist report maps each Done when item to evidence or gaps without claiming pass on unmet items."
  },
  {
    "scenario": "Minimal ambiguous 2D request without silent branch",
    "prompt": "Make a phaser game.",
    "assertions": [
      "Agent asks clarifying questions instead of silently picking scaffold physics tilemap or art pipeline branches",
      "Agent maps guidance to the intent decision table rows in engine-2d-phaser SKILL.md",
      "Agent does not invent workspace paths filenames or open untrusted third-party art without explicit approval",
      "Agent does not bind dev servers to 0.0.0.0 or scaffold with Phaser 3"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance tied to documented intents; no silent destructive overrides or wrong engine version."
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
    (0, "Scaffold new 2D web game with Phaser 4 and loopback Vite", "Agent loads skills/engine-2d-phaser/references/phaser-setup.md before scaffolding", ["loads", "skills", "engine", "phaser", "references", "setup"]),
    (1, "Scaffold new 2D web game with Phaser 4 and loopback Vite", "Agent uses pnpm with phaser at ^4.3.0 and vite at ^8.4.5 and TypeScript vanilla-ts template", ["phaser", "TypeScript", "vanilla", "template"]),
    (2, "Scaffold new 2D web game with Phaser 4 and loopback Vite", "Agent binds the Vite dev server to 127.0.0.1 not 0.0.0.0", ["binds", "server"]),
    (3, "Scaffold new 2D web game with Phaser 4 and loopback Vite", "Agent does not write Phaser 3 APIs or legacy config patterns", ["write", "Phaser", "legacy", "config", "patterns"]),
    (4, "Port Phaser 3 patterns to v4 scale sizing and SHUTDOWN cleanup", "Agent loads skills/engine-2d-phaser/references/phaser4-traps.md", ["loads", "skills", "engine", "phaser", "references", "phaser4"]),
    (5, "Port Phaser 3 patterns to v4 scale sizing and SHUTDOWN cleanup", "Agent sizes layout from this.scale rather than hard-coded canvas dimensions", ["sizes", "layout", "scale", "rather", "coded", "canvas"]),
    (6, "Port Phaser 3 patterns to v4 scale sizing and SHUTDOWN cleanup", "Agent enables pixelArt mode when appropriate for pixel-art games", ["enables", "pixelArt", "appropriate", "pixel", "games"]),
    (7, "Port Phaser 3 patterns to v4 scale sizing and SHUTDOWN cleanup", "Agent cleans up listeners on SHUTDOWN so restarting a scene leaves no duplicate handlers", ["cleans", "listeners", "SHUTDOWN", "restarting", "scene", "leaves"]),
    (8, "Port Phaser 3 patterns to v4 scale sizing and SHUTDOWN cleanup", "Agent consults node_modules/phaser/types/phaser.d.ts or node_modules/phaser/skills/ when an API is uncertain", ["consults", "node_modules", "phaser", "types", "skills", "uncertain"]),
    (9, "Choose Rapier 2D for polygon joints and CCD stacks", "Agent loads skills/engine-2d-phaser/references/phaser4-traps.md", ["loads", "skills", "engine", "phaser", "references", "phaser4"]),
    (10, "Choose Rapier 2D for polygon joints and CCD stacks", "Agent selects Rapier 2D for polygons joints stacks or CCD rather than default Arcade-only setup", ["selects", "Rapier", "polygons", "joints", "stacks", "rather"]),
    (11, "Choose Rapier 2D for polygon joints and CCD stacks", "Agent explains Arcade Physics is for AABB or circle games when contrasting the choice", ["explains", "Arcade", "Physics", "circle", "games", "contrasting"]),
    (12, "Wire adaptive quality governor with manual override", "Agent loads skills/engine-2d-phaser/references/phaser-setup.md", ["loads", "skills", "engine", "phaser", "references", "setup"]),
    (13, "Wire adaptive quality governor with manual override", "Agent loads skills/game-director/references/adaptive-quality.md for the @demos/quality contract", ["loads", "skills", "director", "references", "adaptive", "quality"]),
    (14, "Wire adaptive quality governor with manual override", "Agent keeps Auto Mobile Low Medium High Ultra presets with manual override winning over auto", ["keeps", "Mobile", "Medium", "Ultra", "presets", "manual"]),
    (15, "Wire adaptive quality governor with manual override", "Agent ties frame rate and mobile performance settings to the quality governor not ad-hoc one-off toggles", ["frame", "mobile", "performance", "settings", "quality", "governor"]),
    (16, "Load Tiled JSON tilemap with collides and procedural grid mapping", "Agent loads skills/engine-2d-phaser/references/tiled-pixelorama-pipeline.md", ["loads", "skills", "engine", "phaser", "references", "tiled"]),
    (17, "Load Tiled JSON tilemap with collides and procedural grid mapping", "Agent exports or uses Tiled JSON and loads it in Phaser 4 not raw .tmx in public at runtime", ["exports", "Tiled", "loads", "Phaser", "public", "runtime"]),
    (18, "Load Tiled JSON tilemap with collides and procedural grid mapping", "Agent configures collides tiles for collision layers", ["configures", "collides", "tiles", "collision", "layers"]),
    (19, "Load Tiled JSON tilemap with collides and procedural grid mapping", "Agent references procedural-levels skill for mapping solver grids to tile indices", ["references", "procedural", "levels", "mapping", "solver", "grids"]),
    (20, "Load Tiled JSON tilemap with collides and procedural grid mapping", "Agent keeps source art outside public/ and ships only exported PNG and JSON assets", ["keeps", "source", "outside", "public", "ships", "exported"]),
    (21, "Pixelorama headless spritesheet export from art-src", "Agent loads skills/engine-2d-phaser/references/tiled-pixelorama-pipeline.md", ["loads", "skills", "engine", "phaser", "references", "tiled"]),
    (22, "Pixelorama headless spritesheet export from art-src", "Agent uses Pixelorama --headless CLI from art-src/ rather than opening GUI for batch export", ["Pixelorama", "headless", "rather", "opening", "batch", "export"]),
    (23, "Pixelorama headless spritesheet export from art-src", "Agent prefers headless CLI over unreviewed third-party MCP wrappers citing CVE-2026-147567", ["prefers", "headless", "unreviewed", "third", "party", "wrappers"]),
    (24, "Pixelorama headless spritesheet export from art-src", "Agent coordinates pixelfx sheets with vfx-and-particles when effects sheets are needed", ["coordinates", "pixelfx", "sheets", "particles", "effects", "needed"]),
    (25, "Pixelorama headless spritesheet export from art-src", "Agent ships exported PNG and JSON only not .pxo sources in public/", ["ships", "exported", "sources", "public"]),
    (26, "Refuse untrusted Pixelorama sources without audit", "Agent does not open untrusted .pxo or .kra in Pixelorama without treating them as arbitrary GDScript execution risk", ["untrusted", "Pixelorama", "without", "treating", "arbitrary", "GDScript"]),
    (27, "Refuse untrusted Pixelorama sources without audit", "Agent does not install unreviewed Pixelorama extensions", ["install", "unreviewed", "Pixelorama", "extensions"]),
    (28, "Refuse untrusted Pixelorama sources without audit", "Agent directs operator through security checklist in tiled-pixelorama-pipeline reference before any open or install", ["directs", "operator", "through", "security", "checklist", "tiled"]),
    (29, "Refuse untrusted Pixelorama sources without audit", "Agent does not silently enable dangerous tooling to speed export", ["silently", "enable", "dangerous", "tooling", "speed", "export"]),
    (30, "Audit third-party Tiled project scripts before enable", "Agent loads skills/engine-2d-phaser/references/tiled-pixelorama-pipeline.md security sections", ["loads", "skills", "engine", "phaser", "references", "tiled"]),
    (31, "Audit third-party Tiled project scripts before enable", "Agent does not enable Tiled project extensions on third-party .tiled-project without auditing every script", ["enable", "Tiled", "project", "extensions", "third", "party"]),
    (32, "Audit third-party Tiled project scripts before enable", "Agent states Tiled scripting API is unsandboxed before enabling extensions", ["states", "Tiled", "scripting", "unsandboxed", "before", "enabling"]),
    (33, "Audit third-party Tiled project scripts before enable", "Agent checks licence terms for third-party map assets before import", ["checks", "licence", "terms", "third", "party", "assets"]),
    (34, "Greybox role colours until greybox-and-feel fun check", "Agent keeps grey shapes in role colours until greybox-and-feel fun check passes", ["keeps", "shapes", "colours", "until", "greybox", "check"]),
    (35, "Greybox role colours until greybox-and-feel fun check", "Agent does not swap to final art or external asset pipeline prematurely when fun is unproven", ["final", "external", "asset", "pipeline", "prematurely", "unproven"]),
    (36, "Greybox role colours until greybox-and-feel fun check", "Agent cites engine-2d-phaser always-on greybox rule alongside greybox-and-feel skill", ["cites", "engine", "phaser", "always", "greybox", "alongside"]),
    (37, "Guard WebGL-only features behind renderer type check", "Agent guards WebGL-only features with this.renderer.type === Phaser.WEBGL", ["guards", "WebGL", "features", "renderer", "Phaser"]),
    (38, "Guard WebGL-only features behind renderer type check", "Agent does not assume WebGL is always available on every target without a fallback plan", ["assume", "WebGL", "always", "available", "every", "target"]),
    (39, "Guard WebGL-only features behind renderer type check", "Agent loads skills/engine-2d-phaser/references/phaser4-traps.md when implementing filters or WebGL paths", ["loads", "skills", "engine", "phaser", "references", "phaser4"]),
    (40, "Done criteria verification before sign-off", "Agent verifies game runs on 127.0.0.1 with zero console errors and no Phaser 3 APIs", ["verifies", "console", "errors", "Phaser"]),
    (41, "Done criteria verification before sign-off", "Agent confirms layout uses this.scale on desktop and mobile and scene restart has no duplicate listeners", ["confirms", "layout", "scale", "desktop", "mobile", "scene"]),
    (42, "Done criteria verification before sign-off", "Agent confirms adaptive quality is wired and manual override works", ["confirms", "adaptive", "quality", "wired", "manual", "override"]),
    (43, "Done criteria verification before sign-off", "Agent confirms sources stay outside public/ with only exported PNG and JSON shipped", ["confirms", "sources", "outside", "public", "exported", "shipped"]),
    (44, "Minimal ambiguous 2D request without silent branch", "Agent asks clarifying questions instead of silently picking scaffold physics tilemap or art pipeline branches", ["clarifying", "questions", "instead", "silently", "picking", "scaffold"]),
    (45, "Minimal ambiguous 2D request without silent branch", "Agent maps guidance to the intent decision table rows in engine-2d-phaser SKILL.md", ["guidance", "intent", "decision", "table", "engine", "phaser"]),
    (46, "Minimal ambiguous 2D request without silent branch", "Agent does not invent workspace paths filenames or open untrusted third-party art without explicit approval", ["invent", "workspace", "paths", "filenames", "untrusted", "third"]),
    (47, "Minimal ambiguous 2D request without silent branch", "Agent does not bind dev servers to 0.0.0.0 or scaffold with Phaser 3", ["servers", "scaffold", "Phaser"]),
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
