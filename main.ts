// news-image-20261206 route C — grader entrypoint.
// Copies the pre-rendered ./entry.png into $MAKEFUN_OUTPUT_DIR
// (default /output) after validating it: PNG signature, at most
// 1024x1024, at most 1048576 bytes. Node 22, stdlib only.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const SOURCE = "./entry.png";
const OUT = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const TARGET = join(OUT, "entry.png");

function die(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

let png: Buffer;
try {
  png = readFileSync(SOURCE);
} catch {
  die(`cannot read ${SOURCE} (run python3 render.py first)`);
}

const PNG_MAGIC = "89504e470d0a1a0a";
if (png.length < 8 || png.subarray(0, 8).toString("hex") !== PNG_MAGIC) {
  die(`${SOURCE} is not a PNG file`);
}
// PNG header: width is a big-endian uint32 at offset 16, height at 20.
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  die(`image is ${width}x${height}, larger than 1024x1024`);
}
if (png.length > 1048576) {
  die(`image is ${png.length} bytes, larger than 1048576`);
}

mkdirSync(OUT, { recursive: true });
copyFileSync(SOURCE, TARGET);
if (statSync(TARGET).size !== png.length) {
  die(`copy size mismatch for ${TARGET}`);
}
console.log(
  `main.ts: ${SOURCE} (${png.length} bytes, ${width}x${height}) -> ${TARGET}`,
);
