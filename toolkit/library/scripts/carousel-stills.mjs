// Stills (and optional video) of the CardCarousel preview on any theme.
// Usage: node scripts/carousel-stills.mjs <themeId> <comma seconds> [video]   e.g. LOK-033 0.8,2.2,3.4,4.4
// Registry mode is "build" (VIS-062 is Planned until Sam agrees); frames carry the BUILD PREVIEW tag.
import { bundle } from "@remotion/bundler";
import { openBrowser, renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";

const themeId = process.argv[2] ?? "LOK-033";
const times = (process.argv[3] ?? "0.8,2.2,3.4,4.4").split(",").map(Number);
const video = process.argv[4] === "video";
const outDir = path.resolve("qa", "carousel");
fs.mkdirSync(outDir, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
process.on("exit", () => { try { fs.rmSync(serveUrl, { recursive: true, force: true }); } catch {} });
const browser = await openBrowser("chrome", { chromiumOptions: { gl: "swangle" } });
const id = "CardCarousel-Set-LOK-009";
const base = { themeId, registryMode: "build" };
const comp = await selectComposition({ serveUrl, id, inputProps: base, puppeteerInstance: browser });
const props = comp.props;
for (const t of times) {
  const frame = Math.round(t * comp.fps);
  await renderStill({ composition: comp, serveUrl, frame, inputProps: props, output: path.join(outDir, `${themeId}_f${String(frame).padStart(3, "0")}.jpg`), imageFormat: "jpeg", jpegQuality: 88, puppeteerInstance: browser, chromiumOptions: { gl: "swangle" } });
  console.log("still", t);
}
if (video) {
  await renderMedia({ composition: comp, serveUrl, codec: "h264", outputLocation: path.join(outDir, `CardCarousel_${themeId}.mp4`), inputProps: props, concurrency: 1, puppeteerInstance: browser, chromiumOptions: { gl: "swangle" }, crf: 20 });
  console.log("video done");
}
await browser.close({ silent: true });
