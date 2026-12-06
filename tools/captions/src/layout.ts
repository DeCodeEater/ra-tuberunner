import type { Caption, CaptionStyle } from "./types";

export type LineWord = {
  text: string;
  start: number; // spoken time (s)
  end: number;
  glyphX0: number; // px from line start, glyph widths only (no letter spacing)
  glyphX1: number;
  chars0: number; // characters before the word in the line
  chars1: number;
};

export type Line = { text: string; glyphWidth: number; chars: number; words: LineWord[] };

export type CaptionLayout = { lines: Line[]; capTopOffset: number };

let ctx: CanvasRenderingContext2D | null = null;

export const fontString = (s: CaptionStyle) =>
  `${s.italic ? "italic " : ""}${s.fontWeight} ${s.fontSize}px "${s.fontFamily}"`;

const glyphWidth = (text: string, s: CaptionStyle) => {
  if (!ctx) ctx = document.createElement("canvas").getContext("2d");
  ctx!.font = fontString(s);
  return ctx!.measureText(text).width;
};

// Distance from the top of a line box (line-height = linePitch) down to the cap top.
const capTopInLineBox = (s: CaptionStyle) => {
  if (!ctx) ctx = document.createElement("canvas").getContext("2d");
  ctx!.font = fontString(s);
  const m = ctx!.measureText("H");
  const asc = m.fontBoundingBoxAscent;
  const desc = m.fontBoundingBoxDescent;
  const halfLeading = (s.linePitch - (asc + desc)) / 2;
  return halfLeading + asc - m.actualBoundingBoxAscent;
};

// Width of a line as CSS draws it with letter spacing `track` (trailing spacing cancelled).
export const lineWidth = (l: Line, track: number) => l.glyphWidth + track * Math.max(0, l.chars - 1);

const makeLine = (words: Caption["words"], s: CaptionStyle): Line => {
  const text = words.map((w) => w.text).join(" ");
  const out: LineWord[] = [];
  let chars = 0;
  for (const w of words) {
    const before = text.slice(0, chars);
    const x0 = chars ? glyphWidth(before, s) : 0;
    const x1 = glyphWidth(text.slice(0, chars + w.text.length), s);
    out.push({ text: w.text, start: w.start, end: w.end, glyphX0: x0, glyphX1: x1, chars0: chars, chars1: chars + w.text.length });
    chars += w.text.length + 1;
  }
  return { text, glyphWidth: glyphWidth(text, s), chars: text.length, words: out };
};

// One line if it fits; otherwise two lines, bottom-heavy (line 1 no longer than line 2),
// as balanced as possible. Falls back to greedy lines for anything longer.
export const layoutCaption = (cap: Caption, s: CaptionStyle): CaptionLayout => {
  const words = cap.words;
  const capTopOffset = capTopInLineBox(s);
  const one = makeLine(words, s);
  if (lineWidth(one, s.trackEnd) <= s.maxLineWidth || words.length < 2) return { lines: [one], capTopOffset };

  let best: Line[] | null = null;
  let bestScore = Infinity;
  for (let k = 1; k < words.length; k++) {
    const a = makeLine(words.slice(0, k), s);
    const b = makeLine(words.slice(k), s);
    const wa = lineWidth(a, s.trackEnd);
    const wb = lineWidth(b, s.trackEnd);
    if (Math.max(wa, wb) > s.maxLineWidth) continue;
    // prefer line 1 <= line 2, then the most balanced split
    const score = (wa <= wb ? 0 : 10000) + Math.abs(wb - wa);
    if (score < bestScore) {
      bestScore = score;
      best = [a, b];
    }
  }
  if (best) return { lines: best, capTopOffset };

  const lines: Line[] = [];
  let cur: Caption["words"] = [];
  for (const w of words) {
    const trial = makeLine([...cur, w], s);
    if (cur.length && lineWidth(trial, s.trackEnd) > s.maxLineWidth) {
      lines.push(makeLine(cur, s));
      cur = [w];
    } else cur.push(w);
  }
  if (cur.length) lines.push(makeLine(cur, s));
  return { lines, capTopOffset };
};
