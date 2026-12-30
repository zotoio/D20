#!/usr/bin/env node
/**
 * Recompute sourceChecksum / token fields on existing *.crux.md files from
 * their sibling source .md. Does not rewrite the CRUX body.
 */
import { existsSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  estimateTokens,
  listOriginalReferences,
  parseCruxFrontmatter,
  posixCksum,
  readUtf8,
} from "./lib/crux-plugin.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

function stamp(text, fields) {
  if (!text.startsWith("---\n")) {
    throw new Error("CRUX file missing frontmatter");
  }
  const end = text.indexOf("\n---\n", 4);
  if (end === -1) throw new Error("CRUX file missing frontmatter close");
  const body = text.slice(end + 5);
  const existing = parseCruxFrontmatter(text) || {};
  const merged = { ...existing, ...fields };
  const order = [
    "generated",
    "sourceChecksum",
    "cruxLevel",
    "beforeTokens",
    "afterTokens",
    "reducedBy",
    "confidence",
  ];
  const lines = ["---"];
  for (const key of order) {
    if (merged[key] === undefined) continue;
    const value = key === "sourceChecksum" ? `"${merged[key]}"` : merged[key];
    lines.push(`${key}: ${value}`);
  }
  for (const [key, value] of Object.entries(merged)) {
    if (order.includes(key)) continue;
    lines.push(`${key}: ${value}`);
  }
  lines.push("---", "");
  const trimmed = body.replace(/^\n+/, "");
  return `${lines.join("\n")}\n${trimmed}`;
}

let stamped = 0;
for (const ref of listOriginalReferences(ROOT)) {
  if (!existsSync(ref.cruxAbs)) continue;
  const source = readUtf8(ref.sourceAbs);
  const crux = readUtf8(ref.cruxAbs);
  const before = estimateTokens(source);
  const after = estimateTokens(crux);
  const reduced = before ? Math.round((1 - after / before) * 100) : 0;
  const next = stamp(crux, {
    generated: (parseCruxFrontmatter(crux) || {}).generated || "2026-12-30 01:00",
    sourceChecksum: posixCksum(ref.sourceAbs),
    cruxLevel: (parseCruxFrontmatter(crux) || {}).cruxLevel || "40",
    beforeTokens: String(before),
    afterTokens: String(after),
    reducedBy: `${reduced}%`,
  });
  // afterTokens must describe the stamped file, so iterate once more.
  writeFileSync(ref.cruxAbs, next);
  const stampedText = readUtf8(ref.cruxAbs);
  const after2 = estimateTokens(stampedText);
  const reduced2 = before ? Math.round((1 - after2 / before) * 100) : 0;
  writeFileSync(
    ref.cruxAbs,
    stamp(stampedText, {
      beforeTokens: String(before),
      afterTokens: String(after2),
      reducedBy: `${reduced2}%`,
      sourceChecksum: posixCksum(ref.sourceAbs),
    }),
  );
  stamped += 1;
}
console.log(`stamp-crux-frontmatter: updated ${stamped} files`);
