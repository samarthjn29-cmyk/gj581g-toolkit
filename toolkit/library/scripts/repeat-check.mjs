// Repeat check (Sam, 3 Dec 2026, WCL-E02 act 2 anti-repetition pass: "The six channels rarely repeat a picture, but we do").
// WARNs when, in one act:
//   1. a source file (picture, page, clip) appears in more than 2 shots (props, ground, overlay stickers; a shot counts once);
//      a ground counts too (alignment audit, 3 Dec 2026: grounds now carry the act, CHANNEL_GRAMMAR picture 51-81%, and the
//      same photo or map behind three separate stretches is a repeat); a ground held across consecutive shots (the
//      channels' held ground, CHANNEL_GRAMMAR "Joins and motion" rule 2) counts as one use, and a ground that is the
//      shot's own foreground picture counts once with it;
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
/** the real picture files a shot's ground shows (map, photo, footage, blur, collage pieces, art from a source) */
export const groundFiles = (b) => {
  const g = b.ground ?? b.props?.ground;
  const out = new Set();
  if (!g || typeof g !== "object") return [];
  const add = (x) => {
    if (!x) return;
    if (typeof x.file === "string" && x.file.startsWith("public/assets/")) out.add(x.file);
    else if (typeof x.srcId === "string" && x.srcId.startsWith("SRC-")) { const p = regFirstPath(x.srcId); if (p) out.add(p); }
  };
  add(g);
  (g.items ?? []).forEach(add);
  add(g.reveal); // a period map laid over a clean base map for the era (3 Dec 2026) is a picture use
  return [...out].filter((f) => !f.includes("/textures/") && !baseLayer(f));
};

/** a base layer the registry lets every map shot use (SRC-110 Natural Earth: "no limit on uses as a base layer (it is a
 *  map base like a typeface)"): not a picture repeat; the period maps laid over it still count */
const baseLayer = (f) => {
  regFirstPath("SRC-110");
  return Object.values(registry ?? {}).some((r) => /no limit on uses as a base layer/i.test(r.use ?? "") && (r.paths ?? []).includes(f));
};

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
  // textures are paper, not pictures; a registered base layer is not a picture repeat
  return [...out].filter((f) => !f.includes("/textures/") && !baseLayer(f));
};

export function repeatCheck(act) {
  const beats = act.beats;
  // a linocut act (LOK-039) carries every printed photo and motion shot in LayerStage, so the component count says nothing
  // about variety there; the picture-level clone check in gate2-qa still guards it (7 Dec 2026, act 4 linocut rebuild)
  const linoCarrier = (c) => act.themeId === "LOK-039" && c === "LayerStage";
  const warn = [];
  const fileShots = new Map();
  const comp = new Map();
  beats.forEach((b, i) => {
    if (b.callback) return;
    const prevGround = new Set(i > 0 ? groundFiles(beats[i - 1]) : []);
    const files = new Set(shotFiles(b));
    for (const f of groundFiles(b)) if (!prevGround.has(f)) files.add(f); // a held ground counts once
    for (const f of files) fileShots.set(f, [...(fileShots.get(f) ?? []), b.id]);
    comp.set(b.component, [...(comp.get(b.component) ?? []), b.id]);
  });
  for (const [f, ids] of fileShots) if (ids.length > MAX_SHOTS_PER_FILE) warn.push(`repeat: ${f.split("/").pop()} in ${ids.length} shots (${ids.join(", ")}; max ${MAX_SHOTS_PER_FILE})`);
  for (const [c, ids] of comp) if (ids.length > MAX_PER_COMPONENT && !linoCarrier(c)) warn.push(`repeat: ${c} used ${ids.length} times (${ids.join(", ")}; max ${MAX_PER_COMPONENT})`);
  beats.forEach((b, i) => {
    const p = beats[i - 1];
    if (p && !b.callback && !p.callback && p.component === b.component && !linoCarrier(b.component)) warn.push(`repeat: ${p.id}->${b.id} the same component twice in a row (${b.component})`);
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
