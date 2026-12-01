// Episode-2 look-lift sampler pieces (Sam, 1 Dec 2026: "Yes and also build the assets."), in LOK-037 Forest, build
// mode (the new pieces are Planned until Sam approves them on the sampler).
export const LIFT: { id: string; name: string; sec: number; props: Record<string, unknown> }[] = [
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
