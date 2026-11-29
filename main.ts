// Entry for the make.fun "Sum up 29 November's world news in one image"
// bounty. The image is drawn by draw.py (PIL) and stored next to this
// file as entry.png; this program only places that image where the
// grader expects it: <output dir>/entry.png.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(here, "out");

mkdirSync(outDir, { recursive: true });
const png = readFileSync(join(here, "entry.png"));
writeFileSync(join(outDir, "entry.png"), png);
console.log(`wrote ${join(outDir, "entry.png")} (${png.length} bytes)`);
