import { copyFileSync, mkdirSync } from "node:fs";
const dir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(dir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), `${dir}/entry.png`);
console.log("copied entry.png to", dir);
