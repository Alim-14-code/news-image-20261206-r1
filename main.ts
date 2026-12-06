// THE WORLD TODAY - Saturday, 6 December 2026 (make.fun news-image-20261206).
//
// Node 22, standard library only. Copies the entry.png shipped beside this
// file into the output directory (MAKEFUN_OUTPUT_DIR, default /output), then
// prints any gate-limit breach to stderr so a local run shows it early.
// The gate itself refuses an over-limit picture; this program copies either way.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const SOURCE_NAME = 'entry.png';

const here = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(here, SOURCE_NAME);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const targetPath = join(outDir, SOURCE_NAME);

const bytes = readFileSync(sourcePath);
mkdirSync(outDir, { recursive: true });
writeFileSync(targetPath, bytes);

// Verify the copy byte for byte: the grader runs this program twice and the
// two runs must write the same bytes, so a short or corrupted copy must fail
// loudly here instead of shipping a broken entry.
const copied = readFileSync(targetPath);
if (!copied.equals(bytes)) {
  console.error(`main.ts: copied ${SOURCE_NAME} does not match the source byte for byte`);
  process.exitCode = 1;
}

const problems = checkPicture(bytes);
if (problems.length > 0) {
  console.error(`main.ts: ${SOURCE_NAME} (${bytes.length.toLocaleString('en-US')} bytes) breaks the gate limits:`);
  for (const p of problems) console.error(`  ${p}`);
} else {
  const dims = pictureDimensions(bytes);
  console.error(
    `main.ts: copied ${SOURCE_NAME} (${bytes.length.toLocaleString('en-US')} bytes` +
      (dims ? `, ${dims.width}x${dims.height} pixels` : '') +
      `) to ${targetPath} - within limits.`,
  );
}

/** Every gate limit the picture bytes break, as one line each. */
function checkPicture(data: Buffer): string[] {
  const found: string[] = [];
  if (data.length > MAX_BYTES) {
    found.push(
      `picture cap: ${SOURCE_NAME} is ${data.length.toLocaleString('en-US')} bytes (max ${MAX_BYTES.toLocaleString('en-US')})`,
    );
  }
  const dims = pictureDimensions(data);
  if (dims === null) {
    found.push(`picture: ${SOURCE_NAME} is neither a PNG nor a JPEG whose size can be read`);
  } else if (dims.width > MAX_SIDE || dims.height > MAX_SIDE) {
    found.push(
      `picture cap: ${SOURCE_NAME} is ${dims.width}x${dims.height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`,
    );
  }
  return found;
}

/** Width and height from a PNG IHDR or a JPEG frame header, else null. */
function pictureDimensions(data: Buffer): { width: number; height: number } | null {
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (data.length >= 24 && pngMagic.every((v, i) => data[i] === v)) {
    if (data.toString('ascii', 12, 16) !== 'IHDR') return null;
    return { width: data.readUInt32BE(16), height: data.readUInt32BE(20) };
  }
  if (data.length < 3 || data[0] !== 0xff || data[1] !== 0xd8 || data[2] !== 0xff) return null;
  let pos = 2;
  while (pos + 9 <= data.length) {
    if (data[pos] !== 0xff) return null;
    const marker = data[pos + 1]!;
    if (marker === 0xff) {
      pos += 1;
      continue;
    }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd9)) {
      pos += 2;
      continue;
    }
    const segLen = data.readUInt16BE(pos + 2);
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: data.readUInt16BE(pos + 7), height: data.readUInt16BE(pos + 5) };
    }
    pos += 2 + segLen;
  }
  return null;
}
