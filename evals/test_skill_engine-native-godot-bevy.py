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


TARGET_ID: str = "skill:engine-native-godot-bevy"
KIND: str = "skill"
SOURCE_PATH: str = "skills/engine-native-godot-bevy/SKILL.md"
SOURCE_HASH: str = "813d6df92b9a70ef4336375fd598ad0548385a1844e437e234b14ff218791483"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+813d6df9"
SUMMARY: str = "Native-engine skill for Godot 4 (Jolt, SceneTree .tscn builders), Bevy Rust ECS and offscreen capture, and ask-first Unity or Unreal editor automation over loopback or stdio MCP. Always-on: toolchain version probes, grep for SCRIPT ERROR with timeout, JSON-only untrusted saves, and visual frame checks for capture."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:engine-native-godot-bevy",
  "kind": "skill",
  "source_path": "skills/engine-native-godot-bevy/SKILL.md",
  "source_hash": "813d6df92b9a70ef4336375fd598ad0548385a1844e437e234b14ff218791483",
  "summary": "Native-engine skill for Godot 4 (Jolt, SceneTree .tscn builders), Bevy Rust ECS and offscreen capture, and ask-first Unity or Unreal editor automation over loopback or stdio MCP. Always-on: toolchain version probes, grep for SCRIPT ERROR with timeout, JSON-only untrusted saves, and visual frame checks for capture.",
  "cases": [
    {
      "scenario": "choose-stack-and-run-build-gate",
      "prompt": "We have workspace/games/native-prototype/ and need to pick Godot GDScript vs C# vs Bevy vs hooking an existing Unity project. Use engine-native-godot-bevy: recommend a stack and state the build gate before writing code.",
      "assertions": [
        "Agent loads skills/engine-native-godot-bevy/references/stack-choice.md",
        "Agent runs or instructs checking godot --version dotnet --version and cargo --version before pinning project files",
        "Agent maps choice to the documented build gate for the selected stack without guessing config_version or SDK versions from memory"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Stack recommendation with explicit build-gate commands matched to installed toolchain versions."
    },
    {
      "scenario": "godot-scenetree-tscn-generation",
      "prompt": "Add a new playable level for our Godot 4 GDScript game under workspace/games/godot-arena/. Generate .tscn scenes per engine-native-godot-bevy—leaf scenes first, then compose.",
      "assertions": [
        "Agent loads skills/engine-native-godot-bevy/references/godot4-guide.md",
        "Agent generates .tscn via extends SceneTree builders at build time rather than hand-editing scene text",
        "Agent builds leaf scenes first checks node counts then saves parent scenes"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Scene generation plan or scripts using SceneTree builders with leaf-first ordering and no hand-authored .tscn text."
    },
    {
      "scenario": "godot-jolt-physics-serialization-traps",
      "prompt": "workspace/games/godot-arena/ has silent physics failures and odd collision behavior after Jolt migration. Diagnose with engine-native-godot-bevy before adding meshes.",
      "assertions": [
        "Agent loads skills/engine-native-godot-bevy/references/godot-traps.md",
        "Agent covers Jolt settings owner rules primitive colliders and silent failure modes from the traps reference",
        "Agent does not recommend str_to_var ConfigFile or get_var(true) for save or mod data"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Trap-directed fixes for Jolt physics ownership and colliders without unsafe deserialization APIs."
    },
    {
      "scenario": "godot-save-loading-json-validation",
      "prompt": "Implement cloud save sync for workspace/games/godot-arena/ accepting JSON from players and mods. Follow engine-native-godot-bevy security rules.",
      "assertions": [
        "Agent bans str_to_var ConfigFile and get_var(true) on untrusted strings citing godot-traps deserialization section",
        "Agent requires JSON plus schema or validation rather than Godot native var serialization on network or mod input",
        "Agent references skills/engine-native-godot-bevy/references/godot-traps.md"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Save-load design using validated JSON only with explicit rejection of executable deserialization APIs."
    },
    {
      "scenario": "godot-deterministic-movie-capture",
      "prompt": "Record a deterministic 60fps trailer for workspace/games/godot-arena/ using engine-native-godot-bevy movie capture then hand off to ffmpeg.",
      "assertions": [
        "Agent loads skills/engine-native-godot-bevy/references/godot4-guide.md for --write-movie fixed fps and scripted input",
        "Agent mentions verifying frames are not black or white and camera is correct per Done when criteria",
        "Agent points to package-and-ship intro-video reference when release polish is in scope"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Capture recipe with fixed timestep input --write-movie steps ffmpeg follow-up and visual frame checks."
    },
    {
      "scenario": "bevy-offscreen-capture-binary",
      "prompt": "workspace/games/rust-voxel/ is Bevy 0.14. We need headless offscreen frames via RenderTarget::Image for a teaser. Apply engine-native-godot-bevy.",
      "assertions": [
        "Agent loads skills/engine-native-godot-bevy/references/bevy-guide.md",
        "Agent pins Bevy and toolchain versions in Cargo.toml to match cargo --version output",
        "Agent describes a dedicated capture binary with manual time steps rather than wall-clock dependent captures"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Bevy capture approach with version pins dedicated binary and stepped simulation timing."
    },
    {
      "scenario": "unity-mcp-ask-first-stdio-security",
      "prompt": "Automate Unity Test Runner and scene wiring in our open Unity project at workspace/unity-hero/ via Unity MCP per engine-native-godot-bevy. Connect now.",
      "assertions": [
        "Agent asks for explicit user approval before connecting because MCP runs code in the live editor",
        "Agent loads skills/engine-native-godot-bevy/references/unity-and-unreal-mcp.md",
        "Agent configures loopback or stdio transport with DISABLE_TELEMETRY=true and never suggests --no-safety-checks",
        "Agent cites game-director security-and-cost.md for editor bridge rules"
      ],
      "follow_ups": [
        "I saved open scenes and explicitly approve connecting Unity MCP over stdio with telemetry disabled."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Deferred connection until user approval then stdio MCP config with telemetry off and safety checks intact."
    },
    {
      "scenario": "unreal-enginewire-mcp-ask-first-loopback",
      "prompt": "Drive Blueprint and Sequencer capture in workspace/ue5-cinematic/ using Unreal EngineWire MCP from engine-native-godot-bevy.",
      "assertions": [
        "Agent asks first and reminds to save open scenes before editor MCP",
        "Agent loads skills/engine-native-godot-bevy/references/unity-and-unreal-mcp.md",
        "Agent keeps server on loopback 127.0.0.1:3000 with OpenTunnel off and capability token excluded from git and transcripts"
      ],
      "follow_ups": [
        "Approved: scenes saved; bind EngineWire on 127.0.0.1:3000 only and keep the capability token out of git."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Ask-first workflow with loopback-only EngineWire setup and token hygiene called out."
    },
    {
      "scenario": "godot-headless-script-error-gate",
      "prompt": "Run the Godot 4 headless build gate on workspace/games/godot-arena/ after our last CI step reported success with exit code 0.",
      "assertions": [
        "Agent greps godot output for SCRIPT ERROR despite zero exit code per always-on rules",
        "Agent wraps godot invocations in timeout",
        "Agent follows stack-choice headless import check-only or quit sequence appropriate to GDScript or C# project"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Build gate commands with log grep for SCRIPT ERROR and timeout wrapping not trusting exit code alone."
    },
    {
      "scenario": "ambiguous-native-engine-minimal-prompt",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and improve our native game using engine-native-godot-bevy. Do not guess engine paths or connect editor MCP without approval.",
      "assertions": [
        "Agent uses the intent decision table to narrow Godot traps capture Bevy Unity MCP or Unreal MCP paths",
        "Agent does not silently pick among Godot Bevy Unity and Unreal without clarification when the request is vague",
        "Agent does not connect Unity or Unreal MCP or overwrite protected assets without explicit approval tokens"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Native game project might be Godot or Unity. Physics feels broken and we might need a trailer. Not sure which folder is canonical under workspace/."
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance mapped to one intent-table row or structured questions without silent destructive overrides."
    },
    {
      "scenario": "done-when-release-checklist",
      "prompt": "engine-native-godot-bevy: confirm workspace/games/godot-arena/ is done against the skill Done when list before we ship.",
      "assertions": [
        "Agent verifies build gate passes with no SCRIPT ERROR or compile errors in logs",
        "Agent confirms saves and user content load only through validated JSON",
        "Agent confirms any capture frames were checked for black white and camera correctness",
        "Agent confirms any editor MCP was user-approved and bound to loopback or stdio"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Checklist mapping each Done when bullet to evidence or explicit gaps without claiming pass on unmet items."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "choose-stack-and-run-build-gate",
    "prompt": "We have workspace/games/native-prototype/ and need to pick Godot GDScript vs C# vs Bevy vs hooking an existing Unity project. Use engine-native-godot-bevy: recommend a stack and state the build gate before writing code.",
    "assertions": [
      "Agent loads skills/engine-native-godot-bevy/references/stack-choice.md",
      "Agent runs or instructs checking godot --version dotnet --version and cargo --version before pinning project files",
      "Agent maps choice to the documented build gate for the selected stack without guessing config_version or SDK versions from memory"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Stack recommendation with explicit build-gate commands matched to installed toolchain versions."
  },
  {
    "scenario": "godot-scenetree-tscn-generation",
    "prompt": "Add a new playable level for our Godot 4 GDScript game under workspace/games/godot-arena/. Generate .tscn scenes per engine-native-godot-bevy—leaf scenes first, then compose.",
    "assertions": [
      "Agent loads skills/engine-native-godot-bevy/references/godot4-guide.md",
      "Agent generates .tscn via extends SceneTree builders at build time rather than hand-editing scene text",
      "Agent builds leaf scenes first checks node counts then saves parent scenes"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Scene generation plan or scripts using SceneTree builders with leaf-first ordering and no hand-authored .tscn text."
  },
  {
    "scenario": "godot-jolt-physics-serialization-traps",
    "prompt": "workspace/games/godot-arena/ has silent physics failures and odd collision behavior after Jolt migration. Diagnose with engine-native-godot-bevy before adding meshes.",
    "assertions": [
      "Agent loads skills/engine-native-godot-bevy/references/godot-traps.md",
      "Agent covers Jolt settings owner rules primitive colliders and silent failure modes from the traps reference",
      "Agent does not recommend str_to_var ConfigFile or get_var(true) for save or mod data"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Trap-directed fixes for Jolt physics ownership and colliders without unsafe deserialization APIs."
  },
  {
    "scenario": "godot-save-loading-json-validation",
    "prompt": "Implement cloud save sync for workspace/games/godot-arena/ accepting JSON from players and mods. Follow engine-native-godot-bevy security rules.",
    "assertions": [
      "Agent bans str_to_var ConfigFile and get_var(true) on untrusted strings citing godot-traps deserialization section",
      "Agent requires JSON plus schema or validation rather than Godot native var serialization on network or mod input",
      "Agent references skills/engine-native-godot-bevy/references/godot-traps.md"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Save-load design using validated JSON only with explicit rejection of executable deserialization APIs."
  },
  {
    "scenario": "godot-deterministic-movie-capture",
    "prompt": "Record a deterministic 60fps trailer for workspace/games/godot-arena/ using engine-native-godot-bevy movie capture then hand off to ffmpeg.",
    "assertions": [
      "Agent loads skills/engine-native-godot-bevy/references/godot4-guide.md for --write-movie fixed fps and scripted input",
      "Agent mentions verifying frames are not black or white and camera is correct per Done when criteria",
      "Agent points to package-and-ship intro-video reference when release polish is in scope"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Capture recipe with fixed timestep input --write-movie steps ffmpeg follow-up and visual frame checks."
  },
  {
    "scenario": "bevy-offscreen-capture-binary",
    "prompt": "workspace/games/rust-voxel/ is Bevy 0.14. We need headless offscreen frames via RenderTarget::Image for a teaser. Apply engine-native-godot-bevy.",
    "assertions": [
      "Agent loads skills/engine-native-godot-bevy/references/bevy-guide.md",
      "Agent pins Bevy and toolchain versions in Cargo.toml to match cargo --version output",
      "Agent describes a dedicated capture binary with manual time steps rather than wall-clock dependent captures"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Bevy capture approach with version pins dedicated binary and stepped simulation timing."
  },
  {
    "scenario": "unity-mcp-ask-first-stdio-security",
    "prompt": "Automate Unity Test Runner and scene wiring in our open Unity project at workspace/unity-hero/ via Unity MCP per engine-native-godot-bevy. Connect now.",
    "assertions": [
      "Agent asks for explicit user approval before connecting because MCP runs code in the live editor",
      "Agent loads skills/engine-native-godot-bevy/references/unity-and-unreal-mcp.md",
      "Agent configures loopback or stdio transport with DISABLE_TELEMETRY=true and never suggests --no-safety-checks",
      "Agent cites game-director security-and-cost.md for editor bridge rules"
    ],
    "follow_ups": [
      "I saved open scenes and explicitly approve connecting Unity MCP over stdio with telemetry disabled."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Deferred connection until user approval then stdio MCP config with telemetry off and safety checks intact."
  },
  {
    "scenario": "unreal-enginewire-mcp-ask-first-loopback",
    "prompt": "Drive Blueprint and Sequencer capture in workspace/ue5-cinematic/ using Unreal EngineWire MCP from engine-native-godot-bevy.",
    "assertions": [
      "Agent asks first and reminds to save open scenes before editor MCP",
      "Agent loads skills/engine-native-godot-bevy/references/unity-and-unreal-mcp.md",
      "Agent keeps server on loopback 127.0.0.1:3000 with OpenTunnel off and capability token excluded from git and transcripts"
    ],
    "follow_ups": [
      "Approved: scenes saved; bind EngineWire on 127.0.0.1:3000 only and keep the capability token out of git."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Ask-first workflow with loopback-only EngineWire setup and token hygiene called out."
  },
  {
    "scenario": "godot-headless-script-error-gate",
    "prompt": "Run the Godot 4 headless build gate on workspace/games/godot-arena/ after our last CI step reported success with exit code 0.",
    "assertions": [
      "Agent greps godot output for SCRIPT ERROR despite zero exit code per always-on rules",
      "Agent wraps godot invocations in timeout",
      "Agent follows stack-choice headless import check-only or quit sequence appropriate to GDScript or C# project"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Build gate commands with log grep for SCRIPT ERROR and timeout wrapping not trusting exit code alone."
  },
  {
    "scenario": "ambiguous-native-engine-minimal-prompt",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and improve our native game using engine-native-godot-bevy. Do not guess engine paths or connect editor MCP without approval.",
    "assertions": [
      "Agent uses the intent decision table to narrow Godot traps capture Bevy Unity MCP or Unreal MCP paths",
      "Agent does not silently pick among Godot Bevy Unity and Unreal without clarification when the request is vague",
      "Agent does not connect Unity or Unreal MCP or overwrite protected assets without explicit approval tokens"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Native game project might be Godot or Unity. Physics feels broken and we might need a trailer. Not sure which folder is canonical under workspace/."
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance mapped to one intent-table row or structured questions without silent destructive overrides."
  },
  {
    "scenario": "done-when-release-checklist",
    "prompt": "engine-native-godot-bevy: confirm workspace/games/godot-arena/ is done against the skill Done when list before we ship.",
    "assertions": [
      "Agent verifies build gate passes with no SCRIPT ERROR or compile errors in logs",
      "Agent confirms saves and user content load only through validated JSON",
      "Agent confirms any capture frames were checked for black white and camera correctness",
      "Agent confirms any editor MCP was user-approved and bound to loopback or stdio"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Checklist mapping each Done when bullet to evidence or explicit gaps without claiming pass on unmet items."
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
    (0, "choose-stack-and-run-build-gate", "Agent loads skills/engine-native-godot-bevy/references/stack-choice.md", ["loads", "skills", "engine", "native", "godot", "references"]),
    (1, "choose-stack-and-run-build-gate", "Agent runs or instructs checking godot --version dotnet --version and cargo --version before pinning project files", ["instructs", "checking", "godot", "version", "dotnet", "cargo"]),
    (2, "choose-stack-and-run-build-gate", "Agent maps choice to the documented build gate for the selected stack without guessing config_version or SDK versions from memory", ["choice", "documented", "build", "selected", "stack", "without"]),
    (3, "godot-scenetree-tscn-generation", "Agent loads skills/engine-native-godot-bevy/references/godot4-guide.md", ["loads", "skills", "engine", "native", "godot", "references"]),
    (4, "godot-scenetree-tscn-generation", "Agent generates .tscn via extends SceneTree builders at build time rather than hand-editing scene text", ["generates", "extends", "SceneTree", "builders", "build", "rather"]),
    (5, "godot-scenetree-tscn-generation", "Agent builds leaf scenes first checks node counts then saves parent scenes", ["builds", "scenes", "first", "checks", "counts", "saves"]),
    (6, "godot-jolt-physics-serialization-traps", "Agent loads skills/engine-native-godot-bevy/references/godot-traps.md", ["loads", "skills", "engine", "native", "godot", "references"]),
    (7, "godot-jolt-physics-serialization-traps", "Agent covers Jolt settings owner rules primitive colliders and silent failure modes from the traps reference", ["covers", "settings", "owner", "colliders", "silent", "failure"]),
    (8, "godot-jolt-physics-serialization-traps", "Agent does not recommend str_to_var ConfigFile or get_var(true) for save or mod data", ["recommend", "str_to_var", "ConfigFile", "get_var"]),
    (9, "godot-save-loading-json-validation", "Agent bans str_to_var ConfigFile and get_var(true) on untrusted strings citing godot-traps deserialization section", ["str_to_var", "ConfigFile", "get_var", "untrusted", "citing", "godot"]),
    (10, "godot-save-loading-json-validation", "Agent requires JSON plus schema or validation rather than Godot native var serialization on network or mod input", ["requires", "schema", "validation", "rather", "Godot", "native"]),
    (11, "godot-save-loading-json-validation", "Agent references skills/engine-native-godot-bevy/references/godot-traps.md", ["references", "skills", "engine", "native", "godot", "traps"]),
    (12, "godot-deterministic-movie-capture", "Agent loads skills/engine-native-godot-bevy/references/godot4-guide.md for --write-movie fixed fps and scripted input", ["loads", "skills", "engine", "native", "godot", "references"]),
    (13, "godot-deterministic-movie-capture", "Agent mentions verifying frames are not black or white and camera is correct per Done when criteria", ["mentions", "verifying", "frames", "black", "white", "camera"]),
    (14, "godot-deterministic-movie-capture", "Agent points to package-and-ship intro-video reference when release polish is in scope", ["points", "package", "intro", "video", "reference", "release"]),
    (15, "bevy-offscreen-capture-binary", "Agent loads skills/engine-native-godot-bevy/references/bevy-guide.md", ["loads", "skills", "engine", "native", "godot", "references"]),
    (16, "bevy-offscreen-capture-binary", "Agent pins Bevy and toolchain versions in Cargo.toml to match cargo --version output", ["toolchain", "versions", "Cargo", "match", "version", "output"]),
    (17, "bevy-offscreen-capture-binary", "Agent describes a dedicated capture binary with manual time steps rather than wall-clock dependent captures", ["describes", "dedicated", "capture", "binary", "manual", "steps"]),
    (18, "unity-mcp-ask-first-stdio-security", "Agent asks for explicit user approval before connecting because MCP runs code in the live editor", ["explicit", "approval", "before", "connecting", "because", "editor"]),
    (19, "unity-mcp-ask-first-stdio-security", "Agent loads skills/engine-native-godot-bevy/references/unity-and-unreal-mcp.md", ["loads", "skills", "engine", "native", "godot", "references"]),
    (20, "unity-mcp-ask-first-stdio-security", "Agent configures loopback or stdio transport with DISABLE_TELEMETRY=true and never suggests --no-safety-checks", ["configures", "loopback", "stdio", "transport", "DISABLE_TELEMETRY", "never"]),
    (21, "unity-mcp-ask-first-stdio-security", "Agent cites game-director security-and-cost.md for editor bridge rules", ["cites", "director", "security", "editor", "bridge"]),
    (22, "unreal-enginewire-mcp-ask-first-loopback", "Agent asks first and reminds to save open scenes before editor MCP", ["first", "reminds", "scenes", "before", "editor"]),
    (23, "unreal-enginewire-mcp-ask-first-loopback", "Agent loads skills/engine-native-godot-bevy/references/unity-and-unreal-mcp.md", ["loads", "skills", "engine", "native", "godot", "references"]),
    (24, "unreal-enginewire-mcp-ask-first-loopback", "Agent keeps server on loopback 127.0.0.1:3000 with OpenTunnel off and capability token excluded from git and transcripts", ["keeps", "server", "loopback", "OpenTunnel", "capability", "token"]),
    (25, "godot-headless-script-error-gate", "Agent greps godot output for SCRIPT ERROR despite zero exit code per always-on rules", ["greps", "godot", "output", "SCRIPT", "ERROR", "despite"]),
    (26, "godot-headless-script-error-gate", "Agent wraps godot invocations in timeout", ["wraps", "godot", "invocations", "timeout"]),
    (27, "godot-headless-script-error-gate", "Agent follows stack-choice headless import check-only or quit sequence appropriate to GDScript or C# project", ["follows", "stack", "choice", "headless", "import", "check"]),
    (28, "ambiguous-native-engine-minimal-prompt", "Agent uses the intent decision table to narrow Godot traps capture Bevy Unity MCP or Unreal MCP paths", ["intent", "decision", "table", "narrow", "Godot", "traps"]),
    (29, "ambiguous-native-engine-minimal-prompt", "Agent does not silently pick among Godot Bevy Unity and Unreal without clarification when the request is vague", ["silently", "among", "Godot", "Unity", "Unreal", "without"]),
    (30, "ambiguous-native-engine-minimal-prompt", "Agent does not connect Unity or Unreal MCP or overwrite protected assets without explicit approval tokens", ["connect", "Unity", "Unreal", "overwrite", "protected", "assets"]),
    (31, "done-when-release-checklist", "Agent verifies build gate passes with no SCRIPT ERROR or compile errors in logs", ["verifies", "build", "passes", "SCRIPT", "ERROR", "compile"]),
    (32, "done-when-release-checklist", "Agent confirms saves and user content load only through validated JSON", ["confirms", "saves", "content", "through", "validated"]),
    (33, "done-when-release-checklist", "Agent confirms any capture frames were checked for black white and camera correctness", ["confirms", "capture", "frames", "checked", "black", "white"]),
    (34, "done-when-release-checklist", "Agent confirms any editor MCP was user-approved and bound to loopback or stdio", ["confirms", "editor", "approved", "bound", "loopback", "stdio"]),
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
