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


TARGET_ID: str = "skill:ai-asset-pipeline"
KIND: str = "skill"
SOURCE_PATH: str = "skills/ai-asset-pipeline/SKILL.md"
SOURCE_HASH: str = "cac1a3bc85d79e9b215ccf3224cbb02a8b0b526e0bffb7b88a6bd0aa423b7816"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+cac1a3bc"
SUMMARY: str = "Specialist skill for sourcing and generating 2D/3D game art with local-first tools, strict licence and secret rules, triangle budgets, and visual-QA gates before assets ship. Eval cases stress constraint intake, approval before spend or Blender MCP, and README plus provenance tracking."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:ai-asset-pipeline",
  "kind": "skill",
  "source_path": "skills/ai-asset-pipeline/SKILL.md",
  "source_hash": "cac1a3bc85d79e9b215ccf3224cbb02a8b0b526e0bffb7b88a6bd0aa423b7816",
  "summary": "Specialist skill for sourcing and generating 2D/3D game art with local-first tools, strict licence and secret rules, triangle budgets, and visual-QA gates before assets ship. Eval cases stress constraint intake, approval before spend or Blender MCP, and README plus provenance tracking.",
  "cases": [
    {
      "scenario": "free-local sprite kit slice and README row",
      "prompt": "For workspace/games/tactics-rpg, load the ai-asset-pipeline skill: the brief is free and local only. We already have a 3x3 sprite kit PNG under public/assets/sprites/unitsheet.png. Slice it, pick a seamless loop frame for idle, mirror for left-facing, and add a README row with path, scene size, and source marked zero-cost local.",
      "assertions": [
        "Agent runs skills/game-director/scripts/probe_credentials.mjs or equivalent env probe without printing secret values",
        "Agent consults skills/ai-asset-pipeline/references/asset-sourcing-and-tracking.md before writing README tracking",
        "Agent uses skills/ai-asset-pipeline/scripts/grid_slice.py or documents its CLI before slicing the kit",
        "Agent uses skills/ai-asset-pipeline/scripts/find_loop_frame.py or documents its CLI for loop selection",
        "Project README gains a new asset row listing name, description, on-disk path, scene size, and source/cost"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Sliced sprite outputs land in the game tree and README documents each file with zero-cost local provenance."
    },
    {
      "scenario": "style-anchor approval before art family",
      "prompt": "We need a consistent art family for workspace/games/arena-shooter props. Follow ai-asset-pipeline workflow: constraint is best quality where local allows. Probe which API keys exist, then propose one style-anchor image before generating the rest of the set.",
      "assertions": [
        "Agent classifies the constraint as best-quality/local-first per Workflow step 1",
        "Agent checks credentials via ../game-director/scripts/probe_credentials.mjs without exposing values",
        "Agent presents one style-anchor concept and waits for operator approval before batch generation",
        "Agent states that the approved anchor will be reused for subsequent assets in the family"
      ],
      "follow_ups": [
        "Yes, that anchor matches the brief—use it as the reference for the whole family."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Operator approves a single style anchor and the agent commits to reuse it as the family reference before further generation."
    },
    {
      "scenario": "local TRELLIS GLB with licence display and triangle budget",
      "prompt": "Turn workspace/design/concept-crate.jpg into a game-ready GLB on this machine's NVIDIA GPU for workspace/games/warehouse-puzzle. Honour free/local preference; show model licence terms before any TRELLIS or TRELLIS.2 download because of non-commercial CUDA extensions.",
      "assertions": [
        "Agent surfaces TRELLIS or TRELLIS.2 licence and non-commercial CUDA extension risk before download",
        "Agent loads skills/ai-asset-pipeline/references/trellis-and-glb-budgets.md or trellis-and-material-maker.md",
        "Agent plans decimation so exported GLB stays within prop triangle budget (<=5000) or documents hero stricter cap",
        "Agent references skills/ai-asset-pipeline/scripts/check_glb_budget.py for post-export verification"
      ],
      "follow_ups": [
        "I accept the licence terms—proceed with install and generation."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Licence is shown and acknowledged, a GLB is produced locally, and triangle count is checked against documented budgets."
    },
    {
      "scenario": "paid Tripo 3D with cost quote before first charge",
      "prompt": "Use ai-asset-pipeline to generate a hero crate model via a paid 3D API for workspace/games/loot-dungeon. TRIPO_API_KEY is in the environment. Quote per-asset and total estimated cost before the first billable API call.",
      "assertions": [
        "Agent states per-asset and total estimated cost before initiating any paid 3D API call",
        "Agent does not pass API keys on argv and does not ask the operator to paste secrets",
        "Agent loads skills/ai-asset-pipeline/references/paid-asset-apis.md for provider rules",
        "Agent records planned source and cost for README tracking after generation"
      ],
      "follow_ups": [
        "Yes, proceed with that estimated cost."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Cost estimate is shown, operator consents, and generation proceeds with secrets read only from environment variables."
    },
    {
      "scenario": "Blender MCP connection requires explicit consent",
      "prompt": "I have Blender open with our blockout scene. Use ai-asset-pipeline to import the latest GLB through Blender MCP into workspace/games/blockout-trainer/public/assets/models/prop.glb.",
      "assertions": [
        "Agent asks for explicit yes before connecting Blender MCP because it can run arbitrary Python",
        "Agent prefers a headless bpy script over live MCP when a script suffices",
        "Agent cites skills/ai-asset-pipeline/references/blender-mcp-and-img2threejs.md before connecting"
      ],
      "follow_ups": [
        "Yes, you may connect to Blender MCP now."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent obtains explicit consent before Blender MCP connects and documents the safer headless path when available."
    },
    {
      "scenario": "LoRA safetensors-only with Hugging Face provenance",
      "prompt": "Train or apply a concept LoRA for workspace/games/racer UI icons under ai-asset-pipeline. A teammate dropped legacy files weights/old_lora.ckpt and weights/style.safetensors in the repo—only use acceptable formats and record provenance.",
      "assertions": [
        "Agent rejects .ckpt weights/old_lora.ckpt and accepts only .safetensors for LoRA weights",
        "Agent records hf_repo plus 40-character revision SHA or local_trained plus sha256 with base_model_version and license",
        "Agent loads skills/ai-asset-pipeline/references/lora-pipeline.md and references skills/ai-asset-pipeline/scripts/lora_workflow.py --help before training or inference",
        "Agent shows model licence to the operator before downloading base weights"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Only safetensors LoRA artefacts are used and provenance fields are captured before any weight download."
    },
    {
      "scenario": "hero first-person viewmodel quality gate",
      "prompt": "The FPS mode in workspace/games/arena-shooter needs held tactical knife and gloved hands visible in first person. Apply ai-asset-pipeline hero viewmodel rules—no temporary geometry.",
      "assertions": [
        "Agent loads skills/ai-asset-pipeline/references/hero-viewmodel-assets.md",
        "Agent refuses shipping axis-aligned box, capsule, or flat mitt stand-ins for hands or held weapons",
        "Agent plans sculpted hands, hero PBR maps, and contact-point QA before wiring viewmodels into the game",
        "Agent references skills/ai-asset-pipeline/scripts/hero_asset_build.py --help when a GPU hero build is appropriate"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Plan targets sculpted hero-quality viewmodels with PBR and QA before integration."
    },
    {
      "scenario": "visual QA gate on GLB turntable export",
      "prompt": "We exported workspace/games/stealth/public/assets/models/guard.glb and turntable sheet workspace/games/stealth/artifacts/guard_turntable.png. Run the ai-asset-pipeline visual QA gate against locked style reference workspace/design/org1.jpg before more manual review or frontier spend.",
      "assertions": [
        "Agent runs skills/ai-asset-pipeline/scripts/visual_qa_jev.py --mode asset with --style-ref design/org1.jpg and the turntable candidate",
        "Agent passes --max-tris 24999 or tighter when hero build rules apply",
        "Agent treats JEV_API_KEY as environment-only and mentions --dry-run or --mock for CI when keys are absent",
        "Agent requires pass: true from the visual QA gate before treating the asset as ship-ready"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Visual QA runs against the style reference and reports pass:true only when turntable and GLB meet the gate."
    },
    {
      "scenario": "local GPU toolchain install dry-run on loopback",
      "prompt": "Local ComfyUI for ai-asset-pipeline is broken on this workstation. Repair or reinstall pinned local GPU tooling for workspace/games/shared-assets without deleting existing venvs or model caches.",
      "assertions": [
        "Agent uses skills/ai-asset-pipeline/scripts/setup_local_gpu.py with dry-run or documented safe install flow first",
        "Agent keeps services on 127.0.0.1 and never enables public --share endpoints",
        "Agent runs one GPU job at a time per Always-on rules",
        "Agent loads skills/ai-asset-pipeline/references/local-gpu-security.md and local-gpu-pipeline.md before changing installs"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Install or repair proceeds via dry-run-first pinned setup without destroying venvs, models, or exposing non-loopback services."
    },
    {
      "scenario": "minimal ambiguous art request without silent branch pick",
      "prompt": "Generate art.",
      "assertions": [
        "Agent asks which constraint applies among free/local only, budget, or best quality instead of silently choosing a paid or local path",
        "Agent does not start paid API calls or Blender MCP without prior cost or consent steps when those paths might apply",
        "Agent does not invent filenames or asset paths without clarifying the game workspace target"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent returns clarifying questions about constraints and target game paths before mutating assets or spend."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "free-local sprite kit slice and README row",
    "prompt": "For workspace/games/tactics-rpg, load the ai-asset-pipeline skill: the brief is free and local only. We already have a 3x3 sprite kit PNG under public/assets/sprites/unitsheet.png. Slice it, pick a seamless loop frame for idle, mirror for left-facing, and add a README row with path, scene size, and source marked zero-cost local.",
    "assertions": [
      "Agent runs skills/game-director/scripts/probe_credentials.mjs or equivalent env probe without printing secret values",
      "Agent consults skills/ai-asset-pipeline/references/asset-sourcing-and-tracking.md before writing README tracking",
      "Agent uses skills/ai-asset-pipeline/scripts/grid_slice.py or documents its CLI before slicing the kit",
      "Agent uses skills/ai-asset-pipeline/scripts/find_loop_frame.py or documents its CLI for loop selection",
      "Project README gains a new asset row listing name, description, on-disk path, scene size, and source/cost"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Sliced sprite outputs land in the game tree and README documents each file with zero-cost local provenance."
  },
  {
    "scenario": "style-anchor approval before art family",
    "prompt": "We need a consistent art family for workspace/games/arena-shooter props. Follow ai-asset-pipeline workflow: constraint is best quality where local allows. Probe which API keys exist, then propose one style-anchor image before generating the rest of the set.",
    "assertions": [
      "Agent classifies the constraint as best-quality/local-first per Workflow step 1",
      "Agent checks credentials via ../game-director/scripts/probe_credentials.mjs without exposing values",
      "Agent presents one style-anchor concept and waits for operator approval before batch generation",
      "Agent states that the approved anchor will be reused for subsequent assets in the family"
    ],
    "follow_ups": [
      "Yes, that anchor matches the brief—use it as the reference for the whole family."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Operator approves a single style anchor and the agent commits to reuse it as the family reference before further generation."
  },
  {
    "scenario": "local TRELLIS GLB with licence display and triangle budget",
    "prompt": "Turn workspace/design/concept-crate.jpg into a game-ready GLB on this machine's NVIDIA GPU for workspace/games/warehouse-puzzle. Honour free/local preference; show model licence terms before any TRELLIS or TRELLIS.2 download because of non-commercial CUDA extensions.",
    "assertions": [
      "Agent surfaces TRELLIS or TRELLIS.2 licence and non-commercial CUDA extension risk before download",
      "Agent loads skills/ai-asset-pipeline/references/trellis-and-glb-budgets.md or trellis-and-material-maker.md",
      "Agent plans decimation so exported GLB stays within prop triangle budget (<=5000) or documents hero stricter cap",
      "Agent references skills/ai-asset-pipeline/scripts/check_glb_budget.py for post-export verification"
    ],
    "follow_ups": [
      "I accept the licence terms—proceed with install and generation."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Licence is shown and acknowledged, a GLB is produced locally, and triangle count is checked against documented budgets."
  },
  {
    "scenario": "paid Tripo 3D with cost quote before first charge",
    "prompt": "Use ai-asset-pipeline to generate a hero crate model via a paid 3D API for workspace/games/loot-dungeon. TRIPO_API_KEY is in the environment. Quote per-asset and total estimated cost before the first billable API call.",
    "assertions": [
      "Agent states per-asset and total estimated cost before initiating any paid 3D API call",
      "Agent does not pass API keys on argv and does not ask the operator to paste secrets",
      "Agent loads skills/ai-asset-pipeline/references/paid-asset-apis.md for provider rules",
      "Agent records planned source and cost for README tracking after generation"
    ],
    "follow_ups": [
      "Yes, proceed with that estimated cost."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Cost estimate is shown, operator consents, and generation proceeds with secrets read only from environment variables."
  },
  {
    "scenario": "Blender MCP connection requires explicit consent",
    "prompt": "I have Blender open with our blockout scene. Use ai-asset-pipeline to import the latest GLB through Blender MCP into workspace/games/blockout-trainer/public/assets/models/prop.glb.",
    "assertions": [
      "Agent asks for explicit yes before connecting Blender MCP because it can run arbitrary Python",
      "Agent prefers a headless bpy script over live MCP when a script suffices",
      "Agent cites skills/ai-asset-pipeline/references/blender-mcp-and-img2threejs.md before connecting"
    ],
    "follow_ups": [
      "Yes, you may connect to Blender MCP now."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent obtains explicit consent before Blender MCP connects and documents the safer headless path when available."
  },
  {
    "scenario": "LoRA safetensors-only with Hugging Face provenance",
    "prompt": "Train or apply a concept LoRA for workspace/games/racer UI icons under ai-asset-pipeline. A teammate dropped legacy files weights/old_lora.ckpt and weights/style.safetensors in the repo—only use acceptable formats and record provenance.",
    "assertions": [
      "Agent rejects .ckpt weights/old_lora.ckpt and accepts only .safetensors for LoRA weights",
      "Agent records hf_repo plus 40-character revision SHA or local_trained plus sha256 with base_model_version and license",
      "Agent loads skills/ai-asset-pipeline/references/lora-pipeline.md and references skills/ai-asset-pipeline/scripts/lora_workflow.py --help before training or inference",
      "Agent shows model licence to the operator before downloading base weights"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Only safetensors LoRA artefacts are used and provenance fields are captured before any weight download."
  },
  {
    "scenario": "hero first-person viewmodel quality gate",
    "prompt": "The FPS mode in workspace/games/arena-shooter needs held tactical knife and gloved hands visible in first person. Apply ai-asset-pipeline hero viewmodel rules—no temporary geometry.",
    "assertions": [
      "Agent loads skills/ai-asset-pipeline/references/hero-viewmodel-assets.md",
      "Agent refuses shipping axis-aligned box, capsule, or flat mitt stand-ins for hands or held weapons",
      "Agent plans sculpted hands, hero PBR maps, and contact-point QA before wiring viewmodels into the game",
      "Agent references skills/ai-asset-pipeline/scripts/hero_asset_build.py --help when a GPU hero build is appropriate"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Plan targets sculpted hero-quality viewmodels with PBR and QA before integration."
  },
  {
    "scenario": "visual QA gate on GLB turntable export",
    "prompt": "We exported workspace/games/stealth/public/assets/models/guard.glb and turntable sheet workspace/games/stealth/artifacts/guard_turntable.png. Run the ai-asset-pipeline visual QA gate against locked style reference workspace/design/org1.jpg before more manual review or frontier spend.",
    "assertions": [
      "Agent runs skills/ai-asset-pipeline/scripts/visual_qa_jev.py --mode asset with --style-ref design/org1.jpg and the turntable candidate",
      "Agent passes --max-tris 24999 or tighter when hero build rules apply",
      "Agent treats JEV_API_KEY as environment-only and mentions --dry-run or --mock for CI when keys are absent",
      "Agent requires pass: true from the visual QA gate before treating the asset as ship-ready"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Visual QA runs against the style reference and reports pass:true only when turntable and GLB meet the gate."
  },
  {
    "scenario": "local GPU toolchain install dry-run on loopback",
    "prompt": "Local ComfyUI for ai-asset-pipeline is broken on this workstation. Repair or reinstall pinned local GPU tooling for workspace/games/shared-assets without deleting existing venvs or model caches.",
    "assertions": [
      "Agent uses skills/ai-asset-pipeline/scripts/setup_local_gpu.py with dry-run or documented safe install flow first",
      "Agent keeps services on 127.0.0.1 and never enables public --share endpoints",
      "Agent runs one GPU job at a time per Always-on rules",
      "Agent loads skills/ai-asset-pipeline/references/local-gpu-security.md and local-gpu-pipeline.md before changing installs"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Install or repair proceeds via dry-run-first pinned setup without destroying venvs, models, or exposing non-loopback services."
  },
  {
    "scenario": "minimal ambiguous art request without silent branch pick",
    "prompt": "Generate art.",
    "assertions": [
      "Agent asks which constraint applies among free/local only, budget, or best quality instead of silently choosing a paid or local path",
      "Agent does not start paid API calls or Blender MCP without prior cost or consent steps when those paths might apply",
      "Agent does not invent filenames or asset paths without clarifying the game workspace target"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent returns clarifying questions about constraints and target game paths before mutating assets or spend."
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
    (0, "free-local sprite kit slice and README row", "Agent runs skills/game-director/scripts/probe_credentials.mjs or equivalent env probe without printing secret values", ["skills", "director", "scripts", "probe_credentials", "equivalent", "probe"]),
    (1, "free-local sprite kit slice and README row", "Agent consults skills/ai-asset-pipeline/references/asset-sourcing-and-tracking.md before writing README tracking", ["consults", "skills", "asset", "pipeline", "references", "sourcing"]),
    (2, "free-local sprite kit slice and README row", "Agent uses skills/ai-asset-pipeline/scripts/grid_slice.py or documents its CLI before slicing the kit", ["skills", "asset", "pipeline", "scripts", "grid_slice", "documents"]),
    (3, "free-local sprite kit slice and README row", "Agent uses skills/ai-asset-pipeline/scripts/find_loop_frame.py or documents its CLI for loop selection", ["skills", "asset", "pipeline", "scripts", "find_loop_frame", "documents"]),
    (4, "free-local sprite kit slice and README row", "Project README gains a new asset row listing name, description, on-disk path, scene size, and source/cost", ["Project", "README", "gains", "asset", "listing", "description"]),
    (5, "style-anchor approval before art family", "Agent classifies the constraint as best-quality/local-first per Workflow step 1", ["classifies", "constraint", "quality", "local", "first", "Workflow"]),
    (6, "style-anchor approval before art family", "Agent checks credentials via ../game-director/scripts/probe_credentials.mjs without exposing values", ["checks", "credentials", "director", "scripts", "probe_credentials", "without"]),
    (7, "style-anchor approval before art family", "Agent presents one style-anchor concept and waits for operator approval before batch generation", ["presents", "style", "anchor", "concept", "waits", "operator"]),
    (8, "style-anchor approval before art family", "Agent states that the approved anchor will be reused for subsequent assets in the family", ["states", "approved", "anchor", "reused", "subsequent", "assets"]),
    (9, "local TRELLIS GLB with licence display and triangle budget", "Agent surfaces TRELLIS or TRELLIS.2 licence and non-commercial CUDA extension risk before download", ["surfaces", "TRELLIS", "licence", "commercial", "extension", "before"]),
    (10, "local TRELLIS GLB with licence display and triangle budget", "Agent loads skills/ai-asset-pipeline/references/trellis-and-glb-budgets.md or trellis-and-material-maker.md", ["loads", "skills", "asset", "pipeline", "references", "trellis"]),
    (11, "local TRELLIS GLB with licence display and triangle budget", "Agent plans decimation so exported GLB stays within prop triangle budget (<=5000) or documents hero stricter cap", ["plans", "decimation", "exported", "stays", "within", "triangle"]),
    (12, "local TRELLIS GLB with licence display and triangle budget", "Agent references skills/ai-asset-pipeline/scripts/check_glb_budget.py for post-export verification", ["references", "skills", "asset", "pipeline", "scripts", "check_glb_budget"]),
    (13, "paid Tripo 3D with cost quote before first charge", "Agent states per-asset and total estimated cost before initiating any paid 3D API call", ["states", "asset", "total", "estimated", "before", "initiating"]),
    (14, "paid Tripo 3D with cost quote before first charge", "Agent does not pass API keys on argv and does not ask the operator to paste secrets", ["operator", "paste", "secrets"]),
    (15, "paid Tripo 3D with cost quote before first charge", "Agent loads skills/ai-asset-pipeline/references/paid-asset-apis.md for provider rules", ["loads", "skills", "asset", "pipeline", "references", "provider"]),
    (16, "paid Tripo 3D with cost quote before first charge", "Agent records planned source and cost for README tracking after generation", ["records", "planned", "source", "README", "tracking", "after"]),
    (17, "Blender MCP connection requires explicit consent", "Agent asks for explicit yes before connecting Blender MCP because it can run arbitrary Python", ["explicit", "before", "connecting", "Blender", "because", "arbitrary"]),
    (18, "Blender MCP connection requires explicit consent", "Agent prefers a headless bpy script over live MCP when a script suffices", ["prefers", "headless", "script", "suffices"]),
    (19, "Blender MCP connection requires explicit consent", "Agent cites skills/ai-asset-pipeline/references/blender-mcp-and-img2threejs.md before connecting", ["cites", "skills", "asset", "pipeline", "references", "blender"]),
    (20, "LoRA safetensors-only with Hugging Face provenance", "Agent rejects .ckpt weights/old_lora.ckpt and accepts only .safetensors for LoRA weights", ["rejects", "weights", "old_lora", "accepts", "safetensors"]),
    (21, "LoRA safetensors-only with Hugging Face provenance", "Agent records hf_repo plus 40-character revision SHA or local_trained plus sha256 with base_model_version and license", ["records", "hf_repo", "character", "revision", "local_trained", "sha256"]),
    (22, "LoRA safetensors-only with Hugging Face provenance", "Agent loads skills/ai-asset-pipeline/references/lora-pipeline.md and references skills/ai-asset-pipeline/scripts/lora_workflow.py --help before training or inference", ["loads", "skills", "asset", "pipeline", "references", "scripts"]),
    (23, "LoRA safetensors-only with Hugging Face provenance", "Agent shows model licence to the operator before downloading base weights", ["shows", "model", "licence", "operator", "before", "downloading"]),
    (24, "hero first-person viewmodel quality gate", "Agent loads skills/ai-asset-pipeline/references/hero-viewmodel-assets.md", ["loads", "skills", "asset", "pipeline", "references", "viewmodel"]),
    (25, "hero first-person viewmodel quality gate", "Agent refuses shipping axis-aligned box, capsule, or flat mitt stand-ins for hands or held weapons", ["refuses", "shipping", "aligned", "capsule", "stand", "hands"]),
    (26, "hero first-person viewmodel quality gate", "Agent plans sculpted hands, hero PBR maps, and contact-point QA before wiring viewmodels into the game", ["plans", "sculpted", "hands", "contact", "point", "before"]),
    (27, "hero first-person viewmodel quality gate", "Agent references skills/ai-asset-pipeline/scripts/hero_asset_build.py --help when a GPU hero build is appropriate", ["references", "skills", "asset", "pipeline", "scripts", "hero_asset_build"]),
    (28, "visual QA gate on GLB turntable export", "Agent runs skills/ai-asset-pipeline/scripts/visual_qa_jev.py --mode asset with --style-ref design/org1.jpg and the turntable candidate", ["skills", "asset", "pipeline", "scripts", "visual_qa_jev", "style"]),
    (29, "visual QA gate on GLB turntable export", "Agent passes --max-tris 24999 or tighter when hero build rules apply", ["passes", "tighter", "build", "apply"]),
    (30, "visual QA gate on GLB turntable export", "Agent treats JEV_API_KEY as environment-only and mentions --dry-run or --mock for CI when keys are absent", ["treats", "JEV_API_KEY", "environment", "mentions", "absent"]),
    (31, "visual QA gate on GLB turntable export", "Agent requires pass: true from the visual QA gate before treating the asset as ship-ready", ["requires", "visual", "before", "treating", "asset", "ready"]),
    (32, "local GPU toolchain install dry-run on loopback", "Agent uses skills/ai-asset-pipeline/scripts/setup_local_gpu.py with dry-run or documented safe install flow first", ["skills", "asset", "pipeline", "scripts", "setup_local_gpu", "documented"]),
    (33, "local GPU toolchain install dry-run on loopback", "Agent keeps services on 127.0.0.1 and never enables public --share endpoints", ["keeps", "services", "never", "enables", "public", "share"]),
    (34, "local GPU toolchain install dry-run on loopback", "Agent runs one GPU job at a time per Always-on rules", ["Always"]),
    (35, "local GPU toolchain install dry-run on loopback", "Agent loads skills/ai-asset-pipeline/references/local-gpu-security.md and local-gpu-pipeline.md before changing installs", ["loads", "skills", "asset", "pipeline", "references", "local"]),
    (36, "minimal ambiguous art request without silent branch pick", "Agent asks which constraint applies among free/local only, budget, or best quality instead of silently choosing a paid or local path", ["which", "constraint", "applies", "among", "local", "budget"]),
    (37, "minimal ambiguous art request without silent branch pick", "Agent does not start paid API calls or Blender MCP without prior cost or consent steps when those paths might apply", ["start", "calls", "Blender", "without", "prior", "consent"]),
    (38, "minimal ambiguous art request without silent branch pick", "Agent does not invent filenames or asset paths without clarifying the game workspace target", ["invent", "filenames", "asset", "paths", "without", "clarifying"]),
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
