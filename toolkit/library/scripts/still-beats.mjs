// still-beats.mjs ACT.json BEAT_ID[,BEAT_ID...] [OUT_DIR]  -- midpoint stills of the named beats only, then the plain-ground check.
// Why (WCL-E02 act 3 Gate 2, 6 Dec 2026): each one-shot fix was verified with a full gate2-qa run (79 stills, ~6 min);
// this renders just the beats you changed (~40 s), so a fix is checked before the full run. Same frames as gate2-qa.
import { bundle } from "@remotion/bundler";
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
const [actFile, ids, outArg] = process.argv.slice(2);
const want = new Set((ids ?? "").split(",").filter(Boolean));
const act = JSON.parse(fs.readFileSync(actFile, "utf8"));
const f = (s) => Math.round(s * 30);
const units = act.beats.flatMap((b) => (Array.isArray(b.beatTimes) && b.beatTimes.length ? b.beatTimes.map(([id, s0, e0]) => ({ id, start: s0, end: e0, shot: b.id })) : [{ id: b.id, start: b.start, end: b.end, shot: b.id }]))
  .filter((u) => want.has(u.id) || want.has(u.shot));
if (!units.length) throw new Error(`no beat or shot named ${ids}`);
const out = path.resolve(outArg ?? "/tmp/still-beats"); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
process.on("exit", () => { try { fs.rmSync(serveUrl, { recursive: true, force: true }); } catch {} });
const browser = await openBrowser("chrome", { chromiumOptions: { gl: "swangle" } });
const comp = await selectComposition({ serveUrl, id: "Episode", inputProps: act, puppeteerInstance: browser });
for (const u of units) {
  const frame = Math.floor((f(u.start) + f(u.end)) / 2);
  await renderStill({ composition: comp, serveUrl, frame, output: path.join(out, `${u.id}_f${frame}.jpg`), inputProps: act, puppeteerInstance: browser, scale: 0.5, imageFormat: "jpeg" });
}
await browser.close({ silent: true });
const g = spawnSync("python3", ["scripts/ground-flat-check.py", out], { encoding: "utf8" });
console.log(g.stdout.trim()); console.log(`stills in ${out}`);
