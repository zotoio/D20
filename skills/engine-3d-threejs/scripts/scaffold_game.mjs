#!/usr/bin/env node
/**
 * Scaffolds a clean, security-hardened Vite 8.4+ / TypeScript / Three.js 0.188+
 * browser game starter from assets/threejs-vite-starter.
 */

import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SKILL_DIR = path.resolve(__dirname, "..");
const TEMPLATE_DIR = path.join(SKILL_DIR, "assets", "threejs-vite-starter");

function usage() {
  console.error("Usage: node scaffold_game.mjs <target-dir> [--force]");
  process.exit(2);
}

const args = process.argv.slice(2);
let targetArg = null;
let force = false;
for (const arg of args) {
  if (arg === "--force") force = true;
  else if (arg === "-h" || arg === "--help") usage();
  else if (!targetArg) targetArg = arg;
  else usage();
}

if (!targetArg) usage();

const target = path.resolve(targetArg);
if (!existsSync(TEMPLATE_DIR)) {
  console.error(`Template missing: ${TEMPLATE_DIR}`);
  process.exit(1);
}

if (existsSync(target) && readdirSync(target).length > 0 && !force) {
  console.error(`Target directory is not empty: ${target} (pass --force to overwrite matching files)`);
  process.exit(1);
}

mkdirSync(target, { recursive: true });
cpSync(TEMPLATE_DIR, target, { recursive: true, force: true });

const safePkgName =
  path
    .basename(target)
    .toLowerCase()
    .replace(/[^a-z0-9._-]+/g, "-")
    .replace(/^-+|-+$/g, "") || "threejs-game";

const pkgPath = path.join(target, "package.json");
const pkg = JSON.parse(readFileSync(pkgPath, "utf8"));
pkg.name = safePkgName;
writeFileSync(pkgPath, JSON.stringify(pkg, null, 2) + "\n", "utf8");

console.log(`Scaffolded Three.js starter in ${target}`);
console.log(`Next:\n  cd ${target}\n  pnpm install\n  pnpm run dev`);
