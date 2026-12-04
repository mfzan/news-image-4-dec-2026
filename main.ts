// news-image-20261204 entrypoint (Node 22, standard library only).
//
// The front page is drawn ahead of time by build_image.py (pure Pillow, no
// network, no clock: identical bytes on every run) and committed as
// entry.png beside this file. This program only checks that file against
// the gate and places it where the grader looks for it.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// The gate wants one whole PNG or JPEG, at most 1 MiB, 1024x1024 px, at
// /output/entry.png, readable by the grader (uid 65534). Copying a fixed
// file is trivially deterministic: two runs write the same bytes.

import { chmodSync, copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const SOURCE = new URL("./entry.png", import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const TARGET = join(OUT_DIR, "entry.png");

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const JPEG_MAGIC = Buffer.from([0xff, 0xd8, 0xff]);
const MAX_BYTES = 1048576;

const bytes = readFileSync(SOURCE);
const head = bytes.subarray(0, 8);
const isPng = head.equals(PNG_MAGIC);
const isJpeg = head.subarray(0, 3).equals(JPEG_MAGIC);
if (!isPng && !isJpeg) {
  throw new Error("entry.png is neither a PNG nor a JPEG (bad first bytes)");
}
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB gate`);
}
// PNG width/height live in the IHDR chunk (bytes 16..24, big-endian).
if (isPng) {
  const w = bytes.readUInt32BE(16);
  const h = bytes.readUInt32BE(20);
  if (w !== 1024 || h !== 1024) {
    throw new Error(`entry.png is ${w}x${h}, expected 1024x1024`);
  }
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SOURCE, TARGET);
// The FILE gets 0644. The output directory itself is never chmodded:
// the grader owns it and changing its mode breaks the run.
chmodSync(TARGET, 0o644);
const landed = statSync(TARGET).size;
if (landed !== bytes.length) {
  throw new Error(`copy to ${TARGET} did not land intact (${landed} bytes)`);
}
console.log(`wrote ${TARGET} (${landed} bytes, ${isPng ? "PNG" : "JPEG"}, 1024x1024)`);
