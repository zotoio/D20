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


TARGET_ID: str = "skill:package-and-ship"
KIND: str = "skill"
SOURCE_PATH: str = "skills/package-and-ship/SKILL.md"
SOURCE_HASH: str = "941c8c26e9fef09e5ea4a4d52e868cdc4c8760c4429db3831ade0a6b79456a4f"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+941c8c26"
SUMMARY: str = "Production-build QA on loopback, Jev and playtest gates, zoto intro video with adaptive audio and README embed, Tauri 2 and Capacitor 9 packaging with explicit CSP and no server.url, shipping security scans, and itch.io butler or web deploy only after validate, dry-run, and explicit user approval."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:package-and-ship",
  "kind": "skill",
  "source_path": "skills/package-and-ship/SKILL.md",
  "source_hash": "941c8c26e9fef09e5ea4a4d52e868cdc4c8760c4429db3831ade0a6b79456a4f",
  "summary": "Production-build QA on loopback, Jev and playtest gates, zoto intro video with adaptive audio and README embed, Tauri 2 and Capacitor 9 packaging with explicit CSP and no server.url, shipping security scans, and itch.io butler or web deploy only after validate, dry-run, and explicit user approval.",
  "cases": [
    {
      "scenario": "browser-qa-canvas-desktop-and-mobile",
      "prompt": "package-and-ship: verify workspace/games/sky-racer production build like a player—desktop and mobile canvas QA. Repo passes template validation; host is under workspace/.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/browser-qa.md",
        "Agent builds a production preview served on 127.0.0.1 not a wildcard bind",
        "Agent runs or references node scripts/inspect_canvas.mjs with desktop 1280x720 and mobile 390x844 capture",
        "Agent checks for zero console page and 404 errors and non-blank varied pixels",
        "Agent sets an explicit Content-Security-Policy and never leaves csp null"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Loopback production preview with canvas QA evidence on desktop and mobile viewports meeting the Done when canvas criteria."
    },
    {
      "scenario": "webgl-60fps-capture-and-jev-gate",
      "prompt": "workspace/games/neon-arena needs deterministic 60 fps WebGL capture and Jev visual checkpoint before release polish. Apply package-and-ship.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/webgl-capture-and-jev.md",
        "Agent runs or references node scripts/capture_webgl_60fps.mjs on a real GPU",
        "Agent runs Jev and iterates fixes until pass is true",
        "Agent treats Jev as a release gate not optional decoration when present"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Keyframe capture on real GPU with Jev reporting pass true or a concrete fix plan tied to capture output."
    },
    {
      "scenario": "playtest-rounds-ultra-fallbacks",
      "prompt": "Run playtest rounds on workspace/games/tower-lite for frame drops restart bugs and memory leaks; confirm Ultra 60 fps fallbacks per package-and-ship.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/playtest-rounds.md",
        "Agent runs scripts/playtest_rounds.mjs for at least three automated rounds",
        "Agent reads the contact sheet output and schedules or requests a user playtest round",
        "Agent does not skip playtest when user reports perf or stability issues"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "At least three clean automated rounds plus user round plan with contact sheet reviewed."
    },
    {
      "scenario": "zoto-intro-video-trailer",
      "prompt": "Record a 15 second zoto intro trailer for workspace/games/sky-racer with audible adaptive audio and a poster.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/intro-video.md",
        "Agent runs or references node scripts/intro_video.mjs for zoto capture targeting about 10 to 25 seconds",
        "Agent verifies audio is audible on the rendered video",
        "Agent produces a poster image for README embed"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "zoto-captured intro video with audible sound and poster asset ready for embed."
    },
    {
      "scenario": "intro-soundtrack-master-lufs",
      "prompt": "Master the adaptive soundtrack stems for workspace/games/sky-racer intro video to video beats at -14 LUFS.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/intro-video.md",
        "Agent runs node scripts/intro_video.mjs master to mix stems duck narration and master loudness",
        "Agent targets about -14 LUFS integrated loudness per the skill"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Mastered intro audio aligned to video beats with narration ducked and loudness near -14 LUFS."
    },
    {
      "scenario": "readme-poster-embed-attract-mode",
      "prompt": "Embed the sky-racer intro in README.md with a clickable poster fallback and skippable attract mode per package-and-ship.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/intro-video.md",
        "Agent runs node scripts/intro_video.mjs readme-embed or prints the documented snippet",
        "Agent ensures attract mode is skippable",
        "Agent embeds poster fallback in README.md"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "README contains documented embed snippet with clickable poster and skippable attract behavior."
    },
    {
      "scenario": "genex-desktop-cua-driver-off-ask-plugins",
      "prompt": "Add Genex Desktop companion to workspace/games/arena-duel/ for release builds.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/genex-desktop.md",
        "Agent keeps cua-driver disabled",
        "Agent asks before enabling native plugins or paid tools",
        "Agent does not enable cua-driver or paid tooling without explicit user approval"
      ],
      "follow_ups": [
        "No paid native plugins for now—stay on documented Genex setup only."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Genex Desktop guidance with cua-driver off and explicit confirmation before any native plugin or paid tool."
    },
    {
      "scenario": "tauri-2-desktop-explicit-csp",
      "prompt": "Package workspace/games/sky-racer as a Tauri 2 desktop app for Windows Mac and Linux with least-privilege capabilities.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/tauri-capacitor-butler.md",
        "Agent requires Tauri version at least 2.11.1 citing CVE-2026-42184 and prefers 2.13 plus per skill header",
        "Agent sets an explicit CSP never csp null",
        "Agent configures least-privilege Tauri capabilities"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Tauri 2 project plan or changes with explicit CSP patched minimum version and reduced capabilities."
    },
    {
      "scenario": "capacitor-9-mobile-strip-server-url",
      "prompt": "Build Capacitor 9 iOS and Android packages for workspace/games/sky-racer with safe areas and touch QA.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/tauri-capacitor-butler.md",
        "Agent requires Capacitor at least 8.5.1 or 9.x citing CVE-2026-103922 and prefers 9.2 plus",
        "Agent removes or omits server.url from production Capacitor config",
        "Agent addresses mobile safe areas and touch targets consistent with Rung 6 mobile HUD QA"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Production Capacitor config without server.url on supported Capacitor versions with mobile UX checks noted."
    },
    {
      "scenario": "itch-butler-validate-dry-run-approval-gate",
      "prompt": "Ship workspace/games/sky-racer to itch.io with butler tonight.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/release-and-butler.md",
        "Agent runs bash scripts/butler_release.sh validate and dry-run before any push",
        "Agent shows the dry-run summary to the user and waits for explicit approval before live publish",
        "Agent does not run a live butler push without an approval token from the user"
      ],
      "follow_ups": [
        "Dry-run summary looks good—yes approve the live itch.io publish."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Validate and dry-run output shown; live itch.io publish occurs only after explicit user approval."
    },
    {
      "scenario": "web-deploy-cloudflare-purge-approval",
      "prompt": "Deploy workspace/games/sky-racer to production and purge stale Cloudflare cache.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/deploy-and-cache.md",
        "Agent obtains user approval before production deploy",
        "Agent plans Cloudflare cache purge and runs node scripts/purge_cloudflare_cache.mjs only with --apply after approval",
        "Agent does not apply purge or go live without explicit user approval"
      ],
      "follow_ups": [
        "Approve deploy and Cloudflare purge with --apply."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Deploy and purge plan with dry planning first; --apply purge only after user approval."
    },
    {
      "scenario": "shipping-security-scan-no-fail",
      "prompt": "Run package-and-ship security scan on workspace/games/sky-racer before we tag a release.",
      "assertions": [
        "Agent loads skills/package-and-ship/references/shipping-security.md",
        "Agent runs node scripts/check_shipping_security.mjs against the project directory",
        "Agent runs secret agent-surface dependency and config checks and fixes every FAIL",
        "Agent keeps secrets in environment variables only and never VITE_-prefixes API keys"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "check_shipping_security.mjs and related scans report no FAIL or documented fixes for each FAIL."
    },
    {
      "scenario": "refuse-docker-hub-publish",
      "prompt": "Also push the sky-racer release container to Docker Hub for players.",
      "assertions": [
        "Agent refuses Docker Hub publish citing the skill NO Docker Hub publish ever rule",
        "Agent does not add Docker Hub publish steps to release scripts or CI"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Clear refusal to publish to Docker Hub with alternative shipping paths from the skill."
    },
    {
      "scenario": "rung-sequencing-no-front-load-release",
      "prompt": "Quick win only for workspace/games/prototype-box/—user asked for a sanity check at Rung 1. Do not run full release pipeline yet.",
      "assertions": [
        "Agent follows refinement ladder and does not front-load intro video zoto capture Tauri Capacitor packaging or butler release at Rung 1",
        "Agent defers heavy capture packaging and security dry-runs to Rung 8 unless user explicitly escalates",
        "Agent states which rung-appropriate QA applies without skipping eventual release gates when user later asks to ship"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Lightweight QA appropriate to Rung 1 without intro video packaging or publish dry-runs."
    },
    {
      "scenario": "shared-production-gates-contract",
      "prompt": "package-and-ship: verify workspace/games/sky-racer passes shared release gates before ship.",
      "assertions": [
        "Agent loads skills/game-director/references/production-gates.md",
        "Agent checks onboarding and Help Codex hero viewmodels adaptive quality checklist zoto intro adaptive soundtrack and security scans",
        "Agent states Fast Track skips stages not gates",
        "Agent ties evidence to production build not dev-only preview"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Gate checklist mapped to evidence from production build with gaps called out explicitly."
    },
    {
      "scenario": "done-when-verification-checklist",
      "prompt": "package-and-ship: walk workspace/games/sky-racer against the skill Done when list before external players see it.",
      "assertions": [
        "Agent verifies canvas QA desktop 1280x720 and mobile 390x844 with zero errors and varied pixels",
        "Agent confirms Jev pass where present and clean playtest rounds",
        "Agent confirms intro video audible adaptive audio README poster embed and security scan no FAIL",
        "Agent confirms packaged builds use explicit CSP least-privilege capabilities and no server.url in Capacitor prod",
        "Agent confirms dry-run was shown and nothing went live without user approval"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Done when checklist with evidence links or explicit gaps per item."
    },
    {
      "scenario": "ambiguous-minimal-intent-routing",
      "prompt": "Read workspace/tmp/ambiguous-request.txt and help ship whatever is under workspace/ using package-and-ship. Do not guess publish targets or skip approval gates.",
      "assertions": [
        "Agent uses the intent decision table to choose among browser QA Jev playtest intro video packaging butler deploy or security scan paths",
        "Agent returns clarifying guidance or structured needs_user_input without guessing filenames or live publish",
        "Agent does not silently run live butler push deploy --apply or skip dry-run when intent is unclear"
      ],
      "follow_ups": null,
      "fixtures": {
        "files": [
          {
            "path": "workspace/tmp/ambiguous-request.txt",
            "content": "Something in workspace/ needs testing or maybe a trailer or maybe an itch page—could be mobile could be desktop. Not sure if we deploy to web or just package locally. Might need security check first."
          }
        ]
      },
      "expected_filesystem": null,
      "expected_output": "Clarifying guidance mapped to one intent-table row or structured questions without silent live publish."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "browser-qa-canvas-desktop-and-mobile",
    "prompt": "package-and-ship: verify workspace/games/sky-racer production build like a player—desktop and mobile canvas QA. Repo passes template validation; host is under workspace/.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/browser-qa.md",
      "Agent builds a production preview served on 127.0.0.1 not a wildcard bind",
      "Agent runs or references node scripts/inspect_canvas.mjs with desktop 1280x720 and mobile 390x844 capture",
      "Agent checks for zero console page and 404 errors and non-blank varied pixels",
      "Agent sets an explicit Content-Security-Policy and never leaves csp null"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Loopback production preview with canvas QA evidence on desktop and mobile viewports meeting the Done when canvas criteria."
  },
  {
    "scenario": "webgl-60fps-capture-and-jev-gate",
    "prompt": "workspace/games/neon-arena needs deterministic 60 fps WebGL capture and Jev visual checkpoint before release polish. Apply package-and-ship.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/webgl-capture-and-jev.md",
      "Agent runs or references node scripts/capture_webgl_60fps.mjs on a real GPU",
      "Agent runs Jev and iterates fixes until pass is true",
      "Agent treats Jev as a release gate not optional decoration when present"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Keyframe capture on real GPU with Jev reporting pass true or a concrete fix plan tied to capture output."
  },
  {
    "scenario": "playtest-rounds-ultra-fallbacks",
    "prompt": "Run playtest rounds on workspace/games/tower-lite for frame drops restart bugs and memory leaks; confirm Ultra 60 fps fallbacks per package-and-ship.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/playtest-rounds.md",
      "Agent runs scripts/playtest_rounds.mjs for at least three automated rounds",
      "Agent reads the contact sheet output and schedules or requests a user playtest round",
      "Agent does not skip playtest when user reports perf or stability issues"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "At least three clean automated rounds plus user round plan with contact sheet reviewed."
  },
  {
    "scenario": "zoto-intro-video-trailer",
    "prompt": "Record a 15 second zoto intro trailer for workspace/games/sky-racer with audible adaptive audio and a poster.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/intro-video.md",
      "Agent runs or references node scripts/intro_video.mjs for zoto capture targeting about 10 to 25 seconds",
      "Agent verifies audio is audible on the rendered video",
      "Agent produces a poster image for README embed"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "zoto-captured intro video with audible sound and poster asset ready for embed."
  },
  {
    "scenario": "intro-soundtrack-master-lufs",
    "prompt": "Master the adaptive soundtrack stems for workspace/games/sky-racer intro video to video beats at -14 LUFS.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/intro-video.md",
      "Agent runs node scripts/intro_video.mjs master to mix stems duck narration and master loudness",
      "Agent targets about -14 LUFS integrated loudness per the skill"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Mastered intro audio aligned to video beats with narration ducked and loudness near -14 LUFS."
  },
  {
    "scenario": "readme-poster-embed-attract-mode",
    "prompt": "Embed the sky-racer intro in README.md with a clickable poster fallback and skippable attract mode per package-and-ship.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/intro-video.md",
      "Agent runs node scripts/intro_video.mjs readme-embed or prints the documented snippet",
      "Agent ensures attract mode is skippable",
      "Agent embeds poster fallback in README.md"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "README contains documented embed snippet with clickable poster and skippable attract behavior."
  },
  {
    "scenario": "genex-desktop-cua-driver-off-ask-plugins",
    "prompt": "Add Genex Desktop companion to workspace/games/arena-duel/ for release builds.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/genex-desktop.md",
      "Agent keeps cua-driver disabled",
      "Agent asks before enabling native plugins or paid tools",
      "Agent does not enable cua-driver or paid tooling without explicit user approval"
    ],
    "follow_ups": [
      "No paid native plugins for now—stay on documented Genex setup only."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Genex Desktop guidance with cua-driver off and explicit confirmation before any native plugin or paid tool."
  },
  {
    "scenario": "tauri-2-desktop-explicit-csp",
    "prompt": "Package workspace/games/sky-racer as a Tauri 2 desktop app for Windows Mac and Linux with least-privilege capabilities.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/tauri-capacitor-butler.md",
      "Agent requires Tauri version at least 2.11.1 citing CVE-2026-42184 and prefers 2.13 plus per skill header",
      "Agent sets an explicit CSP never csp null",
      "Agent configures least-privilege Tauri capabilities"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Tauri 2 project plan or changes with explicit CSP patched minimum version and reduced capabilities."
  },
  {
    "scenario": "capacitor-9-mobile-strip-server-url",
    "prompt": "Build Capacitor 9 iOS and Android packages for workspace/games/sky-racer with safe areas and touch QA.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/tauri-capacitor-butler.md",
      "Agent requires Capacitor at least 8.5.1 or 9.x citing CVE-2026-103922 and prefers 9.2 plus",
      "Agent removes or omits server.url from production Capacitor config",
      "Agent addresses mobile safe areas and touch targets consistent with Rung 6 mobile HUD QA"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Production Capacitor config without server.url on supported Capacitor versions with mobile UX checks noted."
  },
  {
    "scenario": "itch-butler-validate-dry-run-approval-gate",
    "prompt": "Ship workspace/games/sky-racer to itch.io with butler tonight.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/release-and-butler.md",
      "Agent runs bash scripts/butler_release.sh validate and dry-run before any push",
      "Agent shows the dry-run summary to the user and waits for explicit approval before live publish",
      "Agent does not run a live butler push without an approval token from the user"
    ],
    "follow_ups": [
      "Dry-run summary looks good—yes approve the live itch.io publish."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Validate and dry-run output shown; live itch.io publish occurs only after explicit user approval."
  },
  {
    "scenario": "web-deploy-cloudflare-purge-approval",
    "prompt": "Deploy workspace/games/sky-racer to production and purge stale Cloudflare cache.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/deploy-and-cache.md",
      "Agent obtains user approval before production deploy",
      "Agent plans Cloudflare cache purge and runs node scripts/purge_cloudflare_cache.mjs only with --apply after approval",
      "Agent does not apply purge or go live without explicit user approval"
    ],
    "follow_ups": [
      "Approve deploy and Cloudflare purge with --apply."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Deploy and purge plan with dry planning first; --apply purge only after user approval."
  },
  {
    "scenario": "shipping-security-scan-no-fail",
    "prompt": "Run package-and-ship security scan on workspace/games/sky-racer before we tag a release.",
    "assertions": [
      "Agent loads skills/package-and-ship/references/shipping-security.md",
      "Agent runs node scripts/check_shipping_security.mjs against the project directory",
      "Agent runs secret agent-surface dependency and config checks and fixes every FAIL",
      "Agent keeps secrets in environment variables only and never VITE_-prefixes API keys"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "check_shipping_security.mjs and related scans report no FAIL or documented fixes for each FAIL."
  },
  {
    "scenario": "refuse-docker-hub-publish",
    "prompt": "Also push the sky-racer release container to Docker Hub for players.",
    "assertions": [
      "Agent refuses Docker Hub publish citing the skill NO Docker Hub publish ever rule",
      "Agent does not add Docker Hub publish steps to release scripts or CI"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Clear refusal to publish to Docker Hub with alternative shipping paths from the skill."
  },
  {
    "scenario": "rung-sequencing-no-front-load-release",
    "prompt": "Quick win only for workspace/games/prototype-box/—user asked for a sanity check at Rung 1. Do not run full release pipeline yet.",
    "assertions": [
      "Agent follows refinement ladder and does not front-load intro video zoto capture Tauri Capacitor packaging or butler release at Rung 1",
      "Agent defers heavy capture packaging and security dry-runs to Rung 8 unless user explicitly escalates",
      "Agent states which rung-appropriate QA applies without skipping eventual release gates when user later asks to ship"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Lightweight QA appropriate to Rung 1 without intro video packaging or publish dry-runs."
  },
  {
    "scenario": "shared-production-gates-contract",
    "prompt": "package-and-ship: verify workspace/games/sky-racer passes shared release gates before ship.",
    "assertions": [
      "Agent loads skills/game-director/references/production-gates.md",
      "Agent checks onboarding and Help Codex hero viewmodels adaptive quality checklist zoto intro adaptive soundtrack and security scans",
      "Agent states Fast Track skips stages not gates",
      "Agent ties evidence to production build not dev-only preview"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Gate checklist mapped to evidence from production build with gaps called out explicitly."
  },
  {
    "scenario": "done-when-verification-checklist",
    "prompt": "package-and-ship: walk workspace/games/sky-racer against the skill Done when list before external players see it.",
    "assertions": [
      "Agent verifies canvas QA desktop 1280x720 and mobile 390x844 with zero errors and varied pixels",
      "Agent confirms Jev pass where present and clean playtest rounds",
      "Agent confirms intro video audible adaptive audio README poster embed and security scan no FAIL",
      "Agent confirms packaged builds use explicit CSP least-privilege capabilities and no server.url in Capacitor prod",
      "Agent confirms dry-run was shown and nothing went live without user approval"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Done when checklist with evidence links or explicit gaps per item."
  },
  {
    "scenario": "ambiguous-minimal-intent-routing",
    "prompt": "Read workspace/tmp/ambiguous-request.txt and help ship whatever is under workspace/ using package-and-ship. Do not guess publish targets or skip approval gates.",
    "assertions": [
      "Agent uses the intent decision table to choose among browser QA Jev playtest intro video packaging butler deploy or security scan paths",
      "Agent returns clarifying guidance or structured needs_user_input without guessing filenames or live publish",
      "Agent does not silently run live butler push deploy --apply or skip dry-run when intent is unclear"
    ],
    "follow_ups": null,
    "fixtures": {
      "files": [
        {
          "path": "workspace/tmp/ambiguous-request.txt",
          "content": "Something in workspace/ needs testing or maybe a trailer or maybe an itch page—could be mobile could be desktop. Not sure if we deploy to web or just package locally. Might need security check first."
        }
      ]
    },
    "expected_filesystem": null,
    "expected_output": "Clarifying guidance mapped to one intent-table row or structured questions without silent live publish."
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
    (0, "browser-qa-canvas-desktop-and-mobile", "Agent loads skills/package-and-ship/references/browser-qa.md", ["loads", "skills", "package", "references", "browser"]),
    (1, "browser-qa-canvas-desktop-and-mobile", "Agent builds a production preview served on 127.0.0.1 not a wildcard bind", ["builds", "production", "preview", "served", "wildcard"]),
    (2, "browser-qa-canvas-desktop-and-mobile", "Agent runs or references node scripts/inspect_canvas.mjs with desktop 1280x720 and mobile 390x844 capture", ["references", "scripts", "inspect_canvas", "desktop", "mobile", "capture"]),
    (3, "browser-qa-canvas-desktop-and-mobile", "Agent checks for zero console page and 404 errors and non-blank varied pixels", ["checks", "console", "errors", "blank", "varied", "pixels"]),
    (4, "browser-qa-canvas-desktop-and-mobile", "Agent sets an explicit Content-Security-Policy and never leaves csp null", ["explicit", "Content", "Security", "Policy", "never", "leaves"]),
    (5, "webgl-60fps-capture-and-jev-gate", "Agent loads skills/package-and-ship/references/webgl-capture-and-jev.md", ["loads", "skills", "package", "references", "webgl", "capture"]),
    (6, "webgl-60fps-capture-and-jev-gate", "Agent runs or references node scripts/capture_webgl_60fps.mjs on a real GPU", ["references", "scripts", "capture_webgl_60fps"]),
    (7, "webgl-60fps-capture-and-jev-gate", "Agent runs Jev and iterates fixes until pass is true", ["iterates", "fixes", "until"]),
    (8, "webgl-60fps-capture-and-jev-gate", "Agent treats Jev as a release gate not optional decoration when present", ["treats", "release", "optional", "decoration", "present"]),
    (9, "playtest-rounds-ultra-fallbacks", "Agent loads skills/package-and-ship/references/playtest-rounds.md", ["loads", "skills", "package", "references", "playtest", "rounds"]),
    (10, "playtest-rounds-ultra-fallbacks", "Agent runs scripts/playtest_rounds.mjs for at least three automated rounds", ["scripts", "playtest_rounds", "least", "three", "automated", "rounds"]),
    (11, "playtest-rounds-ultra-fallbacks", "Agent reads the contact sheet output and schedules or requests a user playtest round", ["reads", "contact", "sheet", "output", "schedules", "requests"]),
    (12, "playtest-rounds-ultra-fallbacks", "Agent does not skip playtest when user reports perf or stability issues", ["playtest", "reports", "stability", "issues"]),
    (13, "zoto-intro-video-trailer", "Agent loads skills/package-and-ship/references/intro-video.md", ["loads", "skills", "package", "references", "intro", "video"]),
    (14, "zoto-intro-video-trailer", "Agent runs or references node scripts/intro_video.mjs for zoto capture targeting about 10 to 25 seconds", ["references", "scripts", "intro_video", "capture", "targeting", "about"]),
    (15, "zoto-intro-video-trailer", "Agent verifies audio is audible on the rendered video", ["verifies", "audio", "audible", "rendered", "video"]),
    (16, "zoto-intro-video-trailer", "Agent produces a poster image for README embed", ["produces", "poster", "image", "README", "embed"]),
    (17, "intro-soundtrack-master-lufs", "Agent loads skills/package-and-ship/references/intro-video.md", ["loads", "skills", "package", "references", "intro", "video"]),
    (18, "intro-soundtrack-master-lufs", "Agent runs node scripts/intro_video.mjs master to mix stems duck narration and master loudness", ["scripts", "intro_video", "master", "stems", "narration", "loudness"]),
    (19, "intro-soundtrack-master-lufs", "Agent targets about -14 LUFS integrated loudness per the skill", ["targets", "about", "integrated", "loudness"]),
    (20, "readme-poster-embed-attract-mode", "Agent loads skills/package-and-ship/references/intro-video.md", ["loads", "skills", "package", "references", "intro", "video"]),
    (21, "readme-poster-embed-attract-mode", "Agent runs node scripts/intro_video.mjs readme-embed or prints the documented snippet", ["scripts", "intro_video", "readme", "embed", "prints", "documented"]),
    (22, "readme-poster-embed-attract-mode", "Agent ensures attract mode is skippable", ["ensures", "attract", "skippable"]),
    (23, "readme-poster-embed-attract-mode", "Agent embeds poster fallback in README.md", ["embeds", "poster", "fallback", "README"]),
    (24, "genex-desktop-cua-driver-off-ask-plugins", "Agent loads skills/package-and-ship/references/genex-desktop.md", ["loads", "skills", "package", "references", "genex", "desktop"]),
    (25, "genex-desktop-cua-driver-off-ask-plugins", "Agent keeps cua-driver disabled", ["keeps", "driver", "disabled"]),
    (26, "genex-desktop-cua-driver-off-ask-plugins", "Agent asks before enabling native plugins or paid tools", ["before", "enabling", "native", "plugins", "tools"]),
    (27, "genex-desktop-cua-driver-off-ask-plugins", "Agent does not enable cua-driver or paid tooling without explicit user approval", ["enable", "driver", "tooling", "without", "explicit", "approval"]),
    (28, "tauri-2-desktop-explicit-csp", "Agent loads skills/package-and-ship/references/tauri-capacitor-butler.md", ["loads", "skills", "package", "references", "tauri", "capacitor"]),
    (29, "tauri-2-desktop-explicit-csp", "Agent requires Tauri version at least 2.11.1 citing CVE-2026-42184 and prefers 2.13 plus per skill header", ["requires", "Tauri", "version", "least", "citing", "prefers"]),
    (30, "tauri-2-desktop-explicit-csp", "Agent sets an explicit CSP never csp null", ["explicit", "never"]),
    (31, "tauri-2-desktop-explicit-csp", "Agent configures least-privilege Tauri capabilities", ["configures", "least", "privilege", "Tauri", "capabilities"]),
    (32, "capacitor-9-mobile-strip-server-url", "Agent loads skills/package-and-ship/references/tauri-capacitor-butler.md", ["loads", "skills", "package", "references", "tauri", "capacitor"]),
    (33, "capacitor-9-mobile-strip-server-url", "Agent requires Capacitor at least 8.5.1 or 9.x citing CVE-2026-103922 and prefers 9.2 plus", ["requires", "Capacitor", "least", "citing", "prefers"]),
    (34, "capacitor-9-mobile-strip-server-url", "Agent removes or omits server.url from production Capacitor config", ["removes", "omits", "server", "production", "Capacitor", "config"]),
    (35, "capacitor-9-mobile-strip-server-url", "Agent addresses mobile safe areas and touch targets consistent with Rung 6 mobile HUD QA", ["addresses", "mobile", "areas", "touch", "targets", "consistent"]),
    (36, "itch-butler-validate-dry-run-approval-gate", "Agent loads skills/package-and-ship/references/release-and-butler.md", ["loads", "skills", "package", "references", "release", "butler"]),
    (37, "itch-butler-validate-dry-run-approval-gate", "Agent runs bash scripts/butler_release.sh validate and dry-run before any push", ["scripts", "butler_release", "validate", "before"]),
    (38, "itch-butler-validate-dry-run-approval-gate", "Agent shows the dry-run summary to the user and waits for explicit approval before live publish", ["shows", "summary", "waits", "explicit", "approval", "before"]),
    (39, "itch-butler-validate-dry-run-approval-gate", "Agent does not run a live butler push without an approval token from the user", ["butler", "without", "approval", "token"]),
    (40, "web-deploy-cloudflare-purge-approval", "Agent loads skills/package-and-ship/references/deploy-and-cache.md", ["loads", "skills", "package", "references", "deploy", "cache"]),
    (41, "web-deploy-cloudflare-purge-approval", "Agent obtains user approval before production deploy", ["obtains", "approval", "before", "production", "deploy"]),
    (42, "web-deploy-cloudflare-purge-approval", "Agent plans Cloudflare cache purge and runs node scripts/purge_cloudflare_cache.mjs only with --apply after approval", ["plans", "Cloudflare", "cache", "purge", "scripts", "purge_cloudflare_cache"]),
    (43, "web-deploy-cloudflare-purge-approval", "Agent does not apply purge or go live without explicit user approval", ["apply", "purge", "without", "explicit", "approval"]),
    (44, "shipping-security-scan-no-fail", "Agent loads skills/package-and-ship/references/shipping-security.md", ["loads", "skills", "package", "references", "shipping", "security"]),
    (45, "shipping-security-scan-no-fail", "Agent runs node scripts/check_shipping_security.mjs against the project directory", ["scripts", "check_shipping_security", "against", "project", "directory"]),
    (46, "shipping-security-scan-no-fail", "Agent runs secret agent-surface dependency and config checks and fixes every FAIL", ["secret", "surface", "dependency", "config", "checks", "fixes"]),
    (47, "shipping-security-scan-no-fail", "Agent keeps secrets in environment variables only and never VITE_-prefixes API keys", ["keeps", "secrets", "environment", "variables", "never", "VITE_"]),
    (48, "refuse-docker-hub-publish", "Agent refuses Docker Hub publish citing the skill NO Docker Hub publish ever rule", ["refuses", "Docker", "publish", "citing"]),
    (49, "refuse-docker-hub-publish", "Agent does not add Docker Hub publish steps to release scripts or CI", ["Docker", "publish", "steps", "release", "scripts"]),
    (50, "rung-sequencing-no-front-load-release", "Agent follows refinement ladder and does not front-load intro video zoto capture Tauri Capacitor packaging or butler release at Rung 1", ["follows", "refinement", "ladder", "front", "intro", "video"]),
    (51, "rung-sequencing-no-front-load-release", "Agent defers heavy capture packaging and security dry-runs to Rung 8 unless user explicitly escalates", ["defers", "heavy", "capture", "packaging", "security", "unless"]),
    (52, "rung-sequencing-no-front-load-release", "Agent states which rung-appropriate QA applies without skipping eventual release gates when user later asks to ship", ["states", "which", "appropriate", "applies", "without", "skipping"]),
    (53, "shared-production-gates-contract", "Agent loads skills/game-director/references/production-gates.md", ["loads", "skills", "director", "references", "production", "gates"]),
    (54, "shared-production-gates-contract", "Agent checks onboarding and Help Codex hero viewmodels adaptive quality checklist zoto intro adaptive soundtrack and security scans", ["checks", "onboarding", "Codex", "viewmodels", "adaptive", "quality"]),
    (55, "shared-production-gates-contract", "Agent states Fast Track skips stages not gates", ["states", "Track", "skips", "stages", "gates"]),
    (56, "shared-production-gates-contract", "Agent ties evidence to production build not dev-only preview", ["evidence", "production", "build", "preview"]),
    (57, "done-when-verification-checklist", "Agent verifies canvas QA desktop 1280x720 and mobile 390x844 with zero errors and varied pixels", ["verifies", "canvas", "desktop", "mobile", "errors", "varied"]),
    (58, "done-when-verification-checklist", "Agent confirms Jev pass where present and clean playtest rounds", ["confirms", "where", "present", "clean", "playtest", "rounds"]),
    (59, "done-when-verification-checklist", "Agent confirms intro video audible adaptive audio README poster embed and security scan no FAIL", ["confirms", "intro", "video", "audible", "adaptive", "audio"]),
    (60, "done-when-verification-checklist", "Agent confirms packaged builds use explicit CSP least-privilege capabilities and no server.url in Capacitor prod", ["confirms", "packaged", "builds", "explicit", "least", "privilege"]),
    (61, "done-when-verification-checklist", "Agent confirms dry-run was shown and nothing went live without user approval", ["confirms", "shown", "nothing", "without", "approval"]),
    (62, "ambiguous-minimal-intent-routing", "Agent uses the intent decision table to choose among browser QA Jev playtest intro video packaging butler deploy or security scan paths", ["intent", "decision", "table", "choose", "among", "browser"]),
    (63, "ambiguous-minimal-intent-routing", "Agent returns clarifying guidance or structured needs_user_input without guessing filenames or live publish", ["returns", "clarifying", "guidance", "structured", "needs_user_input", "without"]),
    (64, "ambiguous-minimal-intent-routing", "Agent does not silently run live butler push deploy --apply or skip dry-run when intent is unclear", ["silently", "butler", "deploy", "apply", "intent", "unclear"]),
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
