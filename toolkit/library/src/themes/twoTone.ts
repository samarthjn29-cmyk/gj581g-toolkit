import type { Theme } from "./types";
import { studioCream } from "./studioColour";

// Episode 2's pair of themes (Sam, 30 Nov 2026: "Is it possible to have two separate color themes which kind of
// interplay with each other from next episode?"; textured, from WCL_theme_pairs_textured.jpg: "4 Rose clay + forest";
// "Art first, two themes colour it"). The two are two colour moods of the same art: drawn plates take their colours
// from the active theme (artPalette), so a plate in Rose Clay is warm rose and saffron print on paper, in Forest deep
// green and misty. One accent (saffron) runs through both. Rose Clay carries the story and the pages, Forest the
// science and the inside view; the switch lands on the story's turns.
const base = studioCream;

// LOK-036 Rose Clay: dusty rose paper, warm dark ink, saffron accent, rose/coral fields, a paper texture over all.
export const roseClay: Theme = {
  ...base,
  id: "LOK-036",
  name: "Rose Clay",
  colors: {
    ...base.colors,
    canvas: "#E5BFAF",
    hairline: "rgba(46,26,22,0.14)",
    ink: "#2E1A16",
    secondary: "#6E4F47",
    accent: "#F2B233",
    accentSoft: "rgba(242,178,51,0.40)",
    panel: "#F6E3DA",
    chip: "rgba(250,238,232,0.94)",
    dimMask: "rgba(229,191,175,0.86)",
    pen: "#C23A2B",
    leaks: [],
  },
  optical: {
    grain: 0.08, grainStepFrames: 2, vignette: 0.12, gridOpacity: 0,
    blobs: { colors: ["#EEA08C", "#F3CBBE", "#D99A88", "#F7DDD3"], opacity: 0.5, size: 1150, speed: 0.3 },
    texture: { file: "public/assets/textures/texturelabs/Texturelabs_Paper_373M.jpg", strength: 0.32, blend: "multiply" },
  },
  paper: { ...base.paper, canvas: "#F3DDD2", accent: "#F2B233", accentSoft: "rgba(242,178,51,0.40)" },
};

// LOK-037 Forest: deep forest ground, cream ink, saffron accent, moss fields, a worn grunge texture; drawn art in a
// mid-forest paper with dark ink (readable lines, a misty green mood).
export const forest: Theme = {
  ...base,
  id: "LOK-037",
  name: "Forest",
  colors: {
    ...base.colors,
    canvas: "#1D3A2E",
    hairline: "rgba(242,230,216,0.14)",
    ink: "#F2E6D8",
    secondary: "#A9C2B4",
    accent: "#F2B233",
    accentSoft: "rgba(242,178,51,0.38)",
    panel: "#26483A",
    chip: "rgba(14,32,24,0.80)",
    dimMask: "rgba(18,40,30,0.84)",
    pen: "#E2553F",
    leaks: [],
  },
  optical: {
    grain: 0.1, grainStepFrames: 2, vignette: 0.22, gridOpacity: 0,
    blobs: { colors: ["#2F5E47", "#3F7A62", "#173126"], opacity: 0.45, size: 1200, speed: 0.25 },
    texture: { file: "public/assets/textures/texturelabs/Texturelabs_Grunge_352M.jpg", strength: 0.22, blend: "overlay" },
  },
  art: { paper: "#3D6352", ink: "#0E1F18" },
  paper: { ...base.paper, accent: "#F2B233", accentSoft: "rgba(242,178,51,0.40)" },
};
