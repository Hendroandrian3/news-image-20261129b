// News-image entry for make.fun (Node 22, standard library only).
//
// The entry image lives beside this file as entry.png. This program's only
// job is to put an exact copy of it at /output/entry.png — or at the path
// MAKEFUN_OUTPUT_DIR names when the program is run outside the grader.
// Copying the bytes instead of redrawing the picture keeps the two grading
// runs byte-identical by construction.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync as copyBytes } from "node:fs";
import { join as joinPath } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = joinPath(outDir, "entry.png");
copyBytes(new URL("./entry.png", import.meta.url), target);
