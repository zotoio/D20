import assert from "node:assert/strict";
import { pathToFileURL } from "node:url";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const qualityUrl = pathToFileURL(
  path.join(ROOT, "skills/engine-3d-threejs/assets/threejs-vite-starter/src/quality/index.ts"),
).href;

const quality = await import(qualityUrl);

const desktopSignals = (over = {}) => ({
  coarsePointer: false,
  anyCoarsePointer: false,
  maxTouchPoints: 0,
  hasTouchStart: false,
  userAgentDataMobile: false,
  viewportWidth: 1920,
  viewportHeight: 1080,
  devicePixelRatio: 1,
  deviceMemoryGb: 16,
  hardwareConcurrency: 16,
  gpuRenderer: "ANGLE (NVIDIA, NVIDIA GeForce RTX 4090)",
  gpuTier: "discrete",
  screenPixelCount: 1920 * 1080,
  ...over,
});

const phoneSignals = (over = {}) => ({
  coarsePointer: true,
  anyCoarsePointer: true,
  maxTouchPoints: 5,
  hasTouchStart: true,
  userAgentDataMobile: true,
  viewportWidth: 390,
  viewportHeight: 844,
  devicePixelRatio: 3,
  deviceMemoryGb: 6,
  hardwareConcurrency: 6,
  gpuRenderer: "Apple GPU",
  gpuTier: "mobile",
  screenPixelCount: 390 * 844 * 9,
  ...over,
});

test("desktop RTX stays Ultra even with a touchscreen; phones recommend Mobile", () => {
  const desktop = quality.classifyDevice(desktopSignals({ maxTouchPoints: 10, hasTouchStart: true }));
  assert.equal(desktop.isMobile, false);
  assert.equal(desktop.recommendedPreset, "ultra");
  assert.equal(quality.classifyDevice(phoneSignals()).recommendedPreset, "mobile");
  assert.equal(quality.resolveQualityPreset("ultra", phoneSignals()), "ultra");
  assert.equal(quality.resolveQualityPreset("mobile", desktopSignals()), "mobile");
});

test("software renderers, weak desktops, and power-saving step the Auto preset down", () => {
  assert.equal(quality.classifyDevice(desktopSignals({ gpuRenderer: "Google SwiftShader", gpuTier: "software" })).recommendedPreset, "low");
  assert.equal(quality.classifyDevice(desktopSignals({ deviceMemoryGb: 4, hardwareConcurrency: 2 })).recommendedPreset, "low");
  const saved = quality.classifyDevice(desktopSignals({ powerSaving: true }));
  assert.notEqual(saved.recommendedPreset, "ultra");
});

test("GPU tier classification covers WebGL/WebGPU renderer strings", () => {
  assert.equal(quality.classifyGpuTier("Google SwiftShader"), "software");
  assert.equal(quality.classifyGpuTier("Adreno (TM) 740"), "mobile");
  assert.equal(quality.classifyGpuTier("ANGLE (NVIDIA, NVIDIA GeForce RTX 4090)"), "discrete");
  assert.equal(quality.classifyGpuTier("Intel Iris Xe"), "integrated");
});

test("override persistence rejects invalid payloads and settled level round-trips", () => {
  const map = new Map();
  const store = { getItem: (k) => map.get(k) ?? null, setItem: (k, v) => void map.set(k, v) };
  assert.equal(quality.loadQualityOverride("test.q", store), "auto");
  assert.equal(quality.saveQualityOverride("test.q", "mobile", store), true);
  assert.equal(quality.loadQualityOverride("test.q", store), "mobile");
  assert.equal(quality.parseQualityOverride("standard"), "medium");
  assert.equal(quality.parseQualityOverride('{"version":1,"override":"high"}'), "high");
  assert.equal(quality.parseQualityOverride('{"version":1,"override":"bogus"}'), "auto");
  assert.equal(quality.parseQualityOverride('{"version":1,"override":"low","extra":1}'), "auto");
  assert.equal(quality.saveSettledQuality("test.s", { preset: "high", pixelRatio: 1.25, trim: 1 }, store), true);
  assert.deepEqual(quality.loadSettledQuality("test.s", store), { preset: "high", pixelRatio: 1.25, trim: 1 });
});

test("ResolutionGovernor uses hysteresis and ignores outlier frames", () => {
  const gov = new quality.ResolutionGovernor({
    basePixelRatio: 3,
    maxPixelRatio: 1.5,
    minPixelRatio: 0.75,
    downHoldSec: 0.4,
    upHoldSec: 1.0,
    cooldownSec: 0.5,
    warmupSec: 0,
  });
  assert.equal(gov.pixelRatio, 1.5);
  assert.equal(gov.step(1.2).changed, false);
  let dropped = 0;
  for (let i = 0; i < 40; i++) {
    if (gov.step(0.033).direction === "down") dropped++;
  }
  assert.ok(dropped >= 1);
  const low = gov.pixelRatio;
  for (let i = 0; i < 10; i++) gov.step(0.012);
  assert.equal(gov.pixelRatio, low);
  for (let i = 0; i < 400; i++) gov.step(0.01);
  assert.equal(gov.pixelRatio, 1.5);
});

test("QualityGovernor keeps viewmodels at LOD0 and exposes Auto/Mobile/Low/Medium/High/Ultra labels", () => {
  const gov = new quality.QualityGovernor({ preset: "ultra", devicePixelRatio: 1 });
  const snap = gov.snapshot();
  assert.equal(snap.viewmodelLod, 0);
  assert.equal(quality.VIEWMODEL_LOD, 0);
  assert.deepEqual(quality.QUALITY_OVERRIDES, ["auto", "mobile", "low", "medium", "high", "ultra"]);
  assert.equal(quality.QUALITY_OVERRIDE_LABELS.auto, "Auto");
  assert.equal(quality.MOBILE_PRESET.maxPixelRatio, 1.5);
  assert.equal(quality.effectivePixelRatio(3, quality.MOBILE_PRESET), 1.5);
});
