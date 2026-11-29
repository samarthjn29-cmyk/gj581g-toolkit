// Stills (and optional video) of the ScreenprintLandscape scenes (VIS-063, Planned until Sam agrees).
// Usage: node scripts/screenprint-stills.mjs <themeId> <scenes comma: Fells,Prism,Bloom> <seconds comma> [video]
import { bundle } from "@remotion/bundler";
import { openBrowser, renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";

const themeId = process.argv[2] ?? "LOK-033";
const scenes = (process.argv[3] ?? "Fells,Prism,Bloom").split(",");
const times = (process.argv[4] ?? "4").split(",").map(Number);
const video = process.argv[5] === "video";
const outDir = path.resolve("qa", "screenprint");
fs.mkdirSync(outDir, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
process.on("exit", () => { try { fs.rmSync(serveUrl, { recursive: true, force: true }); } catch {} });
const browser = await openBrowser("chrome", { chromiumOptions: { gl: "swangle" } });
for (const sc of scenes) {
  const id = `ScreenprintLandscape-${sc}-LOK-009`;
  const comp = await selectComposition({ serveUrl, id, inputProps: { themeId, registryMode: "build" }, puppeteerInstance: browser });
  const props = comp.props;
  for (const t of times) {
    const frame = Math.round(t * comp.fps);
    await renderStill({ composition: comp, serveUrl, frame, inputProps: props, output: path.join(outDir, `${sc}_${themeId}_f${String(frame).padStart(3, "0")}.jpg`), imageFormat: "jpeg", jpegQuality: 90, puppeteerInstance: browser, chromiumOptions: { gl: "swangle" } });
    console.log("still", sc, t);
  }
  if (video) {
    await renderMedia({ composition: comp, serveUrl, codec: "h264", outputLocation: path.join(outDir, `Screenprint_${sc}_${themeId}.mp4`), inputProps: props, concurrency: 1, puppeteerInstance: browser, chromiumOptions: { gl: "swangle" }, crf: 20 });
    console.log("video", sc);
  }
}
await browser.close({ silent: true });
