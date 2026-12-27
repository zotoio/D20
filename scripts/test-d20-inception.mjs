#!/usr/bin/env node
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import test from "node:test";
import assert from "node:assert/strict";

const __dirname = dirname(fileURLToPath(import.meta.url));
const ROOT = join(__dirname, "..");
const TEMPLATE = join(ROOT, "skills/d20-inception/templates/d20-game-inception.template.yml");
const ENSURE = join(ROOT, "skills/d20-inception/scripts/ensure-spec-system.mjs");

const SPEC_PLUGIN =
  process.env.ZOTO_SPEC_PLUGIN_ROOT ?? "/workspace/plugins/zoto-spec-system";

test("d20-game-inception template file exists", () => {
  assert.ok(existsSync(TEMPLATE));
  const raw = readFileSync(TEMPLATE, "utf-8");
  assert.match(raw, /^apiVersion: spec-inception-template\/v1/m);
  assert.match(raw, /^id: d20-game-inception/m);
});

test("ensure-spec-system reports ok when ZOTO_SPEC_PLUGIN_ROOT is set", () => {
  if (!existsSync(join(SPEC_PLUGIN, "package.json"))) {
    return;
  }
  const res = spawnSync(process.execPath, [ENSURE, "--required", "0.9.0"], {
    cwd: ROOT,
    env: { ...process.env, ZOTO_SPEC_PLUGIN_ROOT: SPEC_PLUGIN },
    encoding: "utf-8",
  });
  const json = JSON.parse(res.stdout);
  assert.equal(json.status, "ok");
  assert.equal(res.status, 0);
});

test("spec-template-validate accepts D20 template when spec-system checkout present", () => {
  const validate = join(SPEC_PLUGIN, "scripts/spec-template-validate.ts");
  if (!existsSync(validate)) return;
  const res = spawnSync(
    "pnpm",
    ["exec", "tsx", validate, "--template", TEMPLATE],
    { cwd: SPEC_PLUGIN, encoding: "utf-8" },
  );
  assert.equal(res.status, 0, res.stderr || res.stdout);
  const json = JSON.parse(res.stdout);
  assert.equal(json.ok, true);
  assert.equal(json.id, "d20-game-inception");
});

test("adaptive plan: detailed brief reduces questions vs vague idea", () => {
  const planCli = join(SPEC_PLUGIN, "scripts/spec-inception-plan.ts");
  if (!existsSync(planCli)) return;

  const detailed =
    'You pilot a salvage drone through a collapsing station and power dies. Browser 3D with Three.js. ' +
    "Grey box is one escape route start to finish. Fun check: third round wants a fourth. " +
    "Game feel: sub-50ms jump, heavy hit stop. Minimal tier rigor. Novel break from roguelike clones.";
  const vague = "maybe a space game";

  const run = (brief) => {
    const res = spawnSync(
      "pnpm",
      ["exec", "tsx", planCli, "--template", TEMPLATE, "--brief", brief],
      { cwd: SPEC_PLUGIN, encoding: "utf-8" },
    );
    assert.equal(res.status, 0, res.stderr);
    return JSON.parse(res.stdout);
  };

  const detailedPlan = run(detailed);
  const vaguePlan = run(vague);
  assert.ok(["simple", "medium"].includes(detailedPlan.tier));
  assert.ok(detailedPlan.questionCount <= vaguePlan.questionCount);
  assert.ok(
    detailedPlan.coverage.filter((c) => c.covered).length >=
      vaguePlan.coverage.filter((c) => c.covered).length,
  );
});