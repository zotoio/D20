#!/usr/bin/env node
/**
 * Fail if any skill reference is missing a .crux.md sibling, or if that
 * compressed file is stale against the POSIX cksum of its source .md.
 *
 * Usage: node scripts/crux-check.mjs [--json]
 * Exit: 0 fresh, 1 missing/stale, 2 usage error.
 */
import { existsSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  listOriginalReferences,
  parseCruxFrontmatter,
  posixCksum,
  readUtf8,
} from "./lib/crux-plugin.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

const USAGE = `Usage: node scripts/crux-check.mjs [--json]

Checks every skills/*/references/*.md source (not *.crux.md):
  - matching <name>.crux.md exists
  - sourceChecksum in the .crux.md frontmatter equals cksum(source)

Exit codes: 0 all fresh, 1 missing or stale, 2 usage error.`;

function main(argv) {
  let json = false;
  for (const arg of argv) {
    if (arg === "-h" || arg === "--help") {
      console.log(USAGE);
      return 0;
    }
    if (arg === "--json") json = true;
    else {
      console.error(`unknown option ${arg}\n\n${USAGE}`);
      return 2;
    }
  }

  const missing = [];
  const stale = [];
  const invalid = [];
  const ok = [];

  for (const ref of listOriginalReferences(ROOT)) {
    if (!existsSync(ref.cruxAbs)) {
      missing.push(ref.cruxRel);
      continue;
    }
    const text = readUtf8(ref.cruxAbs);
    const fm = parseCruxFrontmatter(text);
    if (!fm || !fm.sourceChecksum) {
      invalid.push(`${ref.cruxRel}: missing sourceChecksum frontmatter`);
      continue;
    }
    if (!text.includes("⟦CRUX:")) {
      invalid.push(`${ref.cruxRel}: missing ⟦CRUX:…⟧ block`);
      continue;
    }
    const current = posixCksum(ref.sourceAbs);
    if (String(fm.sourceChecksum) !== String(current)) {
      stale.push({
        source: ref.sourceRel,
        crux: ref.cruxRel,
        expected: current,
        recorded: fm.sourceChecksum,
      });
      continue;
    }
    ok.push(ref.cruxRel);
  }

  const result = {
    checked: ok.length + missing.length + stale.length + invalid.length,
    fresh: ok.length,
    missing,
    stale,
    invalid,
  };

  if (json) {
    console.log(JSON.stringify(result, null, 2));
  } else {
    console.log(`crux-check: ${result.fresh}/${result.checked} reference CRUX files fresh`);
    for (const file of missing) console.error(`MISSING  ${file}`);
    for (const row of stale) {
      console.error(`STALE    ${row.crux} (source ${row.source} cksum ${row.expected}, recorded ${row.recorded})`);
    }
    for (const row of invalid) console.error(`INVALID  ${row}`);
  }

  return missing.length || stale.length || invalid.length ? 1 : 0;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = main(process.argv.slice(2));
}
