#!/usr/bin/env node
/**
 * Mandatory TreeGen GLB compression.
 *
 * Geometry: Draco (KHR_draco_mesh_compression). D20 games already enable Draco
 * through configureGlbDecoders({ dracoDecoderPath }).
 * Textures: KTX2 via toktx. Albedo uses ETC1S. Normals and ORM use UASTC.
 * Also dedupes, prunes, welds, resizes to the tier texture budget, and atlases
 * textures whose UVs stay inside 0-1. Tiled bark maps stay separate so REPEAT
 * sampling is preserved. Multi-map materials share one atlas layout, and UVs
 * are transformed once.
 *
 * Pins:
 *   @gltf-transform/core, extensions, functions 4.5.1
 *   draco3dgltf 1.5.7
 *   pngjs 7.0.0
 *   KTX-Software 4.4.2 toktx (linux x86_64 tarball sha256 a8781bad...)
 */
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import {
  copyFileSync,
  existsSync,
  mkdirSync,
  mkdtempSync,
  readFileSync,
  rmSync,
  writeFileSync,
} from "node:fs";
import { homedir, tmpdir } from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const TOOLCHAIN = path.resolve(HERE, "..", "toolchain");
const KTX_VERSION = "4.4.2";
const KTX_SHA256 = "a8781bad05f9624edbf910b7f258cd0a4ba7d3e63b49ecc0a0ab440bf6a0a245";
const KTX_URL = `https://github.com/KhronosGroup/KTX-Software/releases/download/v${KTX_VERSION}/KTX-Software-${KTX_VERSION}-Linux-x86_64.tar.bz2`;

export const TEXTURE_BUDGET = { full: 1024, game: 512, mobile: 256 };

export const TRI_BUDGET = {
  game: { tree: 30000, shrub: 30000, rock: 5000, grass: 30000 },
  mobile: { tree: 6000, shrub: 10000, rock: 1000, grass: 10000 },
  full: { tree: 30000, shrub: 30000, rock: 5000, grass: 30000 },
};

function run(cmd, args, opts = {}) {
  const result = spawnSync(cmd, args, { encoding: "utf8", ...opts });
  if (result.status !== 0) {
    throw new Error(`${cmd} ${args.join(" ")} failed: ${result.stderr || result.stdout || result.status}`);
  }
  return result;
}

function sha256(file) {
  return createHash("sha256").update(readFileSync(file)).digest("hex");
}

export function ensureToolchain(cacheRoot = path.join(homedir(), ".cache", "d20-treegen")) {
  const dir = path.join(cacheRoot, "compress-toolchain");
  mkdirSync(dir, { recursive: true });
  for (const name of ["package.json", "pnpm-lock.yaml"]) {
    const src = path.join(TOOLCHAIN, name);
    const dest = path.join(dir, name);
    if (!existsSync(dest) || readFileSync(src, "utf8") !== readFileSync(dest, "utf8")) {
      copyFileSync(src, dest);
    }
  }
  if (!existsSync(path.join(dir, "node_modules", "@gltf-transform", "core"))) {
    run("pnpm", ["install", "--frozen-lockfile"], { cwd: dir, stdio: "inherit" });
  }
  const ktxRoot = path.join(cacheRoot, `ktx-${KTX_VERSION}`);
  const toktx = path.join(ktxRoot, "bin", "toktx");
  if (!existsSync(toktx)) {
    mkdirSync(ktxRoot, { recursive: true });
    const archive = path.join(ktxRoot, "KTX-Software.tar.bz2");
    run("curl", ["-fsSL", "-o", archive, KTX_URL], { stdio: "inherit" });
    const digest = sha256(archive);
    if (digest !== KTX_SHA256) {
      throw new Error(`KTX-Software tarball sha256 mismatch: ${digest}`);
    }
    run("tar", ["-xjf", archive, "-C", ktxRoot, "--strip-components=1"], { stdio: "inherit" });
  }
  if (!existsSync(toktx)) throw new Error(`toktx missing at ${toktx}`);
  return { dir, toktx };
}

async function loadModules(toolchainDir) {
  const req = (name) => import(pathToFileURL(path.join(toolchainDir, "node_modules", name, "dist", "index.js")).href).catch(() =>
    import(pathToFileURL(path.join(toolchainDir, "node_modules", name)).href),
  );
  const core = await import(pathToFileURL(path.join(toolchainDir, "node_modules/@gltf-transform/core/dist/index.js")).href);
  const extensions = await import(pathToFileURL(path.join(toolchainDir, "node_modules/@gltf-transform/extensions/dist/index.js")).href);
  const functions = await import(pathToFileURL(path.join(toolchainDir, "node_modules/@gltf-transform/functions/dist/index.js")).href);
  const draco3d = (await import(pathToFileURL(path.join(toolchainDir, "node_modules/draco3dgltf/draco3dgltf.js")).href)).default
    ?? (await import(pathToFileURL(path.join(toolchainDir, "node_modules/draco3dgltf/draco3dgltf.js")).href));
  const png = await import(pathToFileURL(path.join(toolchainDir, "node_modules/pngjs/lib/png.js")).href);
  return { core, extensions, functions, draco3d, PNG: png.PNG ?? png.default?.PNG, req };
}

function textureSlots(texture) {
  const slots = new Set();
  for (const parent of texture.listParents()) {
    if (parent.propertyType !== "Material") continue;
    const mat = parent;
    if (mat.getBaseColorTexture() === texture) slots.add("baseColorTexture");
    if (mat.getNormalTexture() === texture) slots.add("normalTexture");
    if (mat.getMetallicRoughnessTexture() === texture) slots.add("metallicRoughnessTexture");
    if (mat.getOcclusionTexture() === texture) slots.add("occlusionTexture");
    if (mat.getEmissiveTexture() === texture) slots.add("emissiveTexture");
  }
  return slots;
}

function encodingFor(slots) {
  const data = [...slots].some((slot) => slot === "normalTexture" || slot === "metallicRoughnessTexture" || slot === "occlusionTexture");
  const color = [...slots].some((slot) => slot === "baseColorTexture" || slot === "emissiveTexture");
  if (data && !color) return "uastc";
  return "etc1s";
}

function decodePng(PNG, bytes) {
  return PNG.sync.read(Buffer.from(bytes));
}

function encodePng(PNG, image) {
  return PNG.sync.write(image);
}

const ATLAS_SLOTS = [
  ["baseColorTexture", (mat) => mat.getBaseColorTexture(), (mat, tex) => mat.setBaseColorTexture(tex), (mat) => mat.getBaseColorTextureInfo()],
  ["normalTexture", (mat) => mat.getNormalTexture(), (mat, tex) => mat.setNormalTexture(tex), (mat) => mat.getNormalTextureInfo()],
  ["metallicRoughnessTexture", (mat) => mat.getMetallicRoughnessTexture(), (mat, tex) => mat.setMetallicRoughnessTexture(tex), (mat) => mat.getMetallicRoughnessTextureInfo()],
  ["occlusionTexture", (mat) => mat.getOcclusionTexture(), (mat, tex) => mat.setOcclusionTexture(tex), (mat) => mat.getOcclusionTextureInfo()],
  ["emissiveTexture", (mat) => mat.getEmissiveTexture(), (mat, tex) => mat.setEmissiveTexture(tex), (mat) => mat.getEmissiveTextureInfo()],
];

function materialTextures(mat) {
  return ATLAS_SLOTS.map(([, get]) => get(mat)).filter(Boolean);
}

function sampledTexCoord(mat) {
  for (const [, , , infoOf] of ATLAS_SLOTS) {
    const info = infoOf(mat);
    if (info) return info.getTexCoord();
  }
  return 0;
}

function uvOutsideUnit(uv) {
  const sample = [0, 0];
  for (let i = 0; i < uv.getCount(); i++) {
    uv.getElement(i, sample);
    if (sample[0] < -0.001 || sample[0] > 1.001 || sample[1] < -0.001 || sample[1] > 1.001) return true;
  }
  return false;
}

function textureHasTiledUvs(doc, texture) {
  for (const mesh of doc.getRoot().listMeshes()) {
    for (const prim of mesh.listPrimitives()) {
      const mat = prim.getMaterial();
      if (!mat || !materialTextures(mat).includes(texture)) continue;
      const uv = prim.getAttribute(`TEXCOORD_${sampledTexCoord(mat)}`);
      if (uv && uvOutsideUnit(uv)) return true;
    }
  }
  return false;
}

function floatUv(doc, prim, uv) {
  if (!uv.getNormalized() && uv.getComponentType() === 5126) return uv;
  const sample = [0, 0];
  const array = new Float32Array(uv.getCount() * 2);
  for (let i = 0; i < uv.getCount(); i++) {
    uv.getElement(i, sample);
    array[i * 2] = sample[0];
    array[i * 2 + 1] = sample[1];
  }
  const next = doc.createAccessor().setType("VEC2").setArray(array);
  prim.setAttribute("TEXCOORD_0", next);
  return next;
}

function blitScaled(dst, dstW, src, srcW, srcH, dx, dy, dw, dh) {
  for (let y = 0; y < dh; y++) {
    const sy = Math.min(srcH - 1, Math.floor((y + 0.5) * srcH / dh));
    for (let x = 0; x < dw; x++) {
      const sx = Math.min(srcW - 1, Math.floor((x + 0.5) * srcW / dw));
      const si = (sy * srcW + sx) * 4;
      const di = ((dy + y) * dstW + dx + x) * 4;
      dst[di] = src[si];
      dst[di + 1] = src[si + 1];
      dst[di + 2] = src[si + 2];
      dst[di + 3] = src[si + 3];
    }
  }
}

function clampAtlas(info) {
  if (!info) return;
  info.setWrapS(33071);
  info.setWrapT(33071);
}

/** Atlas only non-tiled maps, with one shared layout and a single UV transform. */
function atlasSafe(doc, PNG) {
  const atlasable = new Set(
    doc.getRoot().listTextures().filter((tex) => tex.getMimeType() === "image/png" && !textureHasTiledUvs(doc, tex)),
  );
  const materials = doc.getRoot().listMaterials().filter((mat) => {
    const textures = materialTextures(mat);
    return textures.length > 0 && textures.every((tex) => atlasable.has(tex));
  });
  if (materials.length < 2) return [];

  const tiles = materials.map((mat) => {
    const maps = {};
    let w = 1;
    let h = 1;
    for (const [slot, get] of ATLAS_SLOTS) {
      const tex = get(mat);
      if (!tex) continue;
      const png = decodePng(PNG, tex.getImage());
      maps[slot] = png;
      w = Math.max(w, png.width);
      h = Math.max(h, png.height);
    }
    return { mat, maps, w, h };
  });

  let candidates = tiles;
  let atlasSlots = new Set();
  for (;;) {
    atlasSlots = new Set(
      ATLAS_SLOTS.filter(([, get]) => candidates.filter((tile) => get(tile.mat)).length >= 2).map(([slot]) => slot),
    );
    const next = candidates.filter((tile) =>
      ATLAS_SLOTS.every(([slot, get]) => !get(tile.mat) || atlasSlots.has(slot)),
    );
    if (next.length === candidates.length) break;
    candidates = next;
  }
  if (candidates.length < 2) return [];

  const pad = 4;
  const width = Math.min(2048, Math.max(...candidates.map((tile) => tile.w), 4));
  let x = 0;
  let y = 0;
  let rowH = 0;
  let atlasH = 0;
  const ready = [];
  for (const tile of [...candidates].sort((a, b) => b.h - a.h)) {
    if (x > 0 && x + tile.w + pad > width) {
      x = 0;
      y += rowH + pad;
      rowH = 0;
    }
    ready.push({ ...tile, x, y });
    x += tile.w + pad;
    rowH = Math.max(rowH, tile.h);
    atlasH = Math.max(atlasH, y + tile.h);
  }
  const atlasWidth = Math.ceil(Math.max(width, ...ready.map((tile) => tile.x + tile.w)) / 4) * 4;
  const atlasHeight = Math.ceil(atlasH / 4) * 4;
  const byMat = new Map(ready.map((tile) => [tile.mat, tile]));
  const report = [];

  for (const [slot, get, set, infoOf] of ATLAS_SLOTS) {
    if (!atlasSlots.has(slot)) continue;
    const users = ready.filter((tile) => get(tile.mat));
    if (users.length < 2) continue;
    const atlas = new PNG({ width: atlasWidth, height: atlasHeight });
    atlas.data.fill(0);
    for (const tile of users) {
      const png = tile.maps[slot];
      blitScaled(atlas.data, atlasWidth, png.data, png.width, png.height, tile.x, tile.y, tile.w, tile.h);
    }
    const atlasTex = doc.createTexture(`${slot}-atlas`).setMimeType("image/png").setImage(encodePng(PNG, atlas));
    for (const tile of users) {
      set(tile.mat, atlasTex);
      clampAtlas(infoOf(tile.mat));
    }
    report.push({ slot, textures: users.length });
  }

  for (const mesh of doc.getRoot().listMeshes()) {
    for (const prim of mesh.listPrimitives()) {
      const tile = byMat.get(prim.getMaterial());
      if (!tile) continue;
      const source = prim.getAttribute("TEXCOORD_0");
      if (!source) continue;
      const uv = floatUv(doc, prim, source);
      const sample = [0, 0];
      for (let i = 0; i < uv.getCount(); i++) {
        uv.getElement(i, sample);
        uv.setElement(i, [
          (tile.x + sample[0] * tile.w) / atlasWidth,
          (tile.y + sample[1] * tile.h) / atlasHeight,
        ]);
      }
    }
  }

  const kept = new Set(doc.getRoot().listMaterials().flatMap((mat) => materialTextures(mat)));
  for (const tex of atlasable) {
    if (!kept.has(tex) && tex.listParents().length <= 1) tex.dispose();
  }
  return report;
}

function encodeTextures(doc, toktx, workDir, KHRTextureBasisu) {
  doc.createExtension(KHRTextureBasisu).setRequired(true);
  const report = [];
  let index = 0;
  for (const texture of doc.getRoot().listTextures()) {
    if (texture.getMimeType() === "image/ktx2") continue;
    if (texture.getMimeType() !== "image/png") {
      throw new Error(`Texture ${index} is ${texture.getMimeType()}; compression expects PNG before KTX2`);
    }
    const slots = textureSlots(texture);
    const mode = encodingFor(slots);
    const src = path.join(workDir, `tex-${index}.png`);
    const dst = path.join(workDir, `tex-${index}.ktx2`);
    writeFileSync(src, Buffer.from(texture.getImage()));
    const args = ["--t2", "--genmipmap", "--encode", mode];
    if (mode === "etc1s") args.push("--qlevel", "128", "--clevel", "1");
    else args.push("--uastc_quality", "2", "--zcmp", "18");
    if (![...slots].some((slot) => slot === "baseColorTexture" || slot === "emissiveTexture")) {
      args.push("--assign_oetf", "linear");
    } else {
      args.push("--assign_oetf", "srgb");
    }
    args.push(dst, src);
    run(toktx, args, { env: { ...process.env, TMPDIR: workDir } });
    const before = texture.getImage().byteLength;
    const encoded = readFileSync(dst);
    texture.setImage(encoded).setMimeType("image/ktx2");
    report.push({ slots: [...slots], mode, before, after: encoded.byteLength });
    index += 1;
  }
  return report;
}

export function glbTriangles(buf) {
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

export async function compressGlb(input, output, opts = {}) {
  const profile = opts.profile ?? "game";
  const maxTexture = opts.maxTexture ?? TEXTURE_BUDGET[profile] ?? 512;
  const tools = ensureToolchain(opts.cache);
  const { core, extensions, functions, draco3d, PNG } = await loadModules(tools.dir);
  const io = new core.NodeIO()
    .registerExtensions(extensions.ALL_EXTENSIONS)
    .registerDependencies({
      "draco3d.encoder": await draco3d.createEncoderModule(),
      "draco3d.decoder": await draco3d.createDecoderModule(),
    });
  const beforeBytes = readFileSync(input);
  const doc = await io.read(input);
  await doc.transform(
    functions.dedup(),
    functions.prune(),
    functions.weld(),
    functions.textureCompress({ resize: [maxTexture, maxTexture] }),
  );
  const atlasSlots = atlasSafe(doc, PNG);
  const workDir = mkdtempSync(path.join(opts.cache ?? tmpdir(), "ktx-"));
  let textures;
  try {
    textures = encodeTextures(doc, tools.toktx, workDir, extensions.KHRTextureBasisu);
  } finally {
    rmSync(workDir, { recursive: true, force: true });
  }
  await doc.transform(functions.draco());
  mkdirSync(path.dirname(output), { recursive: true });
  await io.write(output, doc);
  const after = readFileSync(output);
  return {
    input,
    output,
    beforeBytes: beforeBytes.length,
    afterBytes: after.length,
    triangles: glbTriangles(after),
    maxTexture,
    atlasSlots,
    textures,
  };
}

export function assertBudget({ profile, kind, lod, triangles, file }) {
  const table = TRI_BUDGET[profile] ?? TRI_BUDGET.game;
  const limit = table[kind] ?? table.tree;
  if (triangles > limit) {
    throw new Error(`${file} LOD${lod} has ${triangles} triangles, over the ${profile} ${kind} budget of ${limit}`);
  }
  return { lod, triangles, limit, bytes: null };
}

async function main() {
  const args = process.argv.slice(2);
  if (args.includes("--help") || args.length < 2) {
    process.stdout.write("Usage: node compress_glb.mjs <input.glb> <output.glb> [--profile game|mobile|full] [--kind tree|shrub|rock|grass]\n");
    process.exit(args.includes("--help") ? 0 : 2);
  }
  const input = path.resolve(args[0]);
  const output = path.resolve(args[1]);
  const profile = args.includes("--profile") ? args[args.indexOf("--profile") + 1] : "game";
  const kind = args.includes("--kind") ? args[args.indexOf("--kind") + 1] : "tree";
  const report = await compressGlb(input, output, { profile });
  assertBudget({ profile, kind, lod: 0, triangles: report.triangles, file: output });
  process.stdout.write(JSON.stringify(report, null, 2) + "\n");
}

const invoked = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (invoked) {
  main().catch((err) => {
    console.error(err);
    process.exit(1);
  });
}
