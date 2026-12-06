export type Word = { text: string; start: number; end: number };

export type Caption = {
  start: number; // seconds on the video timeline
  end: number;
  text: string; // already upper-cased if the style wants caps
  words: Word[]; // one per space-separated token of `text`, absolute seconds
};

export type CaptionStyle = {
  fontFamily: string;
  fontFile?: string; // font file under public/ (e.g. fonts/futura-bold-oblique.otf); loaded as fontFamily
  fontWeight: number;
  italic: boolean;
  fontSize: number; // px
  color: string;
  // Dark shadow behind the text, three soft layers in shadowColor (no stroke/outline).
  // px at 1080x1080. Opacity 0 turns a layer off; above 1 stacks copies for a denser glow.
  // textShadowCss() in style.ts builds the CSS.
  shadowColor: string; // hex, e.g. "#000000"
  shadowX: number; // drop shadow offset (down-right is positive)
  shadowY: number;
  shadowBlur: number;
  shadowOpacity: number;
  rimBlur: number; // tight dark glow hugging the glyph edges
  rimOpacity: number;
  glowBlur: number; // wide soft dark glow around the words
  glowOpacity: number;
  capTopY: number; // px from the top of the frame to the cap top of line 1
  linePitch: number; // px between baselines
  centerX: number; // px
  maxLineWidth: number; // px, measured at trackEnd; longer captions wrap to 2 lines
  trackStart: number; // letter spacing (px) when the caption appears
  trackEnd: number; // letter spacing (px) when it disappears (linear in between)
  // Reveal: solid white behind the front, a faint "ghost" of the next words ahead of it.
  revealFraction: number; // the front reaches each word this fraction of the way from caption start to the word's spoken time
  revealSoftPx: number; // width of the step from solid to ghost
  ghostAlpha: number; // opacity of the ghost right ahead of the front
  ghostLead: number; // s: the ghost shows what the front reaches within this time, fading to 0
  minHold: number; // s, fully revealed before the erase starts
  // Erase: left-to-right soft wipe out at the end of the caption, line by line.
  eraseLine: number; // s per line
  eraseLineDelay: number; // s between lines
  eraseSoftPx: number;
};

export type Props = {
  width: number;
  height: number;
  fps: number;
  duration: number; // s
  style?: Partial<CaptionStyle>;
  captions: Caption[];
};
