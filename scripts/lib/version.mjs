#!/usr/bin/env node
import { existsSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const SEMVER = /^\d+\.\d+\.\d+$/;

export function assertSemver(version) {
  if (!SEMVER.test(version)) {
    throw new Error(`version must be semver (e.g. 1.2.0), got ${JSON.stringify(version)}`);
  }
}

export function readJson(path) {
  return JSON.parse(readFileSync(path, "utf8"));
}

export function writeJson(path, value) {
  writeFileSync(path, `${JSON.stringify(value, null, 2)}\n`);
}

/** @returns {string | null} */
export function readPluginVersion(root) {
  const manifest = readJson(join(root, "plugin.json"));
  return typeof manifest.version === "string" ? manifest.version : null;
}

export function bumpPluginTree(root, version) {
  assertSemver(version);
  const pluginPath = join(root, "plugin.json");
  const pkgPath = join(root, "package.json");
  if (existsSync(pluginPath)) {
    const plugin = readJson(pluginPath);
    plugin.version = version;
    writeJson(pluginPath, plugin);
  }
  if (existsSync(pkgPath)) {
    const pkg = readJson(pkgPath);
    pkg.version = version;
    if (typeof pkg.description === "string") {
      pkg.description = pkg.description.replace(/\(v\d+\.\d+\.\d+\)/, `(v${version})`);
    }
    writeJson(pkgPath, pkg);
  }
  const skillsDir = join(root, "skills");
  if (!existsSync(skillsDir)) return;
  for (const name of readdirSync(skillsDir)) {
    const skillFile = join(skillsDir, name, "SKILL.md");
    if (!existsSync(skillFile)) continue;
    let text = readFileSync(skillFile, "utf8");
    if (!text.startsWith("---\n")) continue;
    const end = text.indexOf("\n---\n", 4);
    if (end === -1) continue;
    const fm = text.slice(4, end);
    const body = text.slice(end);
    const updated = fm.replace(/^(\s*version:\s*)"[^"]*"/m, `$1"${version}"`);
    if (updated !== fm) writeFileSync(skillFile, `---\n${updated}${body}`);
  }
}