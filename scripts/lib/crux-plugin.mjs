#!/usr/bin/env node
/**
 * Shared helpers for CRUX skill-reference packaging.
 * Original skills/<skill>/references/<name>.md files stay in the git repo as
 * editable sources. The published plugin ships only <name>.crux.md plus CRUX.md.
 */
import { execFileSync } from "node:child_process";
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import path from "node:path";

export const CRUX_SPEC = "CRUX.md";

export function estimateTokens(text) {
  return Math.ceil(text.length / 4);
}

export function posixCksum(filePath) {
  const out = execFileSync("cksum", [filePath], { encoding: "utf8" });
  return out.trim().split(/\s+/)[0];
}

export function isOriginalReferenceMd(relPosix) {
  return /^skills\/[^/]+\/references\/[^/]+\.md$/.test(relPosix) && !relPosix.endsWith(".crux.md");
}

export function isCruxReference(relPosix) {
  return /^skills\/[^/]+\/references\/[^/]+\.crux\.md$/.test(relPosix);
}

export function listSkillDirs(root) {
  const skills = path.join(root, "skills");
  return readdirSync(skills, { withFileTypes: true })
    .filter((d) => d.isDirectory() && existsSync(path.join(skills, d.name, "SKILL.md")))
    .map((d) => d.name)
    .sort();
}

export function listOriginalReferences(root) {
  const out = [];
  for (const skill of listSkillDirs(root)) {
    const dir = path.join(root, "skills", skill, "references");
    if (!existsSync(dir)) continue;
    for (const name of readdirSync(dir).sort()) {
      if (!name.endsWith(".md") || name.endsWith(".crux.md")) continue;
      const source = path.join(dir, name);
      if (!statSync(source).isFile()) continue;
      out.push({
        skill,
        name,
        sourceRel: `skills/${skill}/references/${name}`,
        cruxRel: `skills/${skill}/references/${name.replace(/\.md$/, ".crux.md")}`,
        sourceAbs: source,
        cruxAbs: path.join(dir, name.replace(/\.md$/, ".crux.md")),
      });
    }
  }
  return out;
}

export function parseCruxFrontmatter(text) {
  if (!text.startsWith("---\n")) return null;
  const end = text.indexOf("\n---\n", 4);
  if (end === -1) return null;
  const fm = {};
  for (const line of text.slice(4, end).split("\n")) {
    const m = line.match(/^([A-Za-z][A-Za-z0-9_]*)\s*:\s*(.*)$/);
    if (!m) continue;
    let value = m[2].trim();
    if ((value.startsWith('"') && value.endsWith('"')) || (value.startsWith("'") && value.endsWith("'"))) {
      value = value.slice(1, -1);
    }
    fm[m[1]] = value;
  }
  return fm;
}

export function walkFiles(root, prefix = "") {
  const out = [];
  if (!existsSync(root)) return out;
  for (const name of readdirSync(root)) {
    if (name === ".git" || name === "node_modules") continue;
    const abs = path.join(root, name);
    const rel = prefix ? `${prefix}/${name}` : name;
    const st = statSync(abs);
    if (st.isDirectory()) out.push(...walkFiles(abs, rel));
    else if (st.isFile()) out.push(rel.split(path.sep).join("/"));
  }
  return out;
}

export function readUtf8(filePath) {
  return readFileSync(filePath, "utf8");
}
