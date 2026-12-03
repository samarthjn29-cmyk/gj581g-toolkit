// Ground rule check (Sam, 23 Nov 2026: "it gets a bit boring when you use only one background for all your frames").
// Newton's dark room (PerspectiveGrid variant room) counts as its own ground (Sam, 25 Nov 2026, act 4 Gate 1).
// Usage: node scripts/ground-check.mjs src/episodes/ep01-act02.json [...more act files]
// Each shot's ground is its `ground.kind`, else the component's own full-frame picture (footage, map, collage),
// else the theme canvas ("graphite"). Title cards are left out. FAIL when:
//   - (one ground for more than 2 shots in a row: SUPERSEDED 3 Dec 2026 by CHANNEL_GRAMMAR "Joins and motion" rule 2, the
//     channels hold one ground 10-25 s and change it by builds (median hold 10 s, longest 16-88 s by channel); variety is
//     now measured as ground changes a minute (1.4-7.6) by ground-mix-check.py and the held ground by motion-check.py.
//     Printed here as a note only; alignment audit 3 Dec 2026);
//   - an act of 8+ shots uses fewer than 4 grounds;
//   - (graphite 40% cap SUPERSEDED 3 Dec 2026: the share of colour fields and theme canvas is measured against the six
//     channels by ground-mix-check.py (CHANNEL_GRAMMAR: colour field <= 19%); here a coloured paper stock counts as
//     "field", not "desk", so it can no longer pass as a varied ground);
//   - more than 5 blur grounds (LOK-028) in an act (raised from 3 by the six-channel rule change, Sam 2 Dec 2026: study
//     option B puts each real print on a rounded card over its own blur; the no-3-in-a-row rule above still holds).
import fs from "node:fs";

const NATIVE = {
  FootagePlate: "photo", LensDive: "photo", HalftoneMoire: "photo", ParallaxCutout: "photo", ReportedColour: "photo",
  LayerStage: "photo", PeriodMapPlate: "map", TravellingMap: "map", FootageMontage: "photo", DuotoneCollage: "collage", SourceWall: "collage", BuildUpMap: "paper",
};
const FIELD_STOCKS = new Set(["navy", "prussian", "teal", "oxblood", "signal", "mustard"]); // colour stocks: a colour field (CHANNEL_GRAMMAR)
const TITLES = new Set(["ChapterSlate", "SeriesTitleCard", "EpisodeCard"]);
let failed = false;
for (const f of process.argv.slice(2)) {
  const act = JSON.parse(fs.readFileSync(f, "utf8"));
  const shots = act.beats.filter((b) => !TITLES.has(b.component));
  // EngravingPlate (VIS-078, episode 2) is a full-frame drawn plate, not the theme canvas: each scene is its own picture
  // (WCL-E02 act 1 Gate 2, 2 Dec 2026: the study wall, the speck, the eye and the geranium are four different grounds)
  const plate = (b) => (b.component === "EngravingPlate" ? `plate:${b.props?.scene ?? "eye"}` : null);
  const rows = shots.map((b) => ({ id: b.id, comp: b.component, g: b.ground ? (b.ground.kind === "paper" && FIELD_STOCKS.has(b.ground.stock) ? `field:${b.ground.stock}` : b.ground.kind === "paper" && b.ground.tone === "dark" ? "desk" : b.ground.kind) : b.component === "PerspectiveGrid" && b.props?.variant === "room" ? "room" : plate(b) ?? NATIVE[b.component] ?? "graphite", dur: b.end - b.start }));
  const total = rows.reduce((s, r) => s + r.dur, 0);
  const share = {};
  for (const r of rows) share[r.g] = (share[r.g] ?? 0) + r.dur;
  const problems = [];
  let run = 1;
  for (let i = 1; i < rows.length; i++) {
    run = rows[i].g === rows[i - 1].g && rows[i].g !== "photo" ? run + 1 : 1;
    if (run === 3) console.log(`  note: ${rows[i - 2].id} -> ${rows[i].id}: "${rows[i].g}" for 3+ shots in a row (a held ground is fine; judged by ground-mix-check.py and motion-check.py)`);
  }
  const kinds = Object.keys(share);
  if (rows.length >= 8 && kinds.length < 4) problems.push(`only ${kinds.length} grounds (${kinds.join(", ")}); 4+ needed`);
  const gShare = (share.graphite ?? 0) / total;
  const blurs = rows.filter((r) => r.g === "blur").length;
  if (blurs > 5) problems.push(`${blurs} blur grounds (LOK-028: max 5 an act)`);
  if (gShare > 0.4) console.log(`  note: theme canvas ${(gShare * 100).toFixed(0)}% of the act; judged by ground-mix-check.py (colour field <= 19%)`);
  console.log(`\n${f}: ${rows.length} shots, ${total.toFixed(1)} s`);
  for (const [k, v] of Object.entries(share).sort((a, b) => b[1] - a[1])) console.log(`  ${k.padEnd(9)} ${v.toFixed(1).padStart(6)} s  ${((v / total) * 100).toFixed(0).padStart(3)}%`);
  console.log("  order: " + rows.map((r) => r.g).join(" > "));
  if (problems.length) {
    failed = true;
    for (const p of problems) console.log("  FAIL " + p);
  } else console.log("  PASS");
}
process.exit(failed ? 1 : 0);
