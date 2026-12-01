// Renders the episode-2 look-lift pieces (src/previews/liftEp2.ts) to mp4, one at a time, concurrency 1.
import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition, openBrowser } from "@remotion/renderer";
import path from "node:path"; import fs from "node:fs";
const ids = process.argv[2].split(","); const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
process.on("exit", () => { try { fs.rmSync(serveUrl, { recursive: true, force: true }); } catch {} });
const browser = await openBrowser("chrome", { chromiumOptions: { gl: "swangle" } });
for (const id of ids) {
  const c = await selectComposition({ serveUrl, id, puppeteerInstance: browser });
  const o = path.join(out, `${id}.mp4`);
  await renderMedia({ composition: c, serveUrl, codec: "h264", outputLocation: o, inputProps: c.defaultProps, concurrency: 1, puppeteerInstance: browser, muted: true, crf: 18 });
  console.log("ok", o);
}
await browser.close({ silent: true }); process.exit(0);
