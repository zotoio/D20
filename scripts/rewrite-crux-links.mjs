#!/usr/bin/env node
/**
 * One-shot helper: point skill/docs links at skills/<skill>/references/<name>.crux.md
 * and add crux: true frontmatter to original reference sources.
 */
import { readdirSync, readFileSync, writeFileSync, existsSync, statSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { listOriginalReferences } from "./lib/crux-plugin.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

function walk(dir, acc = []) {
  for (const name of readdirSync(dir)) {
    if (name === ".git" || name === "node_modules") continue;
    const abs = path.join(dir, name);
    const st = statSync(abs);
    if (st.isDirectory()) walk(abs, acc);
    else acc.push(abs);
  }
  return acc;
}

const refs = listOriginalReferences(ROOT);
const replacements = [];
for (const ref of refs) {
  const cruxName = ref.name.replace(/\.md$/, ".crux.md");
  replacements.push([ref.sourceRel, ref.cruxRel]);
  replacements.push([`references/${ref.name}`, `references/${cruxName}`]);
}
replacements.sort((a, b) => b[0].length - a[0].length);

function rewriteSiblingNames(text, fileRel) {
  const m = fileRel.match(/^skills\/([^/]+)\/references\/[^/]+\.md$/);
  if (!m) return text;
  const skill = m[1];
  let out = text;
  for (const ref of refs) {
    if (ref.skill !== skill) continue;
    const cruxName = ref.name.replace(/\.md$/, ".crux.md");
    const re = new RegExp(`(?<![A-Za-z0-9_./-])${ref.name.replace(/\./g, "\\.")}(?![A-Za-z0-9_.-])`, "g");
    out = out.replace(re, cruxName);
  }
  return out;
}

const skipNames = new Set(["CRUX.md", "CHANGELOG.md"]);
const textExt = new Set([".md", ".mjs", ".json", ".py", ".yml", ".yaml"]);

let filesChanged = 0;
for (const abs of walk(ROOT)) {
  const rel = path.relative(ROOT, abs).split(path.sep).join("/");
  if (rel.startsWith("scripts/rewrite-crux-links.mjs")) continue;
  if (skipNames.has(path.basename(abs))) continue;
  if (!textExt.has(path.extname(abs))) continue;
  if (rel.endsWith(".crux.md")) continue;
  let text = readFileSync(abs, "utf8");
  const original = text;
  for (const [from, to] of replacements) {
    if (!text.includes(from)) continue;
    text = text.split(from).join(to);
  }
  text = rewriteSiblingNames(text, rel);
  // Undo accidental SKILL.md.crux.md or README.md.crux.md if a short basename collided.
  text = text.replace(/SKILL\.crux\.md/g, "SKILL.md");
  text = text.replace(/README\.crux\.md/g, "README.md");
  text = text.replace(/CHANGELOG\.crux\.md/g, "CHANGELOG.md");
  text = text.replace(/AGENTS\.crux\.md/g, "AGENTS.md");
  text = text.replace(/RELEASE\.crux\.md/g, "RELEASE.md");
  if (text !== original) {
    writeFileSync(abs, text);
    filesChanged += 1;
  }
}

let sourcesTagged = 0;
for (const ref of refs) {
  let text = readFileSync(ref.sourceAbs, "utf8");
  if (text.startsWith("---\n") && /^crux:\s*/m.test(text.slice(0, text.indexOf("\n---\n", 4) + 1))) {
    continue;
  }
  if (text.startsWith("---\n")) {
    const end = text.indexOf("\n---\n", 4);
    const fm = text.slice(4, end);
    const body = text.slice(end);
    text = `---\ncrux: true\n${fm}${body}`;
  } else {
    text = `---\ncrux: true\n---\n\n${text}`;
  }
  writeFileSync(ref.sourceAbs, text);
  sourcesTagged += 1;
}

console.log(`rewrite-crux-links: updated ${filesChanged} files; tagged ${sourcesTagged} sources with crux: true`);
