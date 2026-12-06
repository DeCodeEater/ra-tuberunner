import type { CaptionStyle } from "./types";

// Yandou (烟斗侃故事) caption, measured from 1080p frames on 2026-12-05.
// See niches/movie-recaps/research/2026-12-05-yandou-caption-calibration/README.md.
// Their face is Futura Bold Oblique. It is a commercial font: put your own licensed copy at
// public/fonts/futura-bold-oblique.otf (gitignored). Without it the render falls back to Jost.
export const YANDOU_STYLE: CaptionStyle = {
  fontFamily: "Futura Caption",
  fontFile: "fonts/futura-bold-oblique.otf",
  fontWeight: 700,
  italic: true,
  fontSize: 31.3, // cap height ~23.5 px
  color: "#FFFFFF",
  // Dark shadow/glow, all black, no hard outline (2026-12-05). Yandou's text has a thin soft dark rim
  // and a wider dark haze as well as the down-right drop shadow; the drop alone washed out on sand.
  shadowColor: "#000000",
  shadowX: 2,
  shadowY: 2,
  shadowBlur: 4,
  shadowOpacity: 0.6,
  rimBlur: 2,
  rimOpacity: 1.8, // above 1 stacks copies: a denser rim that stays soft
  glowBlur: 14,
  glowOpacity: 0.9,
  capTopY: 626.5,
  linePitch: 36,
  centerX: 540,
  maxLineWidth: 790,
  trackStart: 0,
  trackEnd: 4.2,
  revealFraction: 0.72,
  revealSoftPx: 24,
  ghostAlpha: 0.5,
  ghostLead: 0.25,
  minHold: 0.12,
  eraseLine: 0.26,
  eraseLineDelay: 0.18,
  eraseSoftPx: 280,
};

const rgba = (hex: string, a: number) => {
  const h = hex.replace("#", "");
  const n = parseInt(h.length === 3 ? [...h].map((c) => c + c).join("") : h, 16);
  return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${+a.toFixed(3)})`;
};

const shadowLayers = (s: CaptionStyle) =>
  [
    { x: s.shadowX, y: s.shadowY, blur: s.shadowBlur, a: s.shadowOpacity },
    { x: 0, y: 0, blur: s.rimBlur, a: s.rimOpacity },
    { x: 0, y: 0, blur: s.glowBlur, a: s.glowOpacity },
  ].filter((l) => l.a > 0);

// CSS text-shadow for the three layers (drop shadow on top, wide glow at the back). A blurred layer
// thins out at the glyph edge even at opacity 1, so an opacity above 1 stacks copies (1.5 = one
// copy at 1 plus one at 0.5) for a denser glow.
export const textShadowCss = (s: CaptionStyle) =>
  shadowLayers(s)
    .flatMap((l) => {
      const copies = Array.from({ length: Math.floor(l.a) }, () => 1);
      if (l.a % 1 > 0.001) copies.push(l.a % 1);
      return copies.map((a) => `${l.x}px ${l.y}px ${l.blur}px ${rgba(s.shadowColor, a)}`);
    })
    .join(", ") || "none";

// How far the shadow reaches past the glyphs (px). A CSS blur of b px fades out by ~1.25 b.
export const shadowReach = (s: CaptionStyle) =>
  Math.ceil(Math.max(0, ...shadowLayers(s).map((l) => Math.max(Math.abs(l.x), Math.abs(l.y)) + 1.25 * l.blur)));

// Free Futura revival (OFL, bundled via @fontsource/jost), calibrated to the same cap height.
export const JOST_FALLBACK: Partial<CaptionStyle> = {
  fontFamily: "Jost",
  fontWeight: 800,
  italic: true,
  fontSize: 33.5,
};
