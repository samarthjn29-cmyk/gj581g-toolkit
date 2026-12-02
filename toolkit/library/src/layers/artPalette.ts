import { useTheme } from "../themes";
import type { Theme } from "../themes";

// The one palette every drawn-art component takes its colours from (Sam, 29 Nov 2026: "Whatever art we create the color
// pallette of the same should match the overall color pallette of the entire video so that things doesn't seem out of
// alignment"). Used by ScreenprintLandscape (VIS-063) and AbstractBrushPlate (VIS-064), and by any art made later.
// Nothing here is a free colour: every value is the theme's own canvas, ink, accent or colour-field family, or a mix of
// those with each other, so a plate on LOK-033 is built from the same cream, ink, tomato and peach family as the cards
// around it. A theme with no colour fields gets tints of its accent instead. A dark theme uses its paper palette.

type RGB = [number, number, number];

const toRgb = (c: string): RGB => {
  const s = c.trim();
  if (s.startsWith("#")) {
    const h = s.length === 4 ? s.slice(1).split("").map((x) => x + x).join("") : s.slice(1, 7);
    return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)];
  }
  const m = s.match(/rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)/);
  if (m) return [Number(m[1]), Number(m[2]), Number(m[3])];
  return [128, 128, 128];
};

const toHex = ([r, g, b]: RGB) =>
  "#" + [r, g, b].map((v) => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, "0")).join("").toUpperCase();

/** mix a toward b by t (0 = a, 1 = b) */
export const mixHex = (a: string, b: string, t: number) => {
  const x = toRgb(a);
  const y = toRgb(b);
  return toHex([x[0] + (y[0] - x[0]) * t, x[1] + (y[1] - x[1]) * t, x[2] + (y[2] - x[2]) * t]);
};

/** turn a colour's hue by deg and set its lightness/saturation scale (stays in the accent's own family when deg is small) */
export const shiftHue = (c: string, deg: number, lightMul = 1, satMul = 1) => {
  const [r, g, b] = toRgb(c).map((v) => v / 255) as RGB;
  const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
  let h = 0;
  const l0 = (mx + mn) / 2;
  const d = mx - mn;
  const s0 = d === 0 ? 0 : d / (1 - Math.abs(2 * l0 - 1));
  if (d) h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4;
  h = (h * 60 + deg + 360) % 360;
  const l = Math.min(0.95, l0 * lightMul), s = Math.min(1, s0 * satMul);
  const C = (1 - Math.abs(2 * l - 1)) * s, X = C * (1 - Math.abs(((h / 60) % 2) - 1)), m = l - C / 2;
  const [a, bb, cc] = h < 60 ? [C, X, 0] : h < 120 ? [X, C, 0] : h < 180 ? [0, C, X] : h < 240 ? [0, X, C] : h < 300 ? [X, 0, C] : [C, 0, X];
  return toHex([(a + m) * 255, (bb + m) * 255, (cc + m) * 255]);
};

export type ArtPalette = {
  paper: string; // the ground
  paperShade: string; // a shade of the ground for worn edges
  ink: string; // lines, hatching, dry-brush stripes
  accent: string; // the theme accent: the one hot colour on a plate
  accentDeep: string; // accent toward ink
  rust: string; // deep shadow tone: accent well toward ink
  coral: string; // colour-field 1
  coralDeep: string;
  peach: string; // colour-field 2
  sand: string; // colour-field 3
  sandDeep: string;
  blush: string; // colour-field 4, the lightest
  sunGold: string; // the sun's yellow: the accent turned ~32 degrees toward yellow (Sam, 29 Nov 2026: "a mix of orange and yellow")
  sunOrange: string; // halfway between the accent and the gold
  flowerPink: string; // the geranium's own light pink (Sam, 29 Nov 2026), a story colour: the accent turned toward pink and lightened
  flowerPinkDeep: string;
  /** every colour above except paper, for the conformance check */
  all: string[];
};

export const artPaletteFrom = (theme: Theme): ArtPalette => {
  const c = { ...theme.colors, ...(theme.optical.blobs ? {} : theme.paper ?? {}) };
  const light = (() => {
    const [r, g, b] = toRgb(theme.colors.canvas);
    return (r * 299 + g * 587 + b * 114) / 1000 > 128;
  })();
  const paper = theme.art?.paper ?? (light ? theme.colors.canvas : theme.paper?.canvas ?? theme.colors.panel);
  const ink = theme.art?.ink ?? (light ? theme.colors.ink : theme.paper?.ink ?? "#1E1A17");
  const accent = c.accent.startsWith("#") ? c.accent : toHex(toRgb(c.accent));
  const blobs = theme.optical.blobs?.colors;
  const coral = blobs?.[0] ?? mixHex(accent, paper, 0.45);
  const peach = blobs?.[1] ?? mixHex(accent, paper, 0.72);
  const sand = blobs?.[2] ?? mixHex(accent, paper, 0.6);
  const blush = blobs?.[3] ?? mixHex(accent, paper, 0.86);
  const p: ArtPalette = {
    paper,
    paperShade: mixHex(paper, ink, 0.07),
    ink,
    accent,
    accentDeep: mixHex(accent, ink, 0.22),
    rust: mixHex(accent, ink, 0.5),
    coral,
    coralDeep: mixHex(coral, ink, 0.2),
    peach,
    sand,
    sandDeep: mixHex(sand, ink, 0.2),
    blush,
    sunGold: shiftHue(accent, 32, 1.12),
    sunOrange: mixHex(accent, shiftHue(accent, 32, 1.12), 0.45),
    flowerPink: shiftHue(accent, -24, 1.42, 0.9),
    flowerPinkDeep: shiftHue(accent, -22, 1.18, 0.8),
    all: [],
  };
  p.all = [p.paper, p.paperShade, p.ink, p.accent, p.accentDeep, p.rust, p.coral, p.coralDeep, p.peach, p.sand, p.sandDeep, p.blush, p.sunGold, p.sunOrange, p.flowerPink, p.flowerPinkDeep];
  return p;
};

export const useArtPalette = () => artPaletteFrom(useTheme());

// Episode 2 pigments (Sam, 2 Dec 2026: "Use a lot more colors in the art." / "I want to make the video feel more lively
// and more richer and vibrant ... using better colors and not dull colors."). True pigment colours for art styles whose
// colour IS the style (a cyanotype is Prussian blue), used at full strength instead of being pulled into the theme's
// muted family. The theme's saffron stays the one accent across them.
export const PIGMENTS = {
  prussian: "#1550A8", // a fresh cyanotype's blue
  prussianDeep: "#0A2F6E",
  prussianLight: "#3E7FD0",
  cyanWhite: "#EEF5FC", // the pale print where something lay on the sheet
  ochre: "#D9892B", // bench wood
  ochreDeep: "#9C5418",
  vermilion: "#E5432B",
  leafGreen: "#2F8F4E",
  // hand-coloured engraving (VIS-078, Sam 2 Dec 2026: "Go with the hand coloured engraving.")
  laidPaper: "#F4EAD5",
  engraverInk: "#24180F",
  sapGreen: "#3E9A45",
  amber: "#E8A93A",
  rose: "#E77B86",
  parchmentWash: "#F2D9A8",
  // VIS-079..081 (2 Dec 2026): the speck, geranium and study scenes and the reported colours' defaults
  paynesGrey: "#5E7690", // the steel of the tweezers (a blue-grey wash)
  sepia: "#7A4526", // the dried speck and the fragments
  madder: "#D9536E", // the zonal geranium's pink (rose madder)
  cerulean: "#7FB3E6", // default reported day colour of the geranium (sky-blue): a data colour, normally passed as a prop
  scarletLake: "#C8352A", // default reported candle colour (red): a data colour, normally passed as a prop
  nightGlaze: "#1B2B4A", // the study at night: a deep indigo glaze over the plate
} as const;
