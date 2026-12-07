import type { Theme } from "./types";

// LOK-039 Linocut Press (Sam, 7 Dec 2026: "Start the linocut from here itself and start building the necessary resources
// to push it for future videos."). The channel's one style from WCL-E02 act 4 on (library/rules/LINOCUT_STYLE.md):
// one cream paper (the ground of every shot, made by scripts/assets/linocut.py paper), key ink for every picture and
// word, saffron only for our marks, the subject's own colour as a second block where colour is the point. No halos,
// no glows, no vignette on paper. Light theme: isLightTheme() is true, so ink is dark and canvas is the paper.
export const LINO_PAPER_FILE = "public/assets/sources/linocut/paper.jpg";
export const linocutPress: Theme = {
  id: "LOK-039",
  name: "Linocut Press",
  colors: {
    canvas: "#EFE6D2",
    grid: null,
    hairline: "rgba(30,23,18,0.16)",
    ink: "#1E1712",
    secondary: "#5E5246",
    accent: "#E8A92A",
    accentSoft: "rgba(232,169,42,0.45)",
    pen: "#E8A92A",
    panel: "#E4D9C0",
    chip: "rgba(239,230,210,0.92)",
    dimMask: "rgba(239,230,210,0.84)",
    kraft: "#A9845A",
    // the cone colours as printing inks (lighter, warmer than screen RGB, as a second block would print on cream)
    cones: { L: "#9D240B", M: "#539164", S: "#154DAE" },   // locked 7 Dec 2026 (colour study, palette B: CVD-safe)
    leaks: [],
  },
  paper: { canvas: "#EFE6D2", ink: "#1E1712", secondary: "#5E5246", accent: "#E8A92A", accentSoft: "rgba(232,169,42,0.45)", panel: "#E4D9C0", chip: "rgba(239,230,210,0.92)", dimMask: "rgba(239,230,210,0.84)", hairline: "rgba(30,23,18,0.16)", kraft: "#A9845A", leaks: [] },
  fonts: { headline: "Fraunces", headlineWeight: 600, headlineTracking: "-0.01em", titleWeight: 600, serif: "Fraunces", mono: "JetBrains Mono", body: "Fraunces" },
  textStyles: ["TXT-009", "TXT-010"],
  optical: { grain: 0.0, grainStepFrames: 2, vignette: 0.0, gridOpacity: 0 },
  motion: { drift: 0.02, enterSec: 0.6, staggerSec: 0.15 },
  safe: { x: 120, y: 84 },
};
