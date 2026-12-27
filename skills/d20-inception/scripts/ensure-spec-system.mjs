#!/usr/bin/env node
/**
 * Ensure Zoto Spec System is present and new enough for inception templates.
 * Official install source: https://github.com/zotoio/zoto-agents (plugin zoto-spec-system).
 *
 * Usage:
 *   node skills/d20-inception/scripts/ensure-spec-system.mjs [--required 0.9.0]
 *
 * Exit 0 when ok; 1 when missing/outdated; writes JSON to stdout.
 */

import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const PLUGIN_ROOT_HINTS = [
  process.env.ZOTO_SPEC_PLUGIN_ROOT && resolve(process.env.ZOTO_SPEC_PLUGIN_ROOT),
  "/workspace/plugins/zoto-spec-system",
  join(process.cwd(), "plugins", "zoto-spec-system"),
  join(resolve(__dirname, "..", "..", ".."), "..", "zoto-agents", "plugins", "zoto-spec-system"),
  join(resolve(__dirname, "..", "..", ".."), "..", "..", "workspace", "plugins", "zoto-spec-system"),
].filter(Boolean);

const REQUIRED_DEFAULT = "0.9.0";
const INSTALL_DOC =
  "Install Zoto Spec System from https://github.com/zotoio/zoto-agents (Cursor: `cursor plugin install zoto-spec-system`, or copy plugins/zoto-spec-system from tag v0.9.0+). Reload the host after install.";

function parseSemver(v) {
  const m = String(v).trim().match(/^(\d+)\.(\d+)\.(\d+)/);
  return m ? [Number(m[1]), Number(m[2]), Number(m[3])] : null;
}

function semverGte(installed, required) {
  const a = parseSemver(installed);
  const b = parseSemver(required);
  if (!a || !b) return false;
  for (let i = 0; i < 3; i++) {
    if (a[i] !== b[i]) return a[i] > b[i];
  }
  return true;
}

function hasMarkers(root) {
  return (
    existsSync(join(root, ".cursor-plugin", "plugin.json")) &&
    existsSync(join(root, "templates", "schema", "config.schema.json"))
  );
}

function hasInception(root) {
  return existsSync(join(root, "templates", "schema", "inception-template.schema.json"));
}

function readVersion(root) {
  try {
    const pkg = JSON.parse(readFileSync(join(root, "package.json"), "utf-8"));
    return typeof pkg.version === "string" ? pkg.version : null;
  } catch {
    return null;
  }
}

function scanCursorPlugins(base, depth) {
  if (depth <= 0 || !existsSync(base)) return [];
  const hits = [];
  for (const ent of readdirSync(base, { withFileTypes: true })) {
    if (!ent.isDirectory()) continue;
    const full = join(base, ent.name);
    if (ent.name === "zoto-spec-system" && hasMarkers(full)) hits.push(full);
    hits.push(...scanCursorPlugins(full, depth - 1));
  }
  return hits;
}

function resolvePluginRoot() {
  const env = process.env.ZOTO_SPEC_PLUGIN_ROOT;
  if (env) {
    const abs = resolve(env);
    if (hasMarkers(abs)) return abs;
  }
  for (const hint of PLUGIN_ROOT_HINTS) {
    if (hasMarkers(hint)) return hint;
  }
  const bases = [
    join(homedir(), ".cursor", "plugins"),
    join(homedir(), ".cursor", "plugins", "cache"),
    join(homedir(), ".cursor", "plugins", "local"),
  ];
  const candidates = bases.flatMap((b) => scanCursorPlugins(b, 4));
  if (candidates.length === 0) return null;
  candidates.sort((a, b) => statSync(b).mtimeMs - statSync(a).mtimeMs);
  return candidates[0];
}

function main() {
  const reqIdx = process.argv.indexOf("--required");
  const required = reqIdx >= 0 ? process.argv[reqIdx + 1] : REQUIRED_DEFAULT;
  const root = resolvePluginRoot();
  if (!root) {
    const payload = {
      status: "missing",
      requiredVersion: required,
      installSource: "https://github.com/zotoio/zoto-agents",
      reloadRequired: true,
      message: INSTALL_DOC,
    };
    console.log(JSON.stringify(payload, null, 2));
    process.exit(1);
  }
  const version = readVersion(root);
  if (!version || !semverGte(version, required) || !hasInception(root)) {
    const payload = {
      status: !hasInception(root) ? "missing_capability" : "outdated",
      pluginRoot: root,
      installedVersion: version,
      requiredVersion: required,
      installSource: "https://github.com/zotoio/zoto-agents",
      reloadRequired: true,
      message: INSTALL_DOC,
    };
    console.log(JSON.stringify(payload, null, 2));
    process.exit(1);
  }
  console.log(
    JSON.stringify(
      {
        status: "ok",
        pluginRoot: root,
        installedVersion: version,
        requiredVersion: required,
        reloadRequired: false,
        message: `Spec System ${version} ready.`,
      },
      null,
      2,
    ),
  );
}

main();