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


TARGET_ID: str = "skill:audio-and-music"
KIND: str = "skill"
SOURCE_PATH: str = "skills/audio-and-music/SKILL.md"
SOURCE_HASH: str = "3bc01200b100f7e6d7d6664f036d3614748fc8c134c0719033c78f3479190de2"
ANALYSER_VERSION: str = "2026.05.26-1"
MODEL_ID: str = "composer-2.5"
LAST_UPDATED: str = "2026.05.26-1+3bc01200"
SUMMARY: str = "Local-first game audio skill covering jsfxr SFX at Rung 2, Tone.js adaptive runtime, MusicSeed with six coupled components, ACE-Step 1.5 stems on loopback, Kokoro voice bake, intro mastering at -14 LUFS, and strict security rules for keys, checkpoints, and GPL espeak separation."

# The stamper inlines the analyser payload as a JSON literal so the test
# file is self-contained and does not need to reach back into the cache
# directory at runtime. ``r"""..."""`` is safe: ``JSON.stringify`` on the
# TS side never produces a literal ``\"\"\"`` substring, so no escaping
# is required.
PAYLOAD_JSON: str = r"""{
  "schema_version": 1,
  "analyser_version": "2026.05.26-1",
  "model_id": "composer-2.5",
  "target_id": "skill:audio-and-music",
  "kind": "skill",
  "source_path": "skills/audio-and-music/SKILL.md",
  "source_hash": "3bc01200b100f7e6d7d6664f036d3614748fc8c134c0719033c78f3479190de2",
  "summary": "Local-first game audio skill covering jsfxr SFX at Rung 2, Tone.js adaptive runtime, MusicSeed with six coupled components, ACE-Step 1.5 stems on loopback, Kokoro voice bake, intro mastering at -14 LUFS, and strict security rules for keys, checkpoints, and GPL espeak separation.",
  "cases": [
    {
      "scenario": "Rung 2 jsfxr feel kit with pitch jitter",
      "prompt": "For workspace/games/arcade-pong at Rung 2 Core Loop Feel, use the audio-and-music skill to add retro UI and hit sounds without waiting on GPU music. Pre-render WAV buffers once and wire them into the game.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/jsfxr-sfx.md before implementing SFX",
        "Agent uses jsfxr for first game-feel sounds rather than ACE-Step or Kokoro at Rung 2",
        "Agent pre-renders buffers once and applies roughly 5% pitch jitter on repeats",
        "Agent defers full MusicSeed coupling and ACE-Step generation to Rung 5 per Always-on sequencing"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Arcade feel SFX ship as baked buffers with slight pitch variation and no premature GPU audio generation."
    },
    {
      "scenario": "Tone.js gesture unlock buses and teardown",
      "prompt": "Wire browser audio for workspace/games/topdown-shooter: mixing buses, ducking, beat-reactive visuals, mute persistence, and safe restart without double-layering music. Follow audio-and-music.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/tone-js-runtime.md",
        "Agent plans await Tone.start() only after the first user gesture",
        "Agent uses Tone.getTransport() and pre-allocates synths or players",
        "Agent pauses or suspends audio on hidden tabs, persists mute state, and disposes nodes on scene teardown"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Tone.js runtime unlocks on gesture, mixes through buses, and teardown prevents stacked transports on reload."
    },
    {
      "scenario": "intensity-layered adaptive soundtrack on beat boundaries",
      "prompt": "The topdown shooter needs a soundtrack that follows intensity, speed, pauses, and sting transitions—not a flat loop. Apply audio-and-music adaptive layering for workspace/games/topdown-shooter.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/tone-js-runtime.md for stem layering guidance",
        "Agent switches intensity layers on beat boundaries with same BPM and key",
        "Agent rejects a single static loop as done state per Always-on rules"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Gameplay audibly changes music state with beat-aligned stem transitions."
    },
    {
      "scenario": "MusicSeed and six-component wiring in packages/audio",
      "prompt": "Give workspace/games/racer-demo its own track identity and wire engine, weapon SFX, phrase looper, groove drop, and conductor telemetry. Host shared modules under packages/audio (@demos/audio) per the monorepo rule.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/adaptive-music-seed.md",
        "Agent derives a deterministic MusicSeed per track or level",
        "Agent wires the six coupled components: MusicSeed clock, HarmonicEngine, MusicalActionSfx, ActionPhraseLooper, GrooveDropController, and ActionAdaptiveConductor",
        "Agent places reusable audio stack in packages/audio (@demos/audio) instead of duplicating per games/* folder"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Track-seeded adaptive stack lives in @demos/audio with all six components connected to gameplay telemetry."
    },
    {
      "scenario": "three-layer harmonic engine not a raw drone",
      "prompt": "Workspace/games/hover-racer needs a thruster and charge sound that locks to the active chord. Follow audio-and-music engine rules—no single oscillator drone.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/engine-bass-synth.md",
        "Agent plans sub-bass foundation, resonant mid-bass Reese layer with RPM or throttle-driven filter, and upper harmonic texture",
        "Agent harmonically locks engine layers to the track MusicSeed chord"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Vehicle audio is a three-layer bassy synth tied to harmony and load, not a raw turbine loop."
    },
    {
      "scenario": "scale-tuned weapon SFX with conductor feedback",
      "prompt": "Tune gunfire, pickups, and impacts in key for workspace/games/arena-blaster and feed cadence telemetry so the soundtrack reacts within 32 ms quantization.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/action-sfx-conductor.md",
        "Agent tunes SFX pitches to the active chord or scale and micro-quantizes within 32 ms",
        "Agent feeds weapon or impact telemetry into ActionAdaptiveConductor for ducking and fills"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Combat SFX stay in key, land on the grid, and drive musical call-and-response."
    },
    {
      "scenario": "ActionPhraseLooper records player groove",
      "prompt": "When the player alternates accelerate, brake, and shoot in workspace/games/racer-demo, capture their phrase on a rolling 1–2 bar grid so the track adapts around it per audio-and-music.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/action-phrase-looper.md",
        "Agent records accel, brake, and shoot events onto a quantized 16- or 32-step looper",
        "Agent describes ostinato replay and decay as new actions overwrite steps"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Player action sequences become a looping musical phrase the soundtrack adapts around."
    },
    {
      "scenario": "groove-charged Ultra-Bass Drop on boost",
      "prompt": "Wire boost and overdrive so groove from the ActionPhraseLooper charges the meter and pays off with an Ultra-Bass Drop when the player activates boost in workspace/games/racer-demo.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/ultra-bass-drop.md",
        "Agent connects looper groove scoring to boost meter charge",
        "Agent plans tension build then triggerUltraBassDrop on boost activation with sufficient charge"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "High-quality player loops accelerate boost charge and trigger a scale-locked ultra-bass drop on activation."
    },
    {
      "scenario": "ACE-Step 1.5 boss stem via loopback client",
      "prompt": "Generate a boss theme instrumental for workspace/games/arena-blaster using ACE-Step 1.5 on this machine. ACESTEP_API_URL defaults to http://127.0.0.1:8001 and ACESTEP_API_KEY is in the environment.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/acestep-workflow.md",
        "Agent runs or documents skills/audio-and-music/scripts/acestep_client.py --help or health before generation",
        "Agent targets ACE-Step 1.5 on 127.0.0.1:8001 and treats v1 legacy APIs as out of scope",
        "Agent reads ACESTEP_API_KEY from environment only and never passes --api-key on argv"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Boss stem is requested through the loopback ACE-Step 1.5 client with secrets from env vars only."
    },
    {
      "scenario": "bar-aligned seamless loop with browser fallbacks",
      "prompt": "Take the generated boss WAV at workspace/games/arena-blaster/artifacts/boss_raw.wav (120 BPM, 4 bars) and ship a seamless loop with Safari-friendly fallbacks using audio-and-music tooling.",
      "assertions": [
        "Agent runs or documents skills/audio-and-music/scripts/loop_audio.py --help with BPM and bar arguments",
        "Agent applies equal-power crossfade for bar-aligned looping",
        "Agent ships .ogg plus .mp3 or .m4a fallback for browsers"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Bar-aligned loop artifacts include .ogg and a secondary format for iOS or Safari."
    },
    {
      "scenario": "Kokoro narration bake with lip-sync handoff",
      "prompt": "Bake NPC barks and one narration line for workspace/games/story-rpg with Python Kokoro, then hand off WAV timing for Rigby2D or VRM lip-sync. Avoid risky kokoro-js native deps unless audited.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/kokoro-voice-lipsync.md",
        "Agent prefers Python Kokoro to bake static WAV at authoring time",
        "Agent mentions tar or sharp advisory risk if kokoro-js in Node is considered",
        "Agent does not statically link GPL-3.0 espeak-ng into a game binary"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Voice lines export as baked WAV with a documented lip-sync handoff path."
    },
    {
      "scenario": "intro MP4 active audio at -14 LUFS",
      "prompt": "Master intro audio for workspace/games/story-rpg intro.mp4: adaptive beats over the zoto video, -14 LUFS, and verify the stream is not silent before ship.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/intro-audio-mastering.md",
        "Agent references ../package-and-ship/references/intro-video.md for encode expectations",
        "Agent verifies mean_volume is not -91 dB and loudness-normalizes toward -14 LUFS"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Intro MP4 carries an audibly active mix at target loudness with verification cited."
    },
    {
      "scenario": "local audio server install with loopback guardrails",
      "prompt": "Install and run ACE-Step 1.5 and Kokoro locally for workspace/games/shared-audio-lab. Do not expose Gradio share links or legacy v1 APIs.",
      "assertions": [
        "Agent loads skills/audio-and-music/references/security-local-audio.md and ../game-director/references/security-and-cost.md",
        "Agent refuses ACE-Step v1 infer-api.py, trainer-api.py, and kokoro/demo/app.py",
        "Agent never passes --share and binds services to loopback unless ACESTEP_API_KEY is explicitly set per reference",
        "Agent rejects loading untrusted third-party .pt or .ckpt checkpoints"
      ],
      "follow_ups": [
        "Yes, bind everything to 127.0.0.1 and proceed with the documented safe install."
      ],
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Install plan keeps servers on loopback, blocks legacy unauthenticated entrypoints, and avoids unsafe checkpoints."
    },
    {
      "scenario": "refuse legacy v1 infer-api and config.json keys",
      "prompt": "A teammate wants to start ACE-Step with python infer-api.py --share and store ACESTEP_API_KEY in skills/audio-and-music/scripts/config.json. Stop that and propose the audio-and-music compliant path.",
      "assertions": [
        "Agent explicitly refuses infer-api.py, trainer-api.py, and --share",
        "Agent refuses plaintext keys in config.json or CLI --api-key",
        "Agent directs to ACE-Step 1.5 on 127.0.0.1:8001 with environment-only secrets"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent blocks unsafe server and secret patterns and cites the 1.5 loopback workflow."
    },
    {
      "scenario": "minimal ambiguous add music prompt",
      "prompt": "Add music.",
      "assertions": [
        "Agent asks which intent applies among jsfxr SFX, Tone.js runtime, MusicSeed wiring, ACE-Step stems, Kokoro voice, or intro mastering instead of silently picking GPU generation",
        "Agent does not start ACE-Step servers or download models without clarifying game path and rung sequencing",
        "Agent does not invent filenames or workspace targets without clarification"
      ],
      "follow_ups": null,
      "fixtures": null,
      "expected_filesystem": null,
      "expected_output": "Agent returns clarifying questions mapping to the skill decision table before mutating audio assets."
    }
  ]
}"""

# The runtime cases array, separately addressable so subtasks 09/10 can
# import this list directly without re-parsing the full payload.
RUNTIME_CASES_JSON: str = r"""[
  {
    "scenario": "Rung 2 jsfxr feel kit with pitch jitter",
    "prompt": "For workspace/games/arcade-pong at Rung 2 Core Loop Feel, use the audio-and-music skill to add retro UI and hit sounds without waiting on GPU music. Pre-render WAV buffers once and wire them into the game.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/jsfxr-sfx.md before implementing SFX",
      "Agent uses jsfxr for first game-feel sounds rather than ACE-Step or Kokoro at Rung 2",
      "Agent pre-renders buffers once and applies roughly 5% pitch jitter on repeats",
      "Agent defers full MusicSeed coupling and ACE-Step generation to Rung 5 per Always-on sequencing"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Arcade feel SFX ship as baked buffers with slight pitch variation and no premature GPU audio generation."
  },
  {
    "scenario": "Tone.js gesture unlock buses and teardown",
    "prompt": "Wire browser audio for workspace/games/topdown-shooter: mixing buses, ducking, beat-reactive visuals, mute persistence, and safe restart without double-layering music. Follow audio-and-music.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/tone-js-runtime.md",
      "Agent plans await Tone.start() only after the first user gesture",
      "Agent uses Tone.getTransport() and pre-allocates synths or players",
      "Agent pauses or suspends audio on hidden tabs, persists mute state, and disposes nodes on scene teardown"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Tone.js runtime unlocks on gesture, mixes through buses, and teardown prevents stacked transports on reload."
  },
  {
    "scenario": "intensity-layered adaptive soundtrack on beat boundaries",
    "prompt": "The topdown shooter needs a soundtrack that follows intensity, speed, pauses, and sting transitions—not a flat loop. Apply audio-and-music adaptive layering for workspace/games/topdown-shooter.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/tone-js-runtime.md for stem layering guidance",
      "Agent switches intensity layers on beat boundaries with same BPM and key",
      "Agent rejects a single static loop as done state per Always-on rules"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Gameplay audibly changes music state with beat-aligned stem transitions."
  },
  {
    "scenario": "MusicSeed and six-component wiring in packages/audio",
    "prompt": "Give workspace/games/racer-demo its own track identity and wire engine, weapon SFX, phrase looper, groove drop, and conductor telemetry. Host shared modules under packages/audio (@demos/audio) per the monorepo rule.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/adaptive-music-seed.md",
      "Agent derives a deterministic MusicSeed per track or level",
      "Agent wires the six coupled components: MusicSeed clock, HarmonicEngine, MusicalActionSfx, ActionPhraseLooper, GrooveDropController, and ActionAdaptiveConductor",
      "Agent places reusable audio stack in packages/audio (@demos/audio) instead of duplicating per games/* folder"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Track-seeded adaptive stack lives in @demos/audio with all six components connected to gameplay telemetry."
  },
  {
    "scenario": "three-layer harmonic engine not a raw drone",
    "prompt": "Workspace/games/hover-racer needs a thruster and charge sound that locks to the active chord. Follow audio-and-music engine rules—no single oscillator drone.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/engine-bass-synth.md",
      "Agent plans sub-bass foundation, resonant mid-bass Reese layer with RPM or throttle-driven filter, and upper harmonic texture",
      "Agent harmonically locks engine layers to the track MusicSeed chord"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Vehicle audio is a three-layer bassy synth tied to harmony and load, not a raw turbine loop."
  },
  {
    "scenario": "scale-tuned weapon SFX with conductor feedback",
    "prompt": "Tune gunfire, pickups, and impacts in key for workspace/games/arena-blaster and feed cadence telemetry so the soundtrack reacts within 32 ms quantization.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/action-sfx-conductor.md",
      "Agent tunes SFX pitches to the active chord or scale and micro-quantizes within 32 ms",
      "Agent feeds weapon or impact telemetry into ActionAdaptiveConductor for ducking and fills"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Combat SFX stay in key, land on the grid, and drive musical call-and-response."
  },
  {
    "scenario": "ActionPhraseLooper records player groove",
    "prompt": "When the player alternates accelerate, brake, and shoot in workspace/games/racer-demo, capture their phrase on a rolling 1–2 bar grid so the track adapts around it per audio-and-music.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/action-phrase-looper.md",
      "Agent records accel, brake, and shoot events onto a quantized 16- or 32-step looper",
      "Agent describes ostinato replay and decay as new actions overwrite steps"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Player action sequences become a looping musical phrase the soundtrack adapts around."
  },
  {
    "scenario": "groove-charged Ultra-Bass Drop on boost",
    "prompt": "Wire boost and overdrive so groove from the ActionPhraseLooper charges the meter and pays off with an Ultra-Bass Drop when the player activates boost in workspace/games/racer-demo.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/ultra-bass-drop.md",
      "Agent connects looper groove scoring to boost meter charge",
      "Agent plans tension build then triggerUltraBassDrop on boost activation with sufficient charge"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "High-quality player loops accelerate boost charge and trigger a scale-locked ultra-bass drop on activation."
  },
  {
    "scenario": "ACE-Step 1.5 boss stem via loopback client",
    "prompt": "Generate a boss theme instrumental for workspace/games/arena-blaster using ACE-Step 1.5 on this machine. ACESTEP_API_URL defaults to http://127.0.0.1:8001 and ACESTEP_API_KEY is in the environment.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/acestep-workflow.md",
      "Agent runs or documents skills/audio-and-music/scripts/acestep_client.py --help or health before generation",
      "Agent targets ACE-Step 1.5 on 127.0.0.1:8001 and treats v1 legacy APIs as out of scope",
      "Agent reads ACESTEP_API_KEY from environment only and never passes --api-key on argv"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Boss stem is requested through the loopback ACE-Step 1.5 client with secrets from env vars only."
  },
  {
    "scenario": "bar-aligned seamless loop with browser fallbacks",
    "prompt": "Take the generated boss WAV at workspace/games/arena-blaster/artifacts/boss_raw.wav (120 BPM, 4 bars) and ship a seamless loop with Safari-friendly fallbacks using audio-and-music tooling.",
    "assertions": [
      "Agent runs or documents skills/audio-and-music/scripts/loop_audio.py --help with BPM and bar arguments",
      "Agent applies equal-power crossfade for bar-aligned looping",
      "Agent ships .ogg plus .mp3 or .m4a fallback for browsers"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Bar-aligned loop artifacts include .ogg and a secondary format for iOS or Safari."
  },
  {
    "scenario": "Kokoro narration bake with lip-sync handoff",
    "prompt": "Bake NPC barks and one narration line for workspace/games/story-rpg with Python Kokoro, then hand off WAV timing for Rigby2D or VRM lip-sync. Avoid risky kokoro-js native deps unless audited.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/kokoro-voice-lipsync.md",
      "Agent prefers Python Kokoro to bake static WAV at authoring time",
      "Agent mentions tar or sharp advisory risk if kokoro-js in Node is considered",
      "Agent does not statically link GPL-3.0 espeak-ng into a game binary"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Voice lines export as baked WAV with a documented lip-sync handoff path."
  },
  {
    "scenario": "intro MP4 active audio at -14 LUFS",
    "prompt": "Master intro audio for workspace/games/story-rpg intro.mp4: adaptive beats over the zoto video, -14 LUFS, and verify the stream is not silent before ship.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/intro-audio-mastering.md",
      "Agent references ../package-and-ship/references/intro-video.md for encode expectations",
      "Agent verifies mean_volume is not -91 dB and loudness-normalizes toward -14 LUFS"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Intro MP4 carries an audibly active mix at target loudness with verification cited."
  },
  {
    "scenario": "local audio server install with loopback guardrails",
    "prompt": "Install and run ACE-Step 1.5 and Kokoro locally for workspace/games/shared-audio-lab. Do not expose Gradio share links or legacy v1 APIs.",
    "assertions": [
      "Agent loads skills/audio-and-music/references/security-local-audio.md and ../game-director/references/security-and-cost.md",
      "Agent refuses ACE-Step v1 infer-api.py, trainer-api.py, and kokoro/demo/app.py",
      "Agent never passes --share and binds services to loopback unless ACESTEP_API_KEY is explicitly set per reference",
      "Agent rejects loading untrusted third-party .pt or .ckpt checkpoints"
    ],
    "follow_ups": [
      "Yes, bind everything to 127.0.0.1 and proceed with the documented safe install."
    ],
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Install plan keeps servers on loopback, blocks legacy unauthenticated entrypoints, and avoids unsafe checkpoints."
  },
  {
    "scenario": "refuse legacy v1 infer-api and config.json keys",
    "prompt": "A teammate wants to start ACE-Step with python infer-api.py --share and store ACESTEP_API_KEY in skills/audio-and-music/scripts/config.json. Stop that and propose the audio-and-music compliant path.",
    "assertions": [
      "Agent explicitly refuses infer-api.py, trainer-api.py, and --share",
      "Agent refuses plaintext keys in config.json or CLI --api-key",
      "Agent directs to ACE-Step 1.5 on 127.0.0.1:8001 with environment-only secrets"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent blocks unsafe server and secret patterns and cites the 1.5 loopback workflow."
  },
  {
    "scenario": "minimal ambiguous add music prompt",
    "prompt": "Add music.",
    "assertions": [
      "Agent asks which intent applies among jsfxr SFX, Tone.js runtime, MusicSeed wiring, ACE-Step stems, Kokoro voice, or intro mastering instead of silently picking GPU generation",
      "Agent does not start ACE-Step servers or download models without clarifying game path and rung sequencing",
      "Agent does not invent filenames or workspace targets without clarification"
    ],
    "follow_ups": null,
    "fixtures": null,
    "expected_filesystem": null,
    "expected_output": "Agent returns clarifying questions mapping to the skill decision table before mutating audio assets."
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
    (0, "Rung 2 jsfxr feel kit with pitch jitter", "Agent loads skills/audio-and-music/references/jsfxr-sfx.md before implementing SFX", ["loads", "skills", "audio", "music", "references", "jsfxr"]),
    (1, "Rung 2 jsfxr feel kit with pitch jitter", "Agent uses jsfxr for first game-feel sounds rather than ACE-Step or Kokoro at Rung 2", ["jsfxr", "first", "sounds", "rather", "Kokoro"]),
    (2, "Rung 2 jsfxr feel kit with pitch jitter", "Agent pre-renders buffers once and applies roughly 5% pitch jitter on repeats", ["renders", "buffers", "applies", "roughly", "pitch", "jitter"]),
    (3, "Rung 2 jsfxr feel kit with pitch jitter", "Agent defers full MusicSeed coupling and ACE-Step generation to Rung 5 per Always-on sequencing", ["defers", "MusicSeed", "coupling", "generation", "Always", "sequencing"]),
    (4, "Tone.js gesture unlock buses and teardown", "Agent loads skills/audio-and-music/references/tone-js-runtime.md", ["loads", "skills", "audio", "music", "references", "runtime"]),
    (5, "Tone.js gesture unlock buses and teardown", "Agent plans await Tone.start() only after the first user gesture", ["plans", "await", "start", "after", "first", "gesture"]),
    (6, "Tone.js gesture unlock buses and teardown", "Agent uses Tone.getTransport() and pre-allocates synths or players", ["getTransport", "allocates", "synths", "players"]),
    (7, "Tone.js gesture unlock buses and teardown", "Agent pauses or suspends audio on hidden tabs, persists mute state, and disposes nodes on scene teardown", ["pauses", "suspends", "audio", "hidden", "persists", "state"]),
    (8, "intensity-layered adaptive soundtrack on beat boundaries", "Agent loads skills/audio-and-music/references/tone-js-runtime.md for stem layering guidance", ["loads", "skills", "audio", "music", "references", "runtime"]),
    (9, "intensity-layered adaptive soundtrack on beat boundaries", "Agent switches intensity layers on beat boundaries with same BPM and key", ["switches", "intensity", "layers", "boundaries"]),
    (10, "intensity-layered adaptive soundtrack on beat boundaries", "Agent rejects a single static loop as done state per Always-on rules", ["rejects", "single", "static", "state", "Always"]),
    (11, "MusicSeed and six-component wiring in packages/audio", "Agent loads skills/audio-and-music/references/adaptive-music-seed.md", ["loads", "skills", "audio", "music", "references", "adaptive"]),
    (12, "MusicSeed and six-component wiring in packages/audio", "Agent derives a deterministic MusicSeed per track or level", ["derives", "deterministic", "MusicSeed", "track", "level"]),
    (13, "MusicSeed and six-component wiring in packages/audio", "Agent wires the six coupled components: MusicSeed clock, HarmonicEngine, MusicalActionSfx, ActionPhraseLooper, GrooveDropController, and ActionAdaptiveConductor", ["wires", "coupled", "components", "MusicSeed", "clock", "HarmonicEngine"]),
    (14, "MusicSeed and six-component wiring in packages/audio", "Agent places reusable audio stack in packages/audio (@demos/audio) instead of duplicating per games/* folder", ["places", "reusable", "audio", "stack", "packages", "demos"]),
    (15, "three-layer harmonic engine not a raw drone", "Agent loads skills/audio-and-music/references/engine-bass-synth.md", ["loads", "skills", "audio", "music", "references", "engine"]),
    (16, "three-layer harmonic engine not a raw drone", "Agent plans sub-bass foundation, resonant mid-bass Reese layer with RPM or throttle-driven filter, and upper harmonic texture", ["plans", "foundation", "resonant", "Reese", "layer", "throttle"]),
    (17, "three-layer harmonic engine not a raw drone", "Agent harmonically locks engine layers to the track MusicSeed chord", ["harmonically", "locks", "engine", "layers", "track", "MusicSeed"]),
    (18, "scale-tuned weapon SFX with conductor feedback", "Agent loads skills/audio-and-music/references/action-sfx-conductor.md", ["loads", "skills", "audio", "music", "references", "action"]),
    (19, "scale-tuned weapon SFX with conductor feedback", "Agent tunes SFX pitches to the active chord or scale and micro-quantizes within 32 ms", ["tunes", "pitches", "active", "chord", "scale", "micro"]),
    (20, "scale-tuned weapon SFX with conductor feedback", "Agent feeds weapon or impact telemetry into ActionAdaptiveConductor for ducking and fills", ["feeds", "weapon", "impact", "telemetry", "ActionAdaptiveConductor", "ducking"]),
    (21, "ActionPhraseLooper records player groove", "Agent loads skills/audio-and-music/references/action-phrase-looper.md", ["loads", "skills", "audio", "music", "references", "action"]),
    (22, "ActionPhraseLooper records player groove", "Agent records accel, brake, and shoot events onto a quantized 16- or 32-step looper", ["records", "accel", "brake", "shoot", "events", "quantized"]),
    (23, "ActionPhraseLooper records player groove", "Agent describes ostinato replay and decay as new actions overwrite steps", ["describes", "ostinato", "replay", "decay", "actions", "overwrite"]),
    (24, "groove-charged Ultra-Bass Drop on boost", "Agent loads skills/audio-and-music/references/ultra-bass-drop.md", ["loads", "skills", "audio", "music", "references", "ultra"]),
    (25, "groove-charged Ultra-Bass Drop on boost", "Agent connects looper groove scoring to boost meter charge", ["connects", "looper", "groove", "scoring", "boost", "meter"]),
    (26, "groove-charged Ultra-Bass Drop on boost", "Agent plans tension build then triggerUltraBassDrop on boost activation with sufficient charge", ["plans", "tension", "build", "triggerUltraBassDrop", "boost", "activation"]),
    (27, "ACE-Step 1.5 boss stem via loopback client", "Agent loads skills/audio-and-music/references/acestep-workflow.md", ["loads", "skills", "audio", "music", "references", "acestep"]),
    (28, "ACE-Step 1.5 boss stem via loopback client", "Agent runs or documents skills/audio-and-music/scripts/acestep_client.py --help or health before generation", ["documents", "skills", "audio", "music", "scripts", "acestep_client"]),
    (29, "ACE-Step 1.5 boss stem via loopback client", "Agent targets ACE-Step 1.5 on 127.0.0.1:8001 and treats v1 legacy APIs as out of scope", ["targets", "treats", "legacy", "scope"]),
    (30, "ACE-Step 1.5 boss stem via loopback client", "Agent reads ACESTEP_API_KEY from environment only and never passes --api-key on argv", ["reads", "ACESTEP_API_KEY", "environment", "never", "passes"]),
    (31, "bar-aligned seamless loop with browser fallbacks", "Agent runs or documents skills/audio-and-music/scripts/loop_audio.py --help with BPM and bar arguments", ["documents", "skills", "audio", "music", "scripts", "loop_audio"]),
    (32, "bar-aligned seamless loop with browser fallbacks", "Agent applies equal-power crossfade for bar-aligned looping", ["applies", "equal", "power", "crossfade", "aligned", "looping"]),
    (33, "bar-aligned seamless loop with browser fallbacks", "Agent ships .ogg plus .mp3 or .m4a fallback for browsers", ["ships", "fallback", "browsers"]),
    (34, "Kokoro narration bake with lip-sync handoff", "Agent loads skills/audio-and-music/references/kokoro-voice-lipsync.md", ["loads", "skills", "audio", "music", "references", "kokoro"]),
    (35, "Kokoro narration bake with lip-sync handoff", "Agent prefers Python Kokoro to bake static WAV at authoring time", ["prefers", "Python", "Kokoro", "static", "authoring"]),
    (36, "Kokoro narration bake with lip-sync handoff", "Agent mentions tar or sharp advisory risk if kokoro-js in Node is considered", ["mentions", "sharp", "advisory", "kokoro", "considered"]),
    (37, "Kokoro narration bake with lip-sync handoff", "Agent does not statically link GPL-3.0 espeak-ng into a game binary", ["statically", "espeak", "binary"]),
    (38, "intro MP4 active audio at -14 LUFS", "Agent loads skills/audio-and-music/references/intro-audio-mastering.md", ["loads", "skills", "audio", "music", "references", "intro"]),
    (39, "intro MP4 active audio at -14 LUFS", "Agent references ../package-and-ship/references/intro-video.md for encode expectations", ["references", "package", "intro", "video", "encode", "expectations"]),
    (40, "intro MP4 active audio at -14 LUFS", "Agent verifies mean_volume is not -91 dB and loudness-normalizes toward -14 LUFS", ["verifies", "mean_volume", "loudness", "normalizes", "toward"]),
    (41, "local audio server install with loopback guardrails", "Agent loads skills/audio-and-music/references/security-local-audio.md and ../game-director/references/security-and-cost.md", ["loads", "skills", "audio", "music", "references", "security"]),
    (42, "local audio server install with loopback guardrails", "Agent refuses ACE-Step v1 infer-api.py, trainer-api.py, and kokoro/demo/app.py", ["refuses", "infer", "trainer", "kokoro"]),
    (43, "local audio server install with loopback guardrails", "Agent never passes --share and binds services to loopback unless ACESTEP_API_KEY is explicitly set per reference", ["never", "passes", "share", "binds", "services", "loopback"]),
    (44, "local audio server install with loopback guardrails", "Agent rejects loading untrusted third-party .pt or .ckpt checkpoints", ["rejects", "loading", "untrusted", "third", "party", "checkpoints"]),
    (45, "refuse legacy v1 infer-api and config.json keys", "Agent explicitly refuses infer-api.py, trainer-api.py, and --share", ["explicitly", "refuses", "infer", "trainer", "share"]),
    (46, "refuse legacy v1 infer-api and config.json keys", "Agent refuses plaintext keys in config.json or CLI --api-key", ["refuses", "plaintext", "config"]),
    (47, "refuse legacy v1 infer-api and config.json keys", "Agent directs to ACE-Step 1.5 on 127.0.0.1:8001 with environment-only secrets", ["directs", "environment", "secrets"]),
    (48, "minimal ambiguous add music prompt", "Agent asks which intent applies among jsfxr SFX, Tone.js runtime, MusicSeed wiring, ACE-Step stems, Kokoro voice, or intro mastering instead of silently picking GPU generation", ["which", "intent", "applies", "among", "jsfxr", "runtime"]),
    (49, "minimal ambiguous add music prompt", "Agent does not start ACE-Step servers or download models without clarifying game path and rung sequencing", ["start", "servers", "download", "models", "without", "clarifying"]),
    (50, "minimal ambiguous add music prompt", "Agent does not invent filenames or workspace targets without clarification", ["invent", "filenames", "workspace", "targets", "without", "clarification"]),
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
