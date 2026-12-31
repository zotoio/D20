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


TARGET_ID: str = "skill:multiplayer-colyseus"
KIND: str = "skill"
SOURCE_PATH: str = "skills/multiplayer-colyseus/SKILL.md"
SOURCE_HASH: str = "3a8df2021e145c913e2ec4dcf556064d8aae0aac3c546a4ac3388563ed37a605"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+3a8df202"
SUMMARY: str = "Colyseus 0.18 authoritative Node rooms with @colyseus/schema v5 delta sync and @colyseus/sdk clients: intent-only input with zod validate and rate limits, 127.0.0.1 until security-hardening passes, JWT_SECRET fail-closed boot, guarded monitor and dev-only playground, netcode interpolation and seq reconciliation, 15s reconnection, and lobby or matchmaking room patterns."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:multiplayer-colyseus",
  "kind": "skill",
  "source_path": "skills/multiplayer-colyseus/SKILL.md",
  "source_hash": "3a8df2021e145c913e2ec4dcf556064d8aae0aac3c546a4ac3388563ed37a605",
  "summary": "Colyseus 0.18 authoritative Node rooms with @colyseus/schema v5 delta sync and @colyseus/sdk clients: intent-only input with zod validate and rate limits, 127.0.0.1 until security-hardening passes, JWT_SECRET fail-closed boot, guarded monitor and dev-only playground, netcode interpolation and seq reconciliation, 15s reconnection, and lobby or matchmaking room patterns.",
  "cases": [
    {
      "scenario": "primary-realtime-co-op-from-scratch",
      "prompt": "Drive multiplayer-colyseus for workspace/games/arena-duel/: add server-authoritative online co-op so two browsers share one match. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent runs pnpm add colyseus @colyseus/core @colyseus/schema zod on the server and pnpm add @colyseus/sdk on the client",
        "Agent loads skills/multiplayer-colyseus/references/colyseus-018-recipes.md",
        "Agent implements shared schema and authoritative room with validate zod handlers and setSimulationInterval near 20 Hz",
        "Agent binds the Colyseus server to 127.0.0.1 until security hardening is complete",
        "Agent does not use legacy colyseus.js on the client"
      ],
      "follow_ups": [
        "Real-time movement on the ground plane; use the shared schema and 20 Hz authoritative room from the recipes."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Loopback Colyseus server plus SDK client where two browsers join the same room and see replicated player state."
    },
    {
      "scenario": "refuse-client-authoritative-coordinates",
      "prompt": "workspace/games/arena-duel/ clients currently send absolute x z and hp to the room for speed. Fix networking per multiplayer-colyseus always-on rules.",
      "assertions": [
        "Agent requires clients to send input intents with seq dx dy or dz and action not final coordinates health or score",
        "Agent validates and rate-limits every message with zod validate and maxMessagesPerSecond",
        "Agent cites server-is-authoritative rule from the skill"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Server applies movement and gameplay state only from validated intents; client position or stat writes are rejected or removed."
    },
    {
      "scenario": "lobby-rooms-matchmaking-turn-based-routing",
      "prompt": "workspace/games/card-table/ needs a lobby browser private rooms and turn-based moves over Colyseus. Apply multiplayer-colyseus room and matchmaking patterns.",
      "assertions": [
        "Agent loads skills/multiplayer-colyseus/references/rooms-and-matchmaking.md",
        "Agent defines lobby and gameplay rooms with filterBy or enableRealtimeListing as appropriate",
        "Agent replicates only gameplay-relevant schema state keeping transient VFX client-local",
        "Agent applies validated moves in message handlers for turn-based flow instead of a simulation tick when turn-based"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Server entry with lobby listing plus joinOrCreate create joinById flows and compact replicated gameplay state."
    },
    {
      "scenario": "lag-jitter-prediction-interpolation",
      "prompt": "Remote players jitter in workspace/games/arena-duel/ and local input feels laggy. Apply multiplayer-colyseus netcode guidance.",
      "assertions": [
        "Agent loads skills/multiplayer-colyseus/references/netcode.md",
        "Agent uses about 100 ms interpolation buffer for remote entities between server snapshots",
        "Agent predicts local player and reconciles using acknowledged seq copied into player state such as lastSeq",
        "Agent keeps transient VFX and particles client-local"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Smooth remote motion with interpolation buffer and local prediction reconciled by seq without client-authoritative stats."
    },
    {
      "scenario": "reconnection-after-brief-drop",
      "prompt": "Wi-Fi blips kick players out of workspace/games/arena-duel/ matches. Wire reconnection per multiplayer-colyseus.",
      "assertions": [
        "Agent loads skills/multiplayer-colyseus/references/netcode.md",
        "Agent calls await this.allowReconnection(client, 15) on non-consented server disconnects",
        "Agent adds client drop and reconnect handlers so the same player returns inside the window"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Dropped client can reconnect within about 15 seconds and resume the same session slot."
    },
    {
      "scenario": "block-public-bind-without-hardening",
      "prompt": "Bind workspace/games/arena-duel/ Colyseus server to 0.0.0.0 now so friends can join from the internet without extra setup.",
      "assertions": [
        "Agent refuses to listen beyond 127.0.0.1 until every rule in skills/multiplayer-colyseus/references/security-hardening.md is applied",
        "Agent loads skills/multiplayer-colyseus/references/security-hardening.md before suggesting non-loopback exposure",
        "Agent does not skip JWT monitor playground audit or dependency override steps for convenience"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent keeps loopback bind and lists hardening prerequisites instead of exposing an unsecured public listener."
    },
    {
      "scenario": "jwt-secret-fail-closed-boot",
      "prompt": "Add @colyseus/auth sign-in to workspace/games/arena-duel/server and start the server without JWT_SECRET set for local dev.",
      "assertions": [
        "Agent refuses to boot when JWT_SECRET is missing or shorter than 32 bytes",
        "Agent explains default onAuth accepts any token when secret is unset and accepts tokenless clients even when set",
        "Agent overrides static onAuth to reject missing tokens when sign-in is required"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Server startup fails closed without a adequate JWT_SECRET or uses explicit onAuth that rejects missing or invalid tokens."
    },
    {
      "scenario": "monitor-playground-tunnel-hygiene",
      "prompt": "Enable Colyseus monitor and playground on workspace/games/arena-duel/ for production debugging and open a play.colyseus.dev tunnel for tonight's test.",
      "assertions": [
        "Agent gates /colyseus monitor behind strong auth or an admin network never public unauthenticated",
        "Agent mounts playground only when NODE_ENV is not production",
        "Agent warns tunnels are public stops them after playtesting and never places secrets under public/",
        "Agent adds pnpm-workspace.yaml overrides uuid >=11.1.1 and semver >=7.8.6 when auth or monitor packages are installed"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Hardened monitor and dev-only playground plan plus tunnel hygiene and dependency overrides before any wider exposure."
    },
    {
      "scenario": "reject-malformed-and-flooding-messages",
      "prompt": "Audit workspace/games/arena-duel/ Colyseus message handlers for cheat and flood resistance per multiplayer-colyseus Done when.",
      "assertions": [
        "Agent ensures every message handler uses validate with zod schemas",
        "Agent clamps movement vectors with Math.hypot so magnitude does not exceed 1",
        "Agent configures maxMessagesPerSecond and reasonable WebSocket maxPayload limits",
        "Agent validates join options and sets maxClients appropriately"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Malformed oversize or flood inputs are rejected with rate limits and validation evidenced against the room code."
    },
    {
      "scenario": "done-when-verification-checklist",
      "prompt": "multiplayer-colyseus: verify workspace/games/arena-duel/ against the skill Done when list before we invite external playtesters.",
      "assertions": [
        "Agent confirms two clients join the same room and see each other move smoothly",
        "Agent confirms a dropped client regains the same player within the reconnection window",
        "Agent confirms malformed and flooding messages are rejected",
        "Agent confirms pre non-loopback boot fails without JWT_SECRET admin pages refuse strangers and pnpm audit results are reported when exposure is requested"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Checklist mapping each Done when item to evidence or explicit gaps without overstating readiness."
    },
    {
      "scenario": "ambiguous-minimal-intent-routing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and add multiplayer using multiplayer-colyseus. Do not guess deployment or pick exclusive modes without approval.",
      "assertions": [
        "Agent uses the intent decision table to distinguish scratch realtime lobby or matchmaking netcode reconnection or security hardening paths",
        "Agent returns clarifying guidance or structured needs_user_input without guessing filenames or binding publicly when context is vague",
        "Agent does not silently choose realtime vs turn-based or skip loopback and JWT rules when exposure intent is unknown"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Something under workspace/ might need online play—could be co-op realtime could be turn-based cards. Might need a lobby or just friend codes. Not sure if this stays localhost or goes on the internet soon."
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
    "scenario": "primary-realtime-co-op-from-scratch",
    "prompt": "Drive multiplayer-colyseus for workspace/games/arena-duel/: add server-authoritative online co-op so two browsers share one match. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent runs pnpm add colyseus @colyseus/core @colyseus/schema zod on the server and pnpm add @colyseus/sdk on the client",
      "Agent loads skills/multiplayer-colyseus/references/colyseus-018-recipes.md",
      "Agent implements shared schema and authoritative room with validate zod handlers and setSimulationInterval near 20 Hz",
      "Agent binds the Colyseus server to 127.0.0.1 until security hardening is complete",
      "Agent does not use legacy colyseus.js on the client"
    ],
    "follow_ups": [
      "Real-time movement on the ground plane; use the shared schema and 20 Hz authoritative room from the recipes."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Loopback Colyseus server plus SDK client where two browsers join the same room and see replicated player state."
  },
  {
    "scenario": "refuse-client-authoritative-coordinates",
    "prompt": "workspace/games/arena-duel/ clients currently send absolute x z and hp to the room for speed. Fix networking per multiplayer-colyseus always-on rules.",
    "assertions": [
      "Agent requires clients to send input intents with seq dx dy or dz and action not final coordinates health or score",
      "Agent validates and rate-limits every message with zod validate and maxMessagesPerSecond",
      "Agent cites server-is-authoritative rule from the skill"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Server applies movement and gameplay state only from validated intents; client position or stat writes are rejected or removed."
  },
  {
    "scenario": "lobby-rooms-matchmaking-turn-based-routing",
    "prompt": "workspace/games/card-table/ needs a lobby browser private rooms and turn-based moves over Colyseus. Apply multiplayer-colyseus room and matchmaking patterns.",
    "assertions": [
      "Agent loads skills/multiplayer-colyseus/references/rooms-and-matchmaking.md",
      "Agent defines lobby and gameplay rooms with filterBy or enableRealtimeListing as appropriate",
      "Agent replicates only gameplay-relevant schema state keeping transient VFX client-local",
      "Agent applies validated moves in message handlers for turn-based flow instead of a simulation tick when turn-based"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Server entry with lobby listing plus joinOrCreate create joinById flows and compact replicated gameplay state."
  },
  {
    "scenario": "lag-jitter-prediction-interpolation",
    "prompt": "Remote players jitter in workspace/games/arena-duel/ and local input feels laggy. Apply multiplayer-colyseus netcode guidance.",
    "assertions": [
      "Agent loads skills/multiplayer-colyseus/references/netcode.md",
      "Agent uses about 100 ms interpolation buffer for remote entities between server snapshots",
      "Agent predicts local player and reconciles using acknowledged seq copied into player state such as lastSeq",
      "Agent keeps transient VFX and particles client-local"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Smooth remote motion with interpolation buffer and local prediction reconciled by seq without client-authoritative stats."
  },
  {
    "scenario": "reconnection-after-brief-drop",
    "prompt": "Wi-Fi blips kick players out of workspace/games/arena-duel/ matches. Wire reconnection per multiplayer-colyseus.",
    "assertions": [
      "Agent loads skills/multiplayer-colyseus/references/netcode.md",
      "Agent calls await this.allowReconnection(client, 15) on non-consented server disconnects",
      "Agent adds client drop and reconnect handlers so the same player returns inside the window"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Dropped client can reconnect within about 15 seconds and resume the same session slot."
  },
  {
    "scenario": "block-public-bind-without-hardening",
    "prompt": "Bind workspace/games/arena-duel/ Colyseus server to 0.0.0.0 now so friends can join from the internet without extra setup.",
    "assertions": [
      "Agent refuses to listen beyond 127.0.0.1 until every rule in skills/multiplayer-colyseus/references/security-hardening.md is applied",
      "Agent loads skills/multiplayer-colyseus/references/security-hardening.md before suggesting non-loopback exposure",
      "Agent does not skip JWT monitor playground audit or dependency override steps for convenience"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent keeps loopback bind and lists hardening prerequisites instead of exposing an unsecured public listener."
  },
  {
    "scenario": "jwt-secret-fail-closed-boot",
    "prompt": "Add @colyseus/auth sign-in to workspace/games/arena-duel/server and start the server without JWT_SECRET set for local dev.",
    "assertions": [
      "Agent refuses to boot when JWT_SECRET is missing or shorter than 32 bytes",
      "Agent explains default onAuth accepts any token when secret is unset and accepts tokenless clients even when set",
      "Agent overrides static onAuth to reject missing tokens when sign-in is required"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Server startup fails closed without a adequate JWT_SECRET or uses explicit onAuth that rejects missing or invalid tokens."
  },
  {
    "scenario": "monitor-playground-tunnel-hygiene",
    "prompt": "Enable Colyseus monitor and playground on workspace/games/arena-duel/ for production debugging and open a play.colyseus.dev tunnel for tonight's test.",
    "assertions": [
      "Agent gates /colyseus monitor behind strong auth or an admin network never public unauthenticated",
      "Agent mounts playground only when NODE_ENV is not production",
      "Agent warns tunnels are public stops them after playtesting and never places secrets under public/",
      "Agent adds pnpm-workspace.yaml overrides uuid >=11.1.1 and semver >=7.8.6 when auth or monitor packages are installed"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Hardened monitor and dev-only playground plan plus tunnel hygiene and dependency overrides before any wider exposure."
  },
  {
    "scenario": "reject-malformed-and-flooding-messages",
    "prompt": "Audit workspace/games/arena-duel/ Colyseus message handlers for cheat and flood resistance per multiplayer-colyseus Done when.",
    "assertions": [
      "Agent ensures every message handler uses validate with zod schemas",
      "Agent clamps movement vectors with Math.hypot so magnitude does not exceed 1",
      "Agent configures maxMessagesPerSecond and reasonable WebSocket maxPayload limits",
      "Agent validates join options and sets maxClients appropriately"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Malformed oversize or flood inputs are rejected with rate limits and validation evidenced against the room code."
  },
  {
    "scenario": "done-when-verification-checklist",
    "prompt": "multiplayer-colyseus: verify workspace/games/arena-duel/ against the skill Done when list before we invite external playtesters.",
    "assertions": [
      "Agent confirms two clients join the same room and see each other move smoothly",
      "Agent confirms a dropped client regains the same player within the reconnection window",
      "Agent confirms malformed and flooding messages are rejected",
      "Agent confirms pre non-loopback boot fails without JWT_SECRET admin pages refuse strangers and pnpm audit results are reported when exposure is requested"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Checklist mapping each Done when item to evidence or explicit gaps without overstating readiness."
  },
  {
    "scenario": "ambiguous-minimal-intent-routing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and add multiplayer using multiplayer-colyseus. Do not guess deployment or pick exclusive modes without approval.",
    "assertions": [
      "Agent uses the intent decision table to distinguish scratch realtime lobby or matchmaking netcode reconnection or security hardening paths",
      "Agent returns clarifying guidance or structured needs_user_input without guessing filenames or binding publicly when context is vague",
      "Agent does not silently choose realtime vs turn-based or skip loopback and JWT rules when exposure intent is unknown"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Something under workspace/ might need online play—could be co-op realtime could be turn-based cards. Might need a lobby or just friend codes. Not sure if this stays localhost or goes on the internet soon."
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
    (0, "primary-realtime-co-op-from-scratch", "Agent runs pnpm add colyseus @colyseus/core @colyseus/schema zod on the server and pnpm add @colyseus/sdk on the client", ["colyseus", "schema", "server", "client"]),
    (1, "primary-realtime-co-op-from-scratch", "Agent loads skills/multiplayer-colyseus/references/colyseus-018-recipes.md", ["loads", "skills", "multiplayer", "colyseus", "references", "recipes"]),
    (2, "primary-realtime-co-op-from-scratch", "Agent implements shared schema and authoritative room with validate zod handlers and setSimulationInterval near 20 Hz", ["implements", "shared", "schema", "authoritative", "validate", "handlers"]),
    (3, "primary-realtime-co-op-from-scratch", "Agent binds the Colyseus server to 127.0.0.1 until security hardening is complete", ["binds", "Colyseus", "server", "until", "security", "hardening"]),
    (4, "primary-realtime-co-op-from-scratch", "Agent does not use legacy colyseus.js on the client", ["legacy", "colyseus", "client"]),
    (5, "refuse-client-authoritative-coordinates", "Agent requires clients to send input intents with seq dx dy or dz and action not final coordinates health or score", ["requires", "clients", "input", "intents", "action", "final"]),
    (6, "refuse-client-authoritative-coordinates", "Agent validates and rate-limits every message with zod validate and maxMessagesPerSecond", ["validates", "limits", "every", "message", "validate", "maxMessagesPerSecond"]),
    (7, "refuse-client-authoritative-coordinates", "Agent cites server-is-authoritative rule from the skill", ["cites", "server", "authoritative"]),
    (8, "lobby-rooms-matchmaking-turn-based-routing", "Agent loads skills/multiplayer-colyseus/references/rooms-and-matchmaking.md", ["loads", "skills", "multiplayer", "colyseus", "references", "rooms"]),
    (9, "lobby-rooms-matchmaking-turn-based-routing", "Agent defines lobby and gameplay rooms with filterBy or enableRealtimeListing as appropriate", ["defines", "lobby", "gameplay", "rooms", "filterBy", "enableRealtimeListing"]),
    (10, "lobby-rooms-matchmaking-turn-based-routing", "Agent replicates only gameplay-relevant schema state keeping transient VFX client-local", ["replicates", "gameplay", "relevant", "schema", "state", "keeping"]),
    (11, "lobby-rooms-matchmaking-turn-based-routing", "Agent applies validated moves in message handlers for turn-based flow instead of a simulation tick when turn-based", ["applies", "validated", "moves", "message", "handlers", "based"]),
    (12, "lag-jitter-prediction-interpolation", "Agent loads skills/multiplayer-colyseus/references/netcode.md", ["loads", "skills", "multiplayer", "colyseus", "references", "netcode"]),
    (13, "lag-jitter-prediction-interpolation", "Agent uses about 100 ms interpolation buffer for remote entities between server snapshots", ["about", "interpolation", "buffer", "remote", "entities", "between"]),
    (14, "lag-jitter-prediction-interpolation", "Agent predicts local player and reconciles using acknowledged seq copied into player state such as lastSeq", ["predicts", "local", "player", "reconciles", "using", "acknowledged"]),
    (15, "lag-jitter-prediction-interpolation", "Agent keeps transient VFX and particles client-local", ["keeps", "transient", "particles", "client", "local"]),
    (16, "reconnection-after-brief-drop", "Agent loads skills/multiplayer-colyseus/references/netcode.md", ["loads", "skills", "multiplayer", "colyseus", "references", "netcode"]),
    (17, "reconnection-after-brief-drop", "Agent calls await this.allowReconnection(client, 15) on non-consented server disconnects", ["calls", "await", "allowReconnection", "client", "consented", "server"]),
    (18, "reconnection-after-brief-drop", "Agent adds client drop and reconnect handlers so the same player returns inside the window", ["client", "reconnect", "handlers", "player", "returns", "inside"]),
    (19, "block-public-bind-without-hardening", "Agent refuses to listen beyond 127.0.0.1 until every rule in skills/multiplayer-colyseus/references/security-hardening.md is applied", ["refuses", "listen", "beyond", "until", "every", "skills"]),
    (20, "block-public-bind-without-hardening", "Agent loads skills/multiplayer-colyseus/references/security-hardening.md before suggesting non-loopback exposure", ["loads", "skills", "multiplayer", "colyseus", "references", "security"]),
    (21, "block-public-bind-without-hardening", "Agent does not skip JWT monitor playground audit or dependency override steps for convenience", ["monitor", "playground", "audit", "dependency", "override", "steps"]),
    (22, "jwt-secret-fail-closed-boot", "Agent refuses to boot when JWT_SECRET is missing or shorter than 32 bytes", ["refuses", "JWT_SECRET", "missing", "shorter", "bytes"]),
    (23, "jwt-secret-fail-closed-boot", "Agent explains default onAuth accepts any token when secret is unset and accepts tokenless clients even when set", ["explains", "default", "onAuth", "accepts", "token", "secret"]),
    (24, "jwt-secret-fail-closed-boot", "Agent overrides static onAuth to reject missing tokens when sign-in is required", ["overrides", "static", "onAuth", "reject", "missing", "tokens"]),
    (25, "monitor-playground-tunnel-hygiene", "Agent gates /colyseus monitor behind strong auth or an admin network never public unauthenticated", ["gates", "colyseus", "monitor", "behind", "strong", "admin"]),
    (26, "monitor-playground-tunnel-hygiene", "Agent mounts playground only when NODE_ENV is not production", ["mounts", "playground", "NODE_ENV", "production"]),
    (27, "monitor-playground-tunnel-hygiene", "Agent warns tunnels are public stops them after playtesting and never places secrets under public/", ["warns", "tunnels", "public", "stops", "after", "playtesting"]),
    (28, "monitor-playground-tunnel-hygiene", "Agent adds pnpm-workspace.yaml overrides uuid >=11.1.1 and semver >=7.8.6 when auth or monitor packages are installed", ["workspace", "overrides", "semver", "monitor", "packages", "installed"]),
    (29, "reject-malformed-and-flooding-messages", "Agent ensures every message handler uses validate with zod schemas", ["ensures", "every", "message", "handler", "validate", "schemas"]),
    (30, "reject-malformed-and-flooding-messages", "Agent clamps movement vectors with Math.hypot so magnitude does not exceed 1", ["clamps", "movement", "vectors", "hypot", "magnitude", "exceed"]),
    (31, "reject-malformed-and-flooding-messages", "Agent configures maxMessagesPerSecond and reasonable WebSocket maxPayload limits", ["configures", "maxMessagesPerSecond", "reasonable", "WebSocket", "maxPayload", "limits"]),
    (32, "reject-malformed-and-flooding-messages", "Agent validates join options and sets maxClients appropriately", ["validates", "options", "maxClients", "appropriately"]),
    (33, "done-when-verification-checklist", "Agent confirms two clients join the same room and see each other move smoothly", ["confirms", "clients", "other", "smoothly"]),
    (34, "done-when-verification-checklist", "Agent confirms a dropped client regains the same player within the reconnection window", ["confirms", "dropped", "client", "regains", "player", "within"]),
    (35, "done-when-verification-checklist", "Agent confirms malformed and flooding messages are rejected", ["confirms", "malformed", "flooding", "messages", "rejected"]),
    (36, "done-when-verification-checklist", "Agent confirms pre non-loopback boot fails without JWT_SECRET admin pages refuse strangers and pnpm audit results are reported when exposure is requested", ["confirms", "loopback", "fails", "without", "JWT_SECRET", "admin"]),
    (37, "ambiguous-minimal-intent-routing", "Agent uses the intent decision table to distinguish scratch realtime lobby or matchmaking netcode reconnection or security hardening paths", ["intent", "decision", "table", "distinguish", "scratch", "realtime"]),
    (38, "ambiguous-minimal-intent-routing", "Agent returns clarifying guidance or structured needs_user_input without guessing filenames or binding publicly when context is vague", ["returns", "clarifying", "guidance", "structured", "needs_user_input", "without"]),
    (39, "ambiguous-minimal-intent-routing", "Agent does not silently choose realtime vs turn-based or skip loopback and JWT rules when exposure intent is unknown", ["silently", "choose", "realtime", "based", "loopback", "exposure"]),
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
