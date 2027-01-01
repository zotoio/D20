#!/usr/bin/env node
/**
 * Headless TreeGen Studio GLB export with mesh LODs.
 *
 * Pins SamG-Coder/ProcThreeTree at commit 0a246aff3b4439c457edbe6ea6d10490749690b3
 * (package version 2.33.1). Clones into a cache directory; never vendors the
 * upstream tree into this plugin.
 *
 * Usage:
 *   node export_glb.mjs --out <dir> [--profile game|mobile|full] [--species NAME] [--seed N] [--rock]
 *   node export_glb.mjs --samples --out docs/examples/treegen
 *   node export_glb.mjs --help
 */
import { spawnSync } from "node:child_process";
import { createServer } from "node:http";
import {
  existsSync,
  mkdirSync,
  readFileSync,
  writeFileSync,
  statSync,
} from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { homedir } from "node:os";
import { assertBudget, compressGlb, TEXTURE_BUDGET } from "./compress_glb.mjs";

const PIN = "0a246aff3b4439c457edbe6ea6d10490749690b3";
const REPO = "https://github.com/SamG-Coder/ProcThreeTree.git";
const VERSION = "2.33.1";

const SAMPLES = [
  {
    id: "aegis-coconut-palm",
    species: "Coconut Palm",
    seed: 7,
    rock: false,
    kind: "tree",
    biome: "Aegis Island tropical coast",
  },
  {
    id: "highland-western-gorse",
    species: "Western Gorse",
    seed: 11,
    rock: false,
    kind: "shrub",
    biome: "Highland heath shrub",
  },
  {
    id: "highland-granite-boulder",
    species: "Granite Boulder",
    seed: 3,
    rock: true,
    kind: "rock",
    biome: "Highland rock dressing",
  },
];

function usage(code = 0) {
  const text = `Usage: node export_glb.mjs --out <dir> [options]
       node export_glb.mjs --samples --out <dir>

Options:
  --species NAME     TreeGen species or rock preset (default: Coconut Palm)
  --seed N           Integer seed (default: 7)
  --rock             Treat --species as a rock preset
  --profile NAME     full | game | mobile (default: game)
  --count N          Mesh LOD count, 1-4 (default: 3)
  --resolution N     Texture size (default: 512)
  --samples          Export the three D20 proof assets
  --cache DIR        Checkout cache (default: ~/.cache/d20-treegen)
  --skip-preview     Do not write PNG previews
  --kind NAME        tree | shrub | rock | grass (triangle budget class)
  --help             Show this help
`;
  process.stdout.write(text);
  process.exit(code);
}

function parseArgs(argv) {
  const opts = {
    out: null,
    species: "Coconut Palm",
    seed: 7,
    rock: false,
    profile: "game",
    count: 3,
    resolution: 512,
    samples: false,
    cache: path.join(homedir(), ".cache", "d20-treegen"),
    preview: true,
    kind: null,
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--help" || a === "-h") usage(0);
    else if (a === "--samples") opts.samples = true;
    else if (a === "--rock") opts.rock = true;
    else if (a === "--skip-preview") opts.preview = false;
    else if (a === "--out") opts.out = argv[++i];
    else if (a === "--species") opts.species = argv[++i];
    else if (a === "--seed") opts.seed = Number(argv[++i]);
    else if (a === "--profile") opts.profile = argv[++i];
    else if (a === "--count") opts.count = Number(argv[++i]);
    else if (a === "--resolution") opts.resolution = Number(argv[++i]);
    else if (a === "--cache") opts.cache = argv[++i];
    else if (a === "--kind") opts.kind = argv[++i];
    else {
      console.error(`Unknown argument: ${a}`);
      usage(2);
    }
  }
  if (!opts.out) {
    console.error("--out is required");
    usage(2);
  }
  if (!["full", "game", "mobile"].includes(opts.profile)) {
    console.error("profile must be full, game or mobile");
    process.exit(2);
  }
  opts.out = path.resolve(opts.out);
  opts.cache = path.resolve(opts.cache);
  if (opts.kind && !["tree", "shrub", "rock", "grass"].includes(opts.kind)) {
    console.error("kind must be tree, shrub, rock or grass");
    process.exit(2);
  }
  return opts;
}

function kindOf(job) {
  if (job.kind) return job.kind;
  if (job.rock) return "rock";
  const name = `${job.species}`.toLowerCase();
  if (/(grass|fern|sedge|reed)/.test(name)) return "grass";
  if (/(gorse|bush|shrub|hibiscus|heather)/.test(name)) return "shrub";
  return "tree";
}

async function compressExported(dir, stats, job, cache) {
  const kind = kindOf(job);
  const compressed = [];
  for (const file of stats.files.filter((f) => f.name.endsWith(".glb"))) {
    const src = path.join(dir, file.name);
    const beforeBytes = file.bytes;
    const beforeTris = file.triangles;
    const tmp = `${src}.compressing.glb`;
    const report = await compressGlb(src, tmp, {
      profile: stats.profile,
      cache,
      maxTexture: TEXTURE_BUDGET[stats.profile] ?? 512,
    });
    const lod = Number(file.name.match(/LOD(\d+)/)?.[1] ?? 0);
    assertBudget({ profile: stats.profile, kind, lod, triangles: report.triangles, file: file.name });
    const { renameSync } = await import("node:fs");
    renameSync(tmp, src);
    compressed.push({
      name: file.name,
      lod,
      triangles: report.triangles,
      beforeBytes,
      afterBytes: report.afterBytes,
      beforeTriangles: beforeTris,
      atlasSlots: report.atlasSlots,
      textures: report.textures,
    });
    file.bytes = report.afterBytes;
    file.triangles = report.triangles;
  }
  stats.kind = kind;
  stats.compression = {
    geometry: "draco",
    albedo: "ktx2-etc1s",
    normalAndOrm: "ktx2-uastc",
    maxTexture: TEXTURE_BUDGET[stats.profile] ?? 512,
    lods: compressed,
  };
  stats.lod0Triangles = compressed.find((item) => item.lod === 0)?.triangles ?? stats.lod0Triangles;
  writeFileSync(path.join(dir, "stats.json"), JSON.stringify(stats, null, 2) + "\n");
  writeFileSync(path.join(dir, "compression.json"), JSON.stringify(stats.compression, null, 2) + "\n");
}

function run(cmd, args, cwd) {
  const result = spawnSync(cmd, args, { cwd, stdio: "inherit" });
  if (result.status !== 0) {
    throw new Error(`${cmd} ${args.join(" ")} failed with ${result.status}`);
  }
}

function ensureCheckout(cache) {
  mkdirSync(cache, { recursive: true });
  const root = path.join(cache, PIN);
  if (!existsSync(path.join(root, "package.json"))) {
    run("git", ["clone", "--filter=blob:none", REPO, root]);
  }
  run("git", ["fetch", "--tags", "--force"], root);
  run("git", ["checkout", "--detach", PIN], root);
  const head = spawnSync("git", ["rev-parse", "HEAD"], { cwd: root, encoding: "utf8" });
  if (head.stdout.trim() !== PIN) {
    throw new Error(`checkout HEAD ${head.stdout.trim()} does not match pin ${PIN}`);
  }
  if (!existsSync(path.join(root, "node_modules", "three"))) {
    // TreeGen ships package-lock.json. Import it so the audited versions stay pinned.
    if (!existsSync(path.join(root, "pnpm-lock.yaml"))) {
      run("pnpm", ["import"], root);
    }
    run("pnpm", ["install", "--frozen-lockfile"], root);
  }
  return root;
}

async function bundleBrowser(root, cache, name, source) {
  const esbuild = path.join(root, "node_modules", "esbuild", "bin", "esbuild");
  if (!existsSync(esbuild)) run("pnpm", ["rebuild", "esbuild"], root);
  const entry = path.join(root, `.d20-${name}-entry.js`);
  const outfile = path.join(cache, `${name}.js`);
  writeFileSync(entry, source);
  run(esbuild, [entry, "--bundle", "--format=esm", `--outfile=${outfile}`, "--loader:.glsl=text", "--loader:.css=empty"], root);
  return outfile;
}

function contentType(file) {
  if (file.endsWith(".js") || file.endsWith(".mjs")) return "text/javascript; charset=utf-8";
  if (file.endsWith(".json")) return "application/json";
  if (file.endsWith(".html")) return "text/html; charset=utf-8";
  if (file.endsWith(".css")) return "text/css";
  if (file.endsWith(".wasm")) return "application/wasm";
  if (file.endsWith(".png")) return "image/png";
  if (file.endsWith(".glb")) return "model/gltf-binary";
  return "application/octet-stream";
}

function exportPage() {
  return `<!doctype html>
<html>
<head><meta charset="utf-8"></head>
<body>
<script type="module" src="/bundle/export.js"></script>
</body>
</html>`;
}

function exportEntry() {
  return `
import { createTree, createRock, createMeshLOD, planTreeLODs } from "./src/index.js";
import { glb, lodBundle } from "./editor/export.js";
import { unzipSync } from "fflate";
import * as THREE from "three";

function trianglesOf(model) {
  if (model.stats?.triangles) return model.stats.triangles;
  let n = 0;
  model.traverse((obj) => {
    const g = obj.geometry;
    if (!g) return;
    n += g.index ? g.index.count / 3 : (g.attributes.position?.count ?? 0) / 3;
  });
  return Math.round(n);
}

function windInfo(model) {
  let wind = false;
  model.traverse((obj) => {
    const g = obj.geometry;
    if (!g) return;
    if (g.attributes.wind || g.attributes.leafWeight || g.attributes.windWeight) wind = true;
    if (obj.material?.userData?.wind) wind = true;
  });
  return wind || typeof model.updateWind === "function";
}

window.__exportAsset = async (job) => {
  const recipe = {
    species: job.species,
    seed: job.seed,
    detail: job.profile === "full" ? "balanced" : "balanced",
    resolution: job.resolution,
  };
  const tree = job.rock ? createRock(recipe) : createTree(recipe);
  const plan = planTreeLODs(tree, { profile: job.profile, count: job.count, system: "none" });
  const canvas = document.createElement("canvas");
  canvas.width = 64;
  canvas.height = 64;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: true });
  const bundle = unzipSync(await lodBundle(renderer, tree, null, {
    profile: job.profile,
    count: job.count,
    system: "none",
    format: "glb",
    collision: job.rock ? "none" : "trunk",
  }));
  const files = {};
  for (const [name, bytes] of Object.entries(bundle)) {
    const copy = bytes instanceof Uint8Array ? bytes : new Uint8Array(bytes);
    const posted = await fetch("/upload/" + encodeURIComponent(job.id) + "/" + encodeURIComponent(name), {
      method: "POST",
      body: copy,
    });
    if (!posted.ok) throw new Error("upload failed for " + name);
    files[name] = copy.byteLength;
  }
  const lod0 = plan.levels[0].factor === 1 ? tree : createMeshLOD(tree, plan.levels[0].factor);
  const levels = plan.levels.map((level) => ({
    level: level.level,
    factor: level.factor,
    triangles: level.triangles ?? trianglesOf(level.factor === 1 ? tree : createMeshLOD(tree, level.factor)),
    below: level.below ?? null,
  }));
  const result = {
    species: job.species,
    seed: job.seed,
    profile: job.profile,
    sourceTriangles: tree.stats.triangles,
    lod0Triangles: trianglesOf(lod0),
    wind: windInfo(tree),
    levels,
    files,
  };
  tree.dispose();
  renderer.dispose();
  return result;
};
window.__ready = true;
`;
}

function previewPage() {
  return `<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <style>html,body{margin:0;background:#8fb7c9;}</style>
</head>
<body>
<script type="module" src="/bundle/preview.js"></script>
</body>
</html>`;
}

function previewEntry() {
  return `
import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";


window.__preview = async (url) => {
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(768, 768);
  renderer.setPixelRatio(1);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x8fb7c9);
  const camera = new THREE.PerspectiveCamera(35, 1, 0.05, 200);
  scene.add(new THREE.HemisphereLight(0xf2f6ff, 0x3d4a32, 1.1));
  const sun = new THREE.DirectionalLight(0xfff1d0, 1.6);
  sun.position.set(4, 8, 5);
  scene.add(sun);
  const gltf = await new GLTFLoader().loadAsync(url);
  const root = gltf.scene;
  scene.add(root);
  const box = new THREE.Box3().setFromObject(root);
  const size = box.getSize(new THREE.Vector3());
  const center = box.getCenter(new THREE.Vector3());
  const radius = Math.max(size.x, size.y, size.z) * 0.7;
  camera.position.set(center.x + radius * 1.4, center.y + radius * 0.55, center.z + radius * 1.6);
  camera.lookAt(center);
  renderer.render(scene, camera);
  return renderer.domElement.toDataURL("image/png");
};
window.__ready = true;
`;
}

async function loadPlaywright(root) {
  const pw = path.join(root, "node_modules", "playwright-core", "index.mjs");
  if (!existsSync(pw)) throw new Error("playwright-core missing from TreeGen checkout");
  return import(pathToFileURL(pw).href);
}

function glbTriangles(buf) {
  if (buf.toString("ascii", 0, 4) !== "glTF") return null;
  const jsonLen = buf.readUInt32LE(12);
  const json = JSON.parse(buf.subarray(20, 20 + jsonLen).toString("utf8"));
  let tris = 0;
  for (const mesh of json.meshes ?? []) {
    for (const prim of mesh.primitives ?? []) {
      const acc = prim.indices != null ? json.accessors[prim.indices] : json.accessors[prim.attributes.POSITION];
      if (acc) tris += acc.count / 3;
    }
  }
  return Math.round(tris);
}

async function exportOne(page, origin, job, outDir, preview) {
  const result = await page.evaluate(async (payload) => window.__exportAsset(payload), job);
  const dir = path.join(outDir, job.id ?? job.species.replaceAll(" ", "-").toLowerCase());
  mkdirSync(dir, { recursive: true });
  const written = [];
  for (const name of Object.keys(result.files)) {
    const dest = path.join(dir, name);
    const buf = readFileSync(dest);
    written.push({ name, bytes: buf.length, triangles: name.endsWith(".glb") ? glbTriangles(buf) : null });
  }
  const singlePath = path.join(dir, "LOD0.glb");
  const singleBuf = readFileSync(singlePath);
  const stats = {
    id: job.id ?? path.basename(dir),
    species: result.species,
    seed: result.seed,
    profile: result.profile,
    biome: job.biome ?? null,
    pin: PIN,
    version: VERSION,
    sourceTriangles: result.sourceTriangles,
    lod0Triangles: glbTriangles(singleBuf),
    wind: result.wind,
    levels: result.levels,
    files: written,
  };
  writeFileSync(path.join(dir, "stats.json"), JSON.stringify(stats, null, 2) + "\n");
  return { dir, stats, singlePath };
}

async function renderPreview(browser, origin, glbUrlPath, pngPath) {
  const page = await browser.newPage({ viewport: { width: 768, height: 768 } });
  await page.goto(`${origin}/preview.html`, { waitUntil: "networkidle" });
  await page.waitForFunction(() => window.__ready === true);
  const dataUrl = await page.evaluate(async (url) => window.__preview(url), glbUrlPath);
  const b64 = dataUrl.split(",")[1];
  writeFileSync(pngPath, Buffer.from(b64, "base64"));
  await page.close();
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  const outDir = opts.out;
  mkdirSync(outDir, { recursive: true });
  const root = ensureCheckout(opts.cache);
  const exportBundle = await bundleBrowser(root, opts.cache, "export", exportEntry());
  const previewBundle = await bundleBrowser(root, opts.cache, "preview", previewEntry());
  const jobs = opts.samples
    ? SAMPLES.map((s) => ({ ...s, profile: opts.profile, count: opts.count, resolution: opts.resolution }))
    : [{
        id: opts.species.replaceAll(" ", "-").toLowerCase(),
        species: opts.species,
        seed: opts.seed,
        rock: opts.rock,
        profile: opts.profile,
        count: opts.count,
        resolution: opts.resolution,
        kind: opts.kind,
      }];

  const pages = {
    "/export.html": exportPage,
    "/preview.html": previewPage,
  };
  // Serve both the TreeGen checkout and the output directory.
  const { createServer } = await import("node:http");
  const server = createServer(async (req, res) => {
    const url = new URL(req.url ?? "/", "http://127.0.0.1");
    if (req.method === "POST" && url.pathname.startsWith("/upload/")) {
      const parts = url.pathname.slice("/upload/".length).split("/").map(decodeURIComponent);
      if (parts.length !== 2 || parts.some((p) => p.includes("..") || p.includes("/") || p.includes("\\"))) {
        res.writeHead(400);
        res.end("bad path");
        return;
      }
      const dest = path.join(outDir, parts[0], parts[1]);
      if (!dest.startsWith(outDir + path.sep)) {
        res.writeHead(403);
        res.end("forbidden");
        return;
      }
      const chunks = [];
      for await (const chunk of req) chunks.push(chunk);
      mkdirSync(path.dirname(dest), { recursive: true });
      writeFileSync(dest, Buffer.concat(chunks));
      res.writeHead(200);
      res.end("ok");
      return;
    }
    if (pages[url.pathname]) {
      res.writeHead(200, { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" });
      res.end(pages[url.pathname]());
      return;
    }
    if (url.pathname === "/bundle/export.js" || url.pathname === "/bundle/preview.js") {
      res.writeHead(200, { "Content-Type": "text/javascript; charset=utf-8", "Cache-Control": "no-store" });
      res.end(readFileSync(url.pathname.endsWith("preview.js") ? previewBundle : exportBundle));
      return;
    }
    let file;
    if (url.pathname.startsWith("/out/")) {
      file = path.resolve(outDir, decodeURIComponent(url.pathname.slice("/out/".length)));
      if (!file.startsWith(outDir + path.sep) && file !== outDir) {
        res.writeHead(403);
        res.end("forbidden");
        return;
      }
    } else {
      const rel = decodeURIComponent(url.pathname).replace(/^\/+/, "");
      file = path.resolve(root, rel);
      if (!file.startsWith(root + path.sep) && file !== root) {
        res.writeHead(403);
        res.end("forbidden");
        return;
      }
    }
    if (!existsSync(file) || !statSync(file).isFile()) {
      console.error("404", url.pathname);
      res.writeHead(404);
      res.end("missing");
      return;
    }
    res.writeHead(200, { "Content-Type": contentType(file), "Cache-Control": "no-store" });
    res.end(readFileSync(file));
  });
  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
  const origin = `http://127.0.0.1:${server.address().port}`;

  const playwright = await loadPlaywright(root);
  const chrome = process.env.CHROME || "/usr/bin/google-chrome";
  const browser = await playwright.chromium.launch({
    executablePath: chrome,
    headless: true,
    args: [
      "--disable-dev-shm-usage",
      "--enable-unsafe-swiftshader",
      "--use-angle=swiftshader",
      "--no-first-run",
      "--disable-extensions",
    ],
  });
  const summary = [];
  try {
    for (const job of jobs) {
      const page = await browser.newPage();
      page.on("pageerror", (err) => console.error("pageerror", err));
      page.on("console", (msg) => {
        if (msg.type() === "error") console.error("console", msg.text());
      });
      await page.goto(`${origin}/export.html`, { waitUntil: "networkidle" });
      await page.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
      const exported = await exportOne(page, origin, job, outDir, false);
      await page.close();
      if (opts.preview) {
        const rel = `/out/${path.relative(outDir, exported.singlePath).split(path.sep).join("/")}`;
        const png = path.join(exported.dir, "preview.png");
        await renderPreview(browser, origin, rel, png);
        exported.stats.preview = "preview.png";
        writeFileSync(path.join(exported.dir, "stats.json"), JSON.stringify(exported.stats, null, 2) + "\n");
      }
      await compressExported(exported.dir, exported.stats, job, opts.cache);
      summary.push(exported.stats);
      console.log(JSON.stringify({
        id: exported.stats.id,
        lod0Triangles: exported.stats.lod0Triangles,
        files: exported.stats.compression.lods.map((f) => ({ name: f.name, beforeBytes: f.beforeBytes, afterBytes: f.afterBytes, triangles: f.triangles })),
      }));
    }
  } finally {
    await browser.close();
    server.close();
  }
  writeFileSync(path.join(outDir, "summary.json"), JSON.stringify({ pin: PIN, version: VERSION, assets: summary }, null, 2) + "\n");
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
