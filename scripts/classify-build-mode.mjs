#!/usr/bin/env node
/**
 * Complexity classifier and mode-switch logger for Open Game Studio (D20) build modes.
 *
 * Modes:
 *   - Fast Track  (fast-track):  0–4 pts  — single agent, straight to polished playable build
 *   - Staged      (staged):      5–10 pts — quick win first, guided refinement ladder w/ checkpoints
 *   - Full Studio (full-studio): 11–18 pts — multi-agent, parallel art/audio/systems/QA lanes
 *
 * Every mode passes the exact same release gates (Fast Track skips stages, not quality).
 *
 * CLI examples:
 *   node scripts/classify-build-mode.mjs --text "Single-screen one-verb arcade loop in 2D browser"
 *   node scripts/classify-build-mode.mjs --scope 1 --mechanics 1 --assets 2 --audio 1 --multiplayer 0 --campaign 1 --platforms 1 --json
 *   node scripts/classify-build-mode.mjs --switch --from fast-track --to staged --reason "Added crafting and second biome" --json
 *   node scripts/classify-build-mode.mjs --table
 */

import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

export const THRESHOLDS = Object.freeze({
  fastTrackMax: 4,
  stagedMax: 10,
  maxTotal: 18,
});

export const BUILD_MODES = Object.freeze(["fast-track", "staged", "full-studio"]);

export const MODE_RANK = Object.freeze({
  "fast-track": 0,
  staged: 1,
  "full-studio": 2,
});

export const MODE_METADATA = Object.freeze({
  "fast-track": Object.freeze({
    id: "fast-track",
    label: "Fast Track",
    scoreRange: `0–${THRESHOLDS.fastTrackMax}`,
    agents: "Single agent",
    summary:
      "Goes straight from the user's idea to a polished, playable build — skips grey box and early ladder rungs as separate stages while enforcing every release gate.",
    switchCommand: "switch to Fast Track",
  }),
  staged: Object.freeze({
    id: "staged",
    label: "Staged",
    scoreRange: `${THRESHOLDS.fastTrackMax + 1}–${THRESHOLDS.stagedMax}`,
    agents: "Single agent (optional specialist splits after Rung 4)",
    summary:
      "Quick-win vertical slice first, then the guided refinement ladder (Rungs 0–8) with playtest checkpoints and multi-select refinement questions.",
    switchCommand: "switch to Staged",
  }),
  "full-studio": Object.freeze({
    id: "full-studio",
    label: "Full Studio",
    scoreRange: `${THRESHOLDS.stagedMax + 1}–${THRESHOLDS.maxTotal}`,
    agents: "Multi-agent parallel lanes (art, audio, systems, QA)",
    summary:
      "Multi-stage studio pipeline with explicit file ownership, typed event contracts, parallel lanes, and deterministic GPU handoff once approved.",
    switchCommand: "switch to Full Studio",
  }),
});

export const SHARED_RELEASE_GATES = Object.freeze([
  "visual_qa_jev",
  "tests_and_build",
  "ultra_60fps_fallbacks",
  "mobile_touch_support",
  "intro_video_zoto",
  "adaptive_soundtrack",
  "security_scan",
  "mechanic_onboarding_and_help",
  "hero_viewmodel_quality",
]);

export const SCORING_TABLE = Object.freeze([
  Object.freeze({
    id: "scope",
    label: "Scope",
    max: 3,
    levels: Object.freeze([
      { score: 0, label: "Single-screen / jam / tiny loop" },
      { score: 1, label: "Focused multi-level or compact arena" },
      { score: 2, label: "Multiple biomes, zones, or rich progression" },
      { score: 3, label: "Large expansive world or multi-game monorepo" },
    ]),
  }),
  Object.freeze({
    id: "mechanics",
    label: "Mechanic count & novelty",
    max: 3,
    levels: Object.freeze([
      { score: 0, label: "1 core verb, familiar loop" },
      { score: 1, label: "2–4 mechanics or focused novel variant" },
      { score: 2, label: "5–7 interacting mechanics or complete break" },
      { score: 3, label: "8+ interconnected systems, deep simulation, or hostile homage" },
    ]),
  }),
  Object.freeze({
    id: "assets",
    label: "Asset needs (2D/3D, characters, custom models)",
    max: 3,
    levels: Object.freeze([
      { score: 0, label: "Simple 2D shapes, procedural primitives, or minimal kit" },
      { score: 1, label: "Custom 2D sprites/tiles or basic 3D props" },
      { score: 2, label: "3D world with stylized models, PBR, or viewmodels" },
      { score: 3, label: "Custom rigged characters, hero PBR/LoRA/TRELLIS.2 models, or bespoke animation" },
    ]),
  }),
  Object.freeze({
    id: "audio",
    label: "Audio needs",
    max: 2,
    levels: Object.freeze([
      { score: 0, label: "Minimal adaptive synth / jsfxr feedback" },
      { score: 1, label: "Track-seeded adaptive MusicSeed soundtrack + musical SFX" },
      { score: 2, label: "Full 4-pillar stack (Tone.js + ACE-Step + jsfxr + Kokoro voice/lip-sync)" },
    ]),
  }),
  Object.freeze({
    id: "multiplayer",
    label: "Multiplayer",
    max: 3,
    levels: Object.freeze([
      { score: 0, label: "Single-player only" },
      { score: 1, label: "Local pass-and-play or shared-screen" },
      { score: 2, label: "Peer/co-op session or simple lobby" },
      { score: 3, label: "Authoritative online multiplayer (Colyseus / netcode / matchmaking)" },
    ]),
  }),
  Object.freeze({
    id: "campaign",
    label: "Campaign length",
    max: 2,
    levels: Object.freeze([
      { score: 0, label: "Endless, score-attack, or single short session (<10 min)" },
      { score: 1, label: "Short handcrafted campaign or multi-stage run (10–60 min)" },
      { score: 2, label: "Long multi-chapter campaign, quests, saves, or meta-progression (>1 hr)" },
    ]),
  }),
  Object.freeze({
    id: "platforms",
    label: "Platform targets",
    max: 2,
    levels: Object.freeze([
      { score: 0, label: "Browser only (desktop + responsive mobile web)" },
      { score: 1, label: "Browser + one packaged target (Tauri desktop or Capacitor mobile)" },
      { score: 2, label: "Multi-platform (web + desktop + mobile/native engine)" },
    ]),
  }),
]);

const DIMENSION_MAX = Object.fromEntries(SCORING_TABLE.map((d) => [d.id, d.max]));

const MODE_ALIASES = new Map([
  ["fast-track", "fast-track"],
  ["fast track", "fast-track"],
  ["fast_track", "fast-track"],
  ["fasttrack", "fast-track"],
  ["fast", "fast-track"],
  ["staged", "staged"],
  ["stage", "staged"],
  ["ladder", "staged"],
  ["full-studio", "full-studio"],
  ["full studio", "full-studio"],
  ["full_studio", "full-studio"],
  ["fullstudio", "full-studio"],
  ["studio", "full-studio"],
  ["full", "full-studio"],
]);

/**
 * Normalize a build mode identifier or display label to its canonical ID.
 * Throws when unrecognized.
 */
export function normalizeMode(input) {
  if (typeof input !== "string") {
    throw new Error(`Invalid build mode: ${String(input)}. Expected one of: ${BUILD_MODES.join(", ")}`);
  }
  const normalized = MODE_ALIASES.get(input.trim().toLowerCase());
  if (!normalized) {
    throw new Error(`Unknown build mode ${JSON.stringify(input)}. Expected one of: ${BUILD_MODES.join(", ")}`);
  }
  return normalized;
}

function clampScore(dim, value) {
  const max = DIMENSION_MAX[dim];
  const n = Number(value);
  if (!Number.isFinite(n)) return 0;
  return Math.max(0, Math.min(max, Math.round(n)));
}

/**
 * Extract heuristic dimension scores from a plain-text game pitch or brief.
 * Uses only neutral structural/scope signals — never assumes a canned concept.
 */
export function extractSignalsFromText(text = "") {
  const t = String(text).toLowerCase();
  const scores = {
    scope: 0,
    mechanics: 0,
    assets: 0,
    audio: 0,
    multiplayer: 0,
    campaign: 0,
    platforms: 0,
  };
  const reasons = [];

  // Scope
  if (/\b(monorepo|open[- ]world|expansive|massive|mmorpg|multiple games|packages\/)\b/.test(t)) {
    scores.scope = 3;
    reasons.push("expansive/monorepo scope");
  } else if (/\b(multi[- ]?biome|multiple (?:zones|biomes|regions|worlds)|hub world|rich progression)\b/.test(t)) {
    scores.scope = 2;
    reasons.push("multi-biome scope");
  } else if (/\b(multi[- ]?level|several levels|few levels|single[- ]player 3d|compact arena|medium|standard)\b/.test(t)) {
    scores.scope = 1;
    reasons.push("focused multi-level scope");
  } else if (/\b(single[- ]screen|one[- ]screen|tiny|arcade|jam|weekend|spike|micro)\b/.test(t)) {
    scores.scope = 0;
    reasons.push("compact single-loop scope");
  }

  // Mechanics & novelty
  const explicitCount = t.match(/\b(\d+)\s*(?:mechanics|verbs|systems)\b/);
  if (explicitCount) {
    const count = Number(explicitCount[1]);
    if (count >= 8) {
      scores.mechanics = 3;
      reasons.push(`${count} mechanics/systems`);
    } else if (count >= 5) {
      scores.mechanics = 2;
      reasons.push(`${count} mechanics/systems`);
    } else if (count >= 2) {
      scores.mechanics = 1;
      reasons.push(`${count} mechanics/systems`);
    } else {
      scores.mechanics = 0;
      reasons.push("single core mechanic");
    }
  } else if (/\b(many systems|deep simulation|interconnected systems|hostile homage|economy\s+and\s+crafting|tech tree|ai squad|navmesh)\b/.test(t)) {
    scores.mechanics = 3;
    reasons.push("many interconnected systems");
  } else if (/\b(complete break|crafting|inventory|dialogue|branching|physics|destruction|stealth|upgrade tree)\b/.test(t)) {
    scores.mechanics = 2;
    reasons.push("multiple interacting systems");
  } else if (/\b(few mechanics|couple of mechanics|2[-–]4 mechanics|novel variant|unlocks?|environment (?:mg|manag)|weapons?|guns?|tools?)\b/.test(t)) {
    scores.mechanics = 1;
    reasons.push("a few mechanics");
  } else if (/\b(one[- ]verb|single[- ]verb|1[- ]verb|simple arcade)\b/.test(t)) {
    scores.mechanics = 0;
    reasons.push("one-verb loop");
  }

  // Assets (2D/3D, characters, custom models)
  if (/\b(custom (?:rigged )?characters?|rigged characters?|trellis\.?2?|lora|hy-?motion|kimodo|unirig|uhd|aaa|hero (?:pbr|models?|assets?)|sculpted hands|bespoke animation)\b/.test(t)) {
    scores.assets = 3;
    reasons.push("custom characters/hero 3D assets");
  } else if (/\b(3d|three\.?js|viewmodel|first[- ]person|pbr|shader|ez-?tree|water|terrain|mesh2motion|vrm)\b/.test(t)) {
    scores.assets = 2;
    reasons.push("3D assets/world");
  } else if (/\b(custom (?:2d )?sprites?|pixelorama|tiled|tilemap|spritesheet|rigby2d|hand[- ]drawn)\b/.test(t)) {
    scores.assets = 1;
    reasons.push("custom 2D art");
  }

  // Audio
  if (/\b(voice acting|lip[- ]?sync|kokoro|4[- ]pillar|ace[- ]step|narration|full soundtrack|orchestral)\b/.test(t)) {
    scores.audio = 2;
    reasons.push("full 4-pillar/voice audio");
  } else if (/\b(adaptive (?:soundtrack|music)|musicseed|dynamic audio|tone\.?js|stems|actionphraselooper)\b/.test(t)) {
    scores.audio = 1;
    reasons.push("adaptive soundtrack");
  }

  // Multiplayer
  if (/\b(online|colyseus|authoritative|matchmaking|mmo|multiplayer|pvp|ranked|lobby)\b/.test(t)) {
    scores.multiplayer = 3;
    reasons.push("online multiplayer");
  } else if (/\b(co-?op|lan|networked|peer)\b/.test(t)) {
    scores.multiplayer = 2;
    reasons.push("co-op/networked play");
  } else if (/\b(local (?:multiplayer|2p|two[- ]player)|pass[- ]and[- ]play|split[- ]?screen|shared[- ]screen)\b/.test(t)) {
    scores.multiplayer = 1;
    reasons.push("local multiplayer");
  }

  // Campaign length
  if (/\b(large campaign|long campaign|full campaign|multi[- ]?chapter|story campaign|meta[- ]progression|save system|quests?|hours? long)\b/.test(t)) {
    scores.campaign = 2;
    reasons.push("long campaign");
  } else if (/\b(short campaign|campaign|stages?|acts?|progression|boss)\b/.test(t)) {
    scores.campaign = 1;
    reasons.push("multi-stage campaign");
  }

  // Platforms
  if (/\b(multi[- ]?platform|cross[- ]?platform|steam|console|godot|bevy|unity|unreal|native)\b/.test(t)) {
    scores.platforms = 2;
    reasons.push("multi-platform/native targets");
  } else if (/\b(tauri|capacitor|ios|android|desktop app|mobile app|itch\.?io package|electron|packaged)\b/.test(t)) {
    scores.platforms = 1;
    reasons.push("packaged desktop/mobile target");
  }

  return { scores, detectedReasons: reasons };
}

/**
 * Classify a game's complexity and recommend a build mode.
 * Accepts either explicit numeric dimension scores, free text (`text`), or both
 * (explicit scores override extracted text signals).
 */
export function classifyBuildMode(input = {}) {
  const fromText = typeof input === "string"
    ? extractSignalsFromText(input)
    : extractSignalsFromText(input.text ?? "");

  const explicit = typeof input === "string" ? {} : input;
  const breakdown = {};
  let total = 0;

  for (const dim of SCORING_TABLE) {
    const raw = Object.prototype.hasOwnProperty.call(explicit, dim.id) && explicit[dim.id] !== undefined
      ? explicit[dim.id]
      : fromText.scores[dim.id];
    const value = clampScore(dim.id, raw);
    breakdown[dim.id] = value;
    total += value;
  }

  let build_mode;
  if (total <= THRESHOLDS.fastTrackMax) {
    build_mode = "fast-track";
  } else if (total <= THRESHOLDS.stagedMax) {
    build_mode = "staged";
  } else {
    build_mode = "full-studio";
  }

  const drivers = SCORING_TABLE
    .filter((d) => breakdown[d.id] > 0)
    .sort((a, b) => breakdown[b.id] - breakdown[a.id])
    .slice(0, 3)
    .map((d) => `${d.id}=${breakdown[d.id]}/${d.max}`);

  const meta = MODE_METADATA[build_mode];
  const driverText = drivers.length > 0 ? drivers.join(", ") : "minimal single-loop scope";
  const mode_reason = `Complexity score ${total}/${THRESHOLDS.maxTotal} (${meta.scoreRange} → ${meta.label}; top drivers: ${driverText}).`;

  const escalationHints = [];
  if (build_mode === "fast-track" && breakdown.multiplayer >= 2) {
    escalationHints.push("Multiplayer detected on a low total score — consider escalating to Staged or Full Studio if netcode/lobby scope grows.");
  }
  if (build_mode === "fast-track" && breakdown.assets >= 3) {
    escalationHints.push("Custom rigged/hero 3D assets detected — consider escalating to Staged so lookdev/rigging checks stay gated.");
  }
  if (build_mode === "staged" && (breakdown.multiplayer >= 3 || (breakdown.assets >= 3 && breakdown.campaign >= 2))) {
    escalationHints.push("High system/asset coupling detected — consider escalating to Full Studio for parallel art/audio/systems/QA lanes.");
  }

  const alternatives = BUILD_MODES.filter((m) => m !== build_mode).map((m) => MODE_METADATA[m]);

  return {
    build_mode,
    label: meta.label,
    total,
    maxTotal: THRESHOLDS.maxTotal,
    thresholds: { ...THRESHOLDS },
    breakdown,
    mode_reason,
    detectedReasons: fromText.detectedReasons,
    escalationHints,
    releaseGates: [...SHARED_RELEASE_GATES],
    availableModes: BUILD_MODES.map((m) => ({
      id: m,
      label: MODE_METADATA[m].label,
      scoreRange: MODE_METADATA[m].scoreRange,
      agents: MODE_METADATA[m].agents,
      switchCommand: MODE_METADATA[m].switchCommand,
    })),
    modeOptions: [
      { id: build_mode, label: `${meta.label} (Recommended)`, recommended: true },
      ...alternatives.map((alt) => ({ id: alt.id, label: alt.label, recommended: false })),
    ],
    mode_switch_history: [],
  };
}

/**
 * Record an escalation or de-escalation between build modes with reason and timestamp.
 */
export function recordModeSwitch({
  fromMode,
  toMode,
  reason,
  trigger = "user-request",
  history = [],
  timestamp = new Date().toISOString(),
}) {
  const from = normalizeMode(fromMode);
  const to = normalizeMode(toMode);
  if (from === to) {
    throw new Error(`Mode switch is a no-op: already in ${MODE_METADATA[to].label} (${to})`);
  }
  const cleanReason = typeof reason === "string" ? reason.trim() : "";
  if (!cleanReason) {
    throw new Error("Mode switch requires a non-empty reason");
  }
  const direction = MODE_RANK[to] > MODE_RANK[from] ? "escalate" : "de-escalate";
  const entry = {
    timestamp,
    from,
    to,
    direction,
    trigger: String(trigger || "user-request").trim(),
    reason: cleanReason,
  };
  const nextHistory = [...(Array.isArray(history) ? history : []), entry];
  return {
    build_mode: to,
    label: MODE_METADATA[to].label,
    direction,
    mode_reason: `${direction === "escalate" ? "Escalated" : "De-escalated"} from ${MODE_METADATA[from].label} to ${MODE_METADATA[to].label}: ${cleanReason}`,
    entry,
    mode_switch_history: nextHistory,
  };
}

/**
 * Format a concise visibility note shown at inception/orchestration start and transitions.
 */
export function formatModeNote(state, { step = null } = {}) {
  const modeId = normalizeMode(state.build_mode);
  const meta = MODE_METADATA[modeId];
  const others = BUILD_MODES.filter((m) => m !== modeId).map((m) => `'${MODE_METADATA[m].switchCommand}'`);
  const header = step ? `Build mode (${step}):` : "Build mode:";
  const lines = [
    `${header} **${meta.label}** (available: Fast Track | Staged | Full Studio)`,
    `Why: ${state.mode_reason}`,
    `Switch anytime: say ${others.join(" or ")}.`,
  ];
  if (Array.isArray(state.escalationHints) && state.escalationHints.length > 0) {
    lines.push(`Note: ${state.escalationHints[0]}`);
  }
  if (Array.isArray(state.mode_switch_history) && state.mode_switch_history.length > 0) {
    const last = state.mode_switch_history[state.mode_switch_history.length - 1];
    lines.push(`Last switch (${last.direction}): ${MODE_METADATA[last.from].label} → ${MODE_METADATA[last.to].label} (${last.reason}).`);
  }
  return lines.join("\n");
}

export function formatScoringTableMarkdown() {
  const lines = [
    "| Dimension | 0 pts | 1 pt | 2 pts | 3 pts |",
    "| --- | --- | --- | --- | --- |",
  ];
  for (const dim of SCORING_TABLE) {
    const cells = [0, 1, 2, 3].map((s) => dim.levels.find((l) => l.score === s)?.label ?? "—");
    lines.push(`| **${dim.label}** (max ${dim.max}) | ${cells.join(" | ")} |`);
  }
  lines.push("");
  lines.push(
    `Thresholds (total / ${THRESHOLDS.maxTotal}): **0–${THRESHOLDS.fastTrackMax}** → Fast Track · **${THRESHOLDS.fastTrackMax + 1}–${THRESHOLDS.stagedMax}** → Staged · **${THRESHOLDS.stagedMax + 1}–${THRESHOLDS.maxTotal}** → Full Studio.`,
  );
  return lines.join("\n");
}

function parseCliArgs(argv) {
  const opts = {
    json: false,
    table: false,
    switchMode: false,
    scores: {},
    textParts: [],
    from: null,
    to: null,
    reason: "",
    trigger: "user-request",
    historyFile: null,
    step: null,
  };
  const dimIds = new Set(SCORING_TABLE.map((d) => d.id));

  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--json") opts.json = true;
    else if (arg === "--table") opts.table = true;
    else if (arg === "--switch") opts.switchMode = true;
    else if (arg === "--text" || arg === "--brief") opts.textParts.push(argv[++i] ?? "");
    else if (arg === "--from") opts.from = argv[++i] ?? "";
    else if (arg === "--to") opts.to = argv[++i] ?? "";
    else if (arg === "--reason") opts.reason = argv[++i] ?? "";
    else if (arg === "--trigger") opts.trigger = argv[++i] ?? "user-request";
    else if (arg === "--history-file") opts.historyFile = argv[++i] ?? "";
    else if (arg === "--step") opts.step = argv[++i] ?? "";
    else if (arg.startsWith("--") && dimIds.has(arg.slice(2))) {
      opts.scores[arg.slice(2)] = Number(argv[++i]);
    } else if (arg === "--help" || arg === "-h") {
      opts.help = true;
    } else {
      throw new Error(`Unknown argument: ${arg}`);
    }
  }
  return opts;
}

function runCli() {
  const opts = parseCliArgs(process.argv.slice(2));
  if (opts.help) {
    console.log(
      "Usage: node scripts/classify-build-mode.mjs [--text <brief>] [--scope 0-3] [--mechanics 0-3] [--assets 0-3] [--audio 0-2] [--multiplayer 0-3] [--campaign 0-2] [--platforms 0-2] [--json] [--table]\n" +
        "       node scripts/classify-build-mode.mjs --switch --from <mode> --to <mode> --reason <text> [--trigger <src>] [--history-file <path>] [--json]",
    );
    return;
  }
  if (opts.table) {
    console.log(formatScoringTableMarkdown());
    return;
  }
  if (opts.switchMode) {
    const existingHistory = opts.historyFile && existsSync(opts.historyFile)
      ? JSON.parse(readFileSync(opts.historyFile, "utf8"))
      : [];
    const result = recordModeSwitch({
      fromMode: opts.from,
      toMode: opts.to,
      reason: opts.reason,
      trigger: opts.trigger,
      history: existingHistory,
    });
    if (opts.historyFile) {
      writeFileSync(opts.historyFile, `${JSON.stringify(result.mode_switch_history, null, 2)}\n`);
    }
    if (opts.json) console.log(JSON.stringify(result, null, 2));
    else console.log(formatModeNote(result, { step: opts.step }));
    return;
  }
  const result = classifyBuildMode({
    text: opts.textParts.join(" "),
    ...opts.scores,
  });
  if (opts.json) console.log(JSON.stringify(result, null, 2));
  else console.log(formatModeNote(result, { step: opts.step }));
}

const isMain = process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href;
if (isMain) {
  try {
    runCli();
  } catch (err) {
    console.error(`classify-build-mode: ${err.message}`);
    process.exit(2);
  }
}
