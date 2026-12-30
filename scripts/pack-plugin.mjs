#!/usr/bin/env node
/**
 * Build the published plugin tree: copy the repo, omit original
 * skills/<skill>/references/<name>.md sources, keep <name>.crux.md, and
 * include CRUX.md once as the decoding spec.
 *
 * Usage:
 *   node scripts/pack-plugin.mjs --out <dir>
 *   node scripts/pack-plugin.mjs --check [--dir <packed-dir>]
 *
 * --check fails if the packed tree still contains original reference .md files
 * or is missing CRUX.md / any required .crux.md.
 */
import { cpSync, existsSync, mkdirSync, rmSync, statSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  CRUX_SPEC,
  isOriginalReferenceMd,
  listOriginalReferences,
  readUtf8,
  walkFiles,
} from "./lib/crux-plugin.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const MANIFEST = path.join(ROOT, "plugin-package.json");

const USAGE = `Usage:
  node scripts/pack-plugin.mjs --out <dir>
  node scripts/pack-plugin.mjs --check [--dir <packed-dir>]

Exit codes: 0 ok, 1 check failed, 2 usage error.`;

function loadManifest() {
  return JSON.parse(readUtf8(MANIFEST));
}

function copyIncluded(outDir, manifest) {
  rmSync(outDir, { recursive: true, force: true });
  mkdirSync(outDir, { recursive: true });
  for (const entry of manifest.includeRoots) {
    const src = path.join(ROOT, entry);
    if (!existsSync(src)) continue;
    const dest = path.join(outDir, entry);
    const st = statSync(src);
    if (st.isDirectory()) {
      cpSync(src, dest, {
        recursive: true,
        filter: (from) => {
          const rel = path.relative(ROOT, from).split(path.sep).join("/");
          if (!rel || rel === entry) return true;
          if (manifest.excludeOriginalReferenceMarkdown && isOriginalReferenceMd(rel)) return false;
          return true;
        },
      });
    } else {
      mkdirSync(path.dirname(dest), { recursive: true });
      cpSync(src, dest);
    }
  }
}

export function inspectPackedTree(dir) {
  const files = walkFiles(dir);
  const originals = files.filter(isOriginalReferenceMd);
  const missingCrux = [];
  for (const ref of listOriginalReferences(ROOT)) {
    if (!existsSync(path.join(dir, ref.cruxRel))) missingCrux.push(ref.cruxRel);
  }
  const spec = manifestSpec();
  const missingSpec = !existsSync(path.join(dir, spec));
  const brokenLinks = [];
  for (const rel of files) {
    // Historical CHANGELOG notes may name the old source filenames.
    // Live skill, README, and AGENTS links must point at .crux.md.
    if (rel === "CHANGELOG.md") continue;
    if (!rel.endsWith(".md") && !rel.endsWith(".json")) continue;
    const text = readUtf8(path.join(dir, rel));
    for (const m of text.matchAll(/references\/[A-Za-z0-9._/-]+\.md/g)) {
      const link = m[0];
      if (link.endsWith(".crux.md")) continue;
      brokenLinks.push(`${rel} still links original ${link}`);
    }
  }
  return { files: files.length, originals, missingCrux, missingSpec, spec, brokenLinks };
}

function manifestSpec() {
  const manifest = loadManifest();
  return manifest.cruxSpec || CRUX_SPEC;
}

function checkDir(dir) {
  const report = inspectPackedTree(dir);
  const problems = [];
  if (report.originals.length) {
    problems.push(`packed plugin still contains ${report.originals.length} original reference .md file(s)`);
    for (const file of report.originals.slice(0, 30)) problems.push(`  - ${file}`);
  }
  if (report.missingCrux.length) {
    problems.push(`packed plugin is missing ${report.missingCrux.length} .crux.md file(s)`);
    for (const file of report.missingCrux.slice(0, 30)) problems.push(`  - ${file}`);
  }
  if (report.missingSpec) problems.push(`packed plugin is missing decoding spec ${report.spec}`);
  if (report.brokenLinks.length) {
    problems.push(`packed plugin still links ${report.brokenLinks.length} original reference .md path(s)`);
    for (const line of report.brokenLinks.slice(0, 30)) problems.push(`  - ${line}`);
  }
  if (problems.length) {
    for (const line of problems) console.error(line);
    return 1;
  }
  console.log(
    `pack-plugin --check: OK (${report.files} files, 0 original reference .md, CRUX spec ${report.spec} present)`,
  );
  return 0;
}

function main(argv) {
  let out = null;
  let check = false;
  let dir = null;
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "-h" || arg === "--help") {
      console.log(USAGE);
      return 0;
    }
    if (arg === "--out") out = argv[++i];
    else if (arg === "--check") check = true;
    else if (arg === "--dir") dir = argv[++i];
    else {
      console.error(`unknown option ${arg}\n\n${USAGE}`);
      return 2;
    }
  }

  const manifest = loadManifest();
  if (check) {
    if (out) {
      copyIncluded(path.resolve(out), manifest);
      return checkDir(path.resolve(out));
    }
    if (!dir) {
      console.error("--check requires --dir <packed-dir> or --out <dir>");
      return 2;
    }
    return checkDir(path.resolve(dir));
  }

  if (!out) {
    console.error(USAGE);
    return 2;
  }
  const dest = path.resolve(out);
  copyIncluded(dest, manifest);
  console.log(`pack-plugin: wrote ${dest}`);
  return checkDir(dest);
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = main(process.argv.slice(2));
}
