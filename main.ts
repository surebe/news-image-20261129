// Entry point for the news-image-20261129 submission.
//
// The judged artifact is a single 1024x1024 front page that sums up
// Sunday 29 November 2026. The page was researched, illustrated and
// typeset by the build pipeline kept under build/ (stories.json ->
// flat SVG scenes -> HTML/CSS -> print render). That pipeline's final
// output ships in this repository as entry.png; this program's job is
// to deliver it, byte for byte, to the grader's output directory.
//
// Before writing, the image is checked against the competition's own
// limits: it must exist, carry PNG or JPEG magic bytes, and be no
// larger than 1,048,576 bytes. The copy itself is a plain byte copy,
// so running the program twice yields byte-identical output.

import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;

function looksLikeImage(buf: Buffer): boolean {
  const png =
    buf.length > 8 &&
    buf[0] === 0x89 &&
    buf[1] === 0x50 &&
    buf[2] === 0x4e &&
    buf[3] === 0x47;
  const jpeg = buf.length > 3 && buf[0] === 0xff && buf[1] === 0xd8 && buf[2] === 0xff;
  return png || jpeg;
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const image = readFileSync(join(here, "entry.png"));

  if (!looksLikeImage(image)) {
    throw new Error("entry.png is neither a PNG nor a JPEG image");
  }
  if (image.length > MAX_BYTES) {
    throw new Error(`entry.png is ${image.length} bytes; the cap is ${MAX_BYTES}`);
  }

  const outDir = process.env.MAKEFUN_OUTPUT_DIR;
  if (!outDir) {
    throw new Error("MAKEFUN_OUTPUT_DIR is not set");
  }
  mkdirSync(outDir, { recursive: true });
  writeFileSync(join(outDir, "entry.png"), image);
  console.log(`wrote entry.png (${image.length} bytes) to ${outDir}`);
}

main();
