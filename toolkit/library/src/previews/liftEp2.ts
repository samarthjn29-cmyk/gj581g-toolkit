// Episode-2 look-lift sampler pieces (Sam, 1 Dec 2026: "Yes and also build the assets."), in LOK-037 Forest, build
// mode (the new pieces are Planned until Sam approves them on the sampler).
export const LIFT: { id: string; name: string; sec: number; props: Record<string, unknown>; themeId?: string }[] = [
  {
    id: "Lift-MechanismStage",
    name: "MechanismStage",
    sec: 12,
    props: {
      title: "WHY RED + GREEN LOOKS YELLOW",
      runs: [
        { atSec: 1.2, inputs: [{ color: "#F7D21E", wavelength: 58 }], fire: [1, 0.85, 0], result: "#F7D21E", chip: "YELLOW LIGHT", resultLabel: "YELLOW" },
        { atSec: 6.6, inputs: [{ color: "#E8323C", wavelength: 70 }, { color: "#2EC24A", wavelength: 52 }], fire: [1, 0.85, 0], result: "#F7D21E", chip: "RED + GREEN LIGHT", resultLabel: "YELLOW" },
      ],
    },
  },
  {
    id: "Lift-CutawayCallout",
    name: "CutawayCallout",
    sec: 9,
    props: {
      srcId: "SRC-047",
      focus: { x: 850, y: 120 },
      bubble: { x: 1440, y: 500, r: 280 },
      inside: "retina",
      fireAtSec: 4.2,
      fire: [1, 0.85, 0],
      label: "THE RETINA, MAGNIFIED",
      tag: "EYE MODEL · WELLCOME COLLECTION",
    },
  },
  {
    id: "Lift-RayFollow",
    name: "RayFollow",
    sec: 9,
    props: { rideSec: 4, zoom: 2.4, targetLabel: "ONE RAY, ONE PETAL", targetArt: "geranium", color: "#FFE9B8" },
  },
];

// Objects sampler (objects study, 1 Dec 2026; Sam: "Do 2 to 7 and do the study too").
LIFT.push(
  {
    id: "Obj-CutoutRig-Paper", themeId: "LOK-036",
    name: "CutoutRig",
    sec: 9,
    props: {
      finish: "paper",
      objects: [
        { srcId: "SRC-039", file: "public/assets/sources/spectacles_konsepta_cutout.png", size: [2000, 828], at: [760, 470], w: 760, atSec: 0.4, from: "left", tilt: 7, rest: -3,
          marks: [{ kind: "ring", at: [520, 420], r: 300, atSec: 2.2, label: "THE LENS" }], push: { atSec: 4.6, by: [-260, 40] }, chip: "SPECTACLES · TODAY" },
        { srcId: "SRC-046", file: "public/assets/sources/letter1841_wenden_reverse_cutout.png", size: [1899, 1056], at: [1280, 600], w: 720, atSec: 4.3, from: "right", tilt: 6, rest: 3,
          tag: { text: "1841", atSec: 5.4, side: "right" }, marks: [{ kind: "underline", at: [950, 700], r: 360, atSec: 6.6 }], chip: "A SEALED LETTER · 1841" },
      ],
    },
  },
  {
    id: "Obj-CutoutRig-Print", themeId: "LOK-036",
    name: "CutoutRig",
    sec: 6,
    props: {
      finish: "print",
      objects: [
        { srcId: "SRC-014", file: "public/assets/sources/laurel_runicearth_leaf_cutout.png", size: [800, 700], at: [700, 520], w: 520, atSec: 0.3, from: "top", tilt: 8, rest: -6, tag: { text: "LAUREL", atSec: 1.4, side: "left" } },
        { srcId: "SRC-015", file: "public/assets/sources/sealingwax_petrik_cutout.png", size: [438, 497], at: [1240, 560], w: 360, atSec: 1.0, from: "bottom", tilt: 6, rest: 4, tag: { text: "SEALING-WAX", atSec: 2.1, side: "right" },
          marks: [{ kind: "bracket", at: [219, 250], r: 200, atSec: 3.0 }] },
      ],
    },
  },
  {
    id: "Obj-Photo25D", themeId: "LOK-036",
    name: "Photo25D",
    sec: 7,
    props: { srcId: "SRC-013", plateFile: "public/assets/sources/geranium_stang.jpg", cutFile: "public/assets/sources/geranium_stang_flowerhead_cutout_full.png", move: "right", isolateAtSec: 3.0,
      label: { text: "the geranium", at: [150, 840], atSec: 3.4 }, tag: "PHOTO TODAY" },
  },
  {
    id: "Obj-ScaleCompare",
    name: "ScaleCompare",
    sec: 10,
    props: { caption: "HOW SMALL IS A CONE? · SAMPLE SIZES, TO BE FACT-CHECKED", subjectColor: "#E8475F", stepSec: 2.4,
      ladder: [{ name: "a pinhead", sizeUm: 1500, shape: "coin" }, { name: "a human hair", sizeUm: 70, shape: "hair" }, { name: "a red blood cell", sizeUm: 7.5 }, { name: "a cone cell", sizeUm: 2, shape: "rod" }] },
  },
);
