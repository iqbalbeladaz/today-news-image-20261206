// The World in One Day — Sunday 6 December 2026
// (make.fun u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).
//
// The entry image lives in this repository as entry.png (1024x1024, under
// 1 MiB). It was composed by compose.py (Python/PIL, standard library plus
// Pillow; every scene is drawn in code and every line of text is typeset, so
// nothing is garbled). This program copies it to /output/entry.png. It is
// deterministic: the same bytes on every run, with no network, no randomness
// and no clock reads.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const src = new URL("./entry.png", import.meta.url);
const bytes = readFileSync(src);

// The gate only accepts a whole PNG or JPEG within its caps; refuse loudly
// here so a bad image is caught locally instead of at grading time.
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngMagic.every((v, i) => bytes[i] === v);
const isJpeg = bytes[0] === 0xff && bytes[1] === 0xd8 && bytes[2] === 0xff;
if (!isPng && !isJpeg) throw new Error("entry.png is neither a PNG nor a JPEG");
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes (max ${MAX_BYTES})`);
}
if (isPng) {
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    throw new Error(`entry.png is ${width}x${height} (max ${MAX_SIDE}x${MAX_SIDE})`);
  }
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log(`wrote entry.png (${bytes.length} bytes) to ${outDir}`);
