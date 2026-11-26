// Entry for make.fun news-image-20261126: "The World in One Day - 26 November 2026".
// The image is drawn by draw.py (Python 3 + Pillow, shapes and text only) and
// committed as entry.png; this program copies it byte-for-byte to the output
// directory. Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in
// for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
console.log("wrote entry.png to " + outDir);
