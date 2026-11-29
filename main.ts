// Doppio poster entry — main.ts
//
// Copies POST.json (the address of the X post carrying the poster) from the
// repository root into the output directory. That is all it does: the house
// reads the post itself from the address in POST.json.

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

// Where the repository lives: the directory this file is run from, or
// MAKEFUN_BOT_DIR when the harness sets it.
const botDir = process.env.MAKEFUN_BOT_DIR ?? ".";
// Where the output goes: MAKEFUN_OUTPUT_DIR when set, else /output.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
copyFileSync(join(botDir, "POST.json"), join(outDir, "POST.json"));
console.log(`POST.json copied to ${join(outDir, "POST.json")}`);
