import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition, openBrowser } from "@remotion/renderer";
import path from "node:path"; import fs from "node:fs";
const ids = process.argv[2].split(","); const times = process.argv[3].split(",").map(Number); const out = process.argv[4];
fs.mkdirSync(out, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
process.on("exit", () => { try { fs.rmSync(serveUrl, { recursive: true, force: true }); } catch {} });
const browser = await openBrowser("chrome", { chromiumOptions: { gl: "swangle" } });
for (const id of ids) { const c = await selectComposition({ serveUrl, id, puppeteerInstance: browser });
  for (const t of times) { const frame = Math.min(c.durationInFrames - 1, Math.round(t * 30)); const o = path.join(out, `${id}_${t}.jpg`);
    await renderStill({ composition: c, serveUrl, frame, output: o, imageFormat: "jpeg", jpegQuality: 85, inputProps: c.defaultProps, puppeteerInstance: browser }); console.log("ok", o); } }
await browser.close({ silent: true }); process.exit(0);
