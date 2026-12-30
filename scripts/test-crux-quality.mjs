#!/usr/bin/env node
/**
 * Quality gate against the packaged plugin (original reference .md files omitted).
 *
 * 1. Routing QA: eight intents still land on the named SKILL.md row and its .crux.md.
 * 2. Fast Track smoke: compressed Fast Track references keep the same load-bearing
 *    facts as the git sources (paths, commands, numbers, required phrases).
 *
 * Usage: node scripts/test-crux-quality.mjs [--pack <dir>]
 * Exit: 0 pass, 1 fail, 2 usage.
 */
import { spawnSync } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { isOriginalReferenceMd, listOriginalReferences, walkFiles } from "./lib/crux-plugin.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

const FAST_TRACK_REFS = [
  "skills/game-director/references/elicitation.crux.md",
  "skills/game-director/references/build-modes.crux.md",
  "skills/game-director/references/production-gates.crux.md",
  "skills/greybox-and-feel/references/greybox-rules.crux.md",
  "skills/greybox-and-feel/references/feel-numbers.crux.md",
  "skills/engine-3d-threejs/references/scaffolding.crux.md",
  "skills/audio-and-music/references/jsfxr-sfx.crux.md",
  "skills/package-and-ship/references/browser-qa.crux.md",
];

const FAST_TRACK_FACTS = {
  "skills/game-director/references/elicitation.crux.md": [
    /one verb/i,
    /one goal/i,
    /feedback/i,
    /try it now/i,
    /game-brief\.md/,
  ],
  "skills/game-director/references/build-modes.crux.md": [
    /Fast Track/,
    /Staged/,
    /Full Studio/,
    /0.?4/,
    /5.?10/,
    /11.?18/,
  ],
  "skills/game-director/references/production-gates.crux.md": [
    /@demos\/guidance/,
    /@demos\/quality/,
    /sculpted hands/i,
    /LOD0/,
    /quality-first/,
    /Ultra 60/,
  ],
  "skills/greybox-and-feel/references/greybox-rules.crux.md": [
    /grey/i,
    /one verb/i,
    /try it now/i,
  ],
  "skills/greybox-and-feel/references/feel-numbers.crux.md": [
    /hit.?pause|hitstop/i,
    /jsfxr/i,
  ],
  "skills/engine-3d-threejs/references/scaffolding.crux.md": [
    /--greybox/,
    /scaffold_game\.mjs/,
  ],
  "skills/audio-and-music/references/jsfxr-sfx.crux.md": [
    /jsfxr/i,
    /sfxr/i,
  ],
  "skills/package-and-ship/references/browser-qa.crux.md": [
    /inspect_canvas\.mjs/,
    /127\.0\.0\.1|loopback/i,
  ],
};

function intentRows(markdown) {
  const lines = markdown.split("\n");
  const rows = [];
  let inTable = false;
  let header = false;
  for (const line of lines) {
    if (/^\|\s*Intent or trigger\s*\|/i.test(line)) {
      inTable = true;
      header = true;
      continue;
    }
    if (!inTable) continue;
    if (!line.startsWith("|")) {
      inTable = false;
      continue;
    }
    if (header) {
      header = false;
      continue;
    }
    if (/^\|\s*-{3,}/.test(line)) continue;
    const cells = line.slice(1, line.lastIndexOf("|")).split(/(?<!\\)\|/).map((c) => c.trim());
    rows.push(cells);
  }
  return rows;
}

const plain = (s) => s.replace(/[`*]/g, "").trim();

function packTo(dir) {
  const res = spawnSync(process.execPath, [path.join(ROOT, "scripts/pack-plugin.mjs"), "--out", dir, "--check"], {
    encoding: "utf8",
  });
  if (res.status !== 0) {
    throw new Error(`pack-plugin failed:\n${res.stdout}\n${res.stderr}`);
  }
}

function main(argv) {
  let packDir = null;
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === "--pack") packDir = argv[++i];
    else if (argv[i] === "-h" || argv[i] === "--help") {
      console.log("Usage: node scripts/test-crux-quality.mjs [--pack <dir>]");
      return 0;
    } else {
      console.error(`unknown option ${argv[i]}`);
      return 2;
    }
  }

  const tmp = packDir ? null : mkdtempSync(path.join(os.tmpdir(), "d20-crux-quality-"));
  const dir = packDir ? path.resolve(packDir) : tmp;
  const failures = [];
  try {
    if (!packDir) packTo(dir);

    const packedFiles = walkFiles(dir);
    const originals = packedFiles.filter(isOriginalReferenceMd);
    if (originals.length) {
      failures.push(`packed plugin contains original reference .md: ${originals.join(", ")}`);
    }
    if (!existsSync(path.join(dir, "CRUX.md"))) failures.push("packed plugin missing CRUX.md");

    const fixture = JSON.parse(readFileSync(path.join(ROOT, "scripts/fixtures/routing-qa.json"), "utf8"));
    let routingPass = 0;
    for (const c of fixture.cases) {
      const skillMd = path.join(dir, "skills", c.skill, "SKILL.md");
      if (!existsSync(skillMd)) {
        failures.push(`routing ${c.id}: missing packed ${c.skill}/SKILL.md`);
        continue;
      }
      const md = readFileSync(skillMd, "utf8");
      const row = intentRows(md).find((cells) => plain(cells[0]) === plain(c.row));
      if (!row) {
        failures.push(`routing ${c.id}: no row "${c.row}"`);
        continue;
      }
      if (!row[2].includes(c.reference)) {
        failures.push(`routing ${c.id}: row does not link ${c.reference}`);
        continue;
      }
      const refPath = path.join(dir, "skills", c.skill, c.reference);
      if (!existsSync(refPath)) {
        failures.push(`routing ${c.id}: packed reference missing ${c.reference}`);
        continue;
      }
      const body = readFileSync(refPath, "utf8");
      if (!body.includes("⟦CRUX:")) {
        failures.push(`routing ${c.id}: ${c.reference} is not CRUX`);
        continue;
      }
      routingPass += 1;
    }
    console.log(`routing QA on packaged plugin: ${routingPass}/${fixture.cases.length}`);

    let smokePass = 0;
    for (const rel of FAST_TRACK_REFS) {
      const packed = path.join(dir, rel);
      const sourceRel = rel.replace(/\.crux\.md$/, ".md");
      const source = readFileSync(path.join(ROOT, sourceRel), "utf8");
      if (!existsSync(packed)) {
        failures.push(`fast-track smoke: missing packed ${rel}`);
        continue;
      }
      const crux = readFileSync(packed, "utf8");
      const missing = [];
      for (const fact of FAST_TRACK_FACTS[rel] || []) {
        if (!fact.test(crux) && fact.test(source)) missing.push(String(fact));
      }
      if (missing.length) {
        failures.push(`fast-track smoke ${rel}: compressed file lost ${missing.join(", ")}`);
      } else {
        smokePass += 1;
      }
    }
    console.log(`Fast Track smoke on packaged plugin: ${smokePass}/${FAST_TRACK_REFS.length}`);

    // Every packed reference must be the compressed sibling, never a silent plain fallback.
    for (const ref of listOriginalReferences(ROOT)) {
      if (existsSync(path.join(dir, ref.sourceRel))) {
        failures.push(`packed plugin shipped original ${ref.sourceRel}`);
      }
      if (!existsSync(path.join(dir, ref.cruxRel))) {
        failures.push(`packed plugin missing ${ref.cruxRel}`);
      }
    }

    if (failures.length) {
      for (const line of failures) console.error(`FAIL  ${line}`);
      return 1;
    }
    console.log("test-crux-quality: PASS");
    return 0;
  } finally {
    if (tmp) rmSync(tmp, { recursive: true, force: true });
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = main(process.argv.slice(2));
}
