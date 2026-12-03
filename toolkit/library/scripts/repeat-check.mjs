// Repeat check (Sam, 3 Dec 2026, WCL-E02 act 2 anti-repetition pass: "The six channels rarely repeat a picture, but we do").
// WARNs when, in one act:
//   1. a source file (picture, page, clip) appears in more than 2 shots (props, ground, overlay stickers; a shot counts once);
//   2. a component is used in more than 3 shots;
//   3. the same component appears in two consecutive shots.
// Shots marked `"callback": true` (a deliberate, marked callback: the ending's collage or timeline callback) are exempt.
// Usage: node scripts/repeat-check.mjs src/episodes/epXX-actYY.json [--quiet]   (also called by gate2-qa.mjs)
import fs from "node:fs";
import { fileURLToPath } from "node:url";

const MAX_SHOTS_PER_FILE = 2;
const MAX_PER_COMPONENT = 3;

let registry = null;
const regFirstPath = (srcId) => {
  if (!registry) {
    try {
      registry = JSON.parse(fs.readFileSync("src/registry/registry.json", "utf8")).assets;
    } catch {
      registry = {};
    }
  }
  const p = registry[srcId]?.paths?.[0];
  return p && p.startsWith("public/") ? p : null;
};

/** every source file a shot shows in its foreground: any `file` under its props and overlay, or a bare srcId's first
 *  registered file. The shot's `ground` (a page pale behind a card, a photo's own blur, a collage) and anything marked
 *  `ground: true` are background uses and do not count (Sam, 3 Dec 2026, no-plain-grounds pass). */
export const shotFiles = (b) => {
  const out = new Set();
  const walk = (v) => {
    if (!v || typeof v !== "object") return;
    if (Array.isArray(v)) return v.forEach(walk);
    if (v.ground === true) return;
    if (typeof v.file === "string" && v.file.startsWith("public/assets/")) out.add(v.file);
    else if (typeof v.srcId === "string" && v.srcId.startsWith("SRC-") && !v.file) {
      const p = regFirstPath(v.srcId);
      if (p) out.add(p);
    }
    for (const [k, x] of Object.entries(v)) if (k !== "file") walk(x);
  };
  walk(b.props);
  walk(b.overlay);
  // textures are paper, not pictures
  return [...out].filter((f) => !f.includes("/textures/"));
};

export function repeatCheck(act) {
  const beats = act.beats;
  const warn = [];
  const fileShots = new Map();
  const comp = new Map();
  beats.forEach((b) => {
    if (b.callback) return;
    for (const f of shotFiles(b)) fileShots.set(f, [...(fileShots.get(f) ?? []), b.id]);
    comp.set(b.component, [...(comp.get(b.component) ?? []), b.id]);
  });
  for (const [f, ids] of fileShots) if (ids.length > MAX_SHOTS_PER_FILE) warn.push(`repeat: ${f.split("/").pop()} in ${ids.length} shots (${ids.join(", ")}; max ${MAX_SHOTS_PER_FILE})`);
  for (const [c, ids] of comp) if (ids.length > MAX_PER_COMPONENT) warn.push(`repeat: ${c} used ${ids.length} times (${ids.join(", ")}; max ${MAX_PER_COMPONENT})`);
  beats.forEach((b, i) => {
    const p = beats[i - 1];
    if (p && !b.callback && !p.callback && p.component === b.component) warn.push(`repeat: ${p.id}->${b.id} the same component twice in a row (${b.component})`);
  });
  const counts = {
    files: Object.fromEntries([...fileShots].filter(([, ids]) => ids.length > 1).map(([f, ids]) => [f.split("/").pop(), ids.length])),
    components: Object.fromEntries([...comp].map(([c, ids]) => [c, ids.length])),
  };
  return { warn, counts };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const file = process.argv.slice(2).find((a) => a.endsWith(".json"));
  const act = JSON.parse(fs.readFileSync(file, "utf8"));
  const { warn, counts } = repeatCheck(act);
  console.log(`Repeat check ${act.episodeId}: ${warn.length} WARN`);
  warn.forEach((w) => console.log("  WARN " + w));
  if (!process.argv.includes("--quiet")) {
    console.log("  files in 2+ shots: " + JSON.stringify(counts.files));
    console.log("  components: " + JSON.stringify(counts.components));
  }
}
