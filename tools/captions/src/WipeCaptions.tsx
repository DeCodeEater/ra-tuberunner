import "@fontsource/jost/800-italic.css";
import React, { useEffect, useMemo, useState } from "react";
import { AbsoluteFill, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { fontString, layoutCaption, lineWidth, type CaptionLayout, type Line } from "./layout";
import { JOST_FALLBACK, YANDOU_STYLE, shadowReach, textShadowCss } from "./style";
import type { Caption, CaptionStyle, Props } from "./types";

// Room around the text inside the masked box, for the italic overhang and the shadow (the mask clips
// anything outside it).
const padFor = (s: CaptionStyle) => {
  const reach = shadowReach(s);
  return { PAD_X: Math.max(18, reach + 6), PAD_Y: Math.max(14, reach) };
};

const clamp = (v: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, v));

// Piecewise-linear front through (time, px) knots, extrapolated at speed v outside them.
const frontAt = (knots: [number, number][], t: number, v: number) => {
  const first = knots[0];
  const last = knots[knots.length - 1];
  if (t <= first[0]) return first[1] - v * (first[0] - t);
  for (let k = 1; k < knots.length; k++) {
    const [t1, x1] = knots[k];
    if (t <= t1) {
      const [t0, x0] = knots[k - 1];
      return t1 <= t0 ? x1 : x0 + ((x1 - x0) * (t - t0)) / (t1 - t0);
    }
  }
  return last[1] + v * (t - last[0]);
};

const lineKnots = (line: Line, track: number, map: (t: number) => number, soft: number) => {
  const knots: [number, number][] = [];
  let px = -Infinity;
  let pt = -Infinity;
  const push = (t: number, x: number) => {
    pt = Math.max(pt, t);
    px = Math.max(px, x);
    knots.push([pt, px]);
  };
  for (const w of line.words) {
    push(map(w.start), w.glyphX0 + track * w.chars0);
    push(map(w.end), w.glyphX1 + track * Math.max(0, w.chars1 - 1) + soft / 2);
  }
  const dt = knots[knots.length - 1][0] - knots[0][0];
  const dx = knots[knots.length - 1][1] - knots[0][1];
  const v = dt > 0.05 && dx > 0 ? dx / dt : 1500;
  return { knots, v };
};

const CaptionView: React.FC<{ cap: Caption; layout: CaptionLayout; s: CaptionStyle; t: number; width: number }> = ({
  cap,
  layout,
  s,
  t,
  width,
}) => {
  const T0 = cap.start;
  const T1 = cap.end;
  const n = layout.lines.length;
  const p = clamp((t - T0) / Math.max(0.001, T1 - T0), 0, 1);
  const track = s.trackStart + (s.trackEnd - s.trackStart) * p;
  const { PAD_X, PAD_Y } = padFor(s);
  const shadow = textShadowCss(s);

  const eraseTotal = s.eraseLine + (n - 1) * s.eraseLineDelay;
  const lastEnd = Math.max(...cap.words.map((w) => w.end));
  const L = Math.max(0.001, lastEnd - T0);
  const avail = T1 - eraseTotal - s.minHold - T0;
  // In step with the voice at the first word, then speeding up so the last word is solid
  // after kEnd of its spoken time (Yandou's reveal accelerates the same way).
  const kEnd = clamp(Math.min(s.revealFraction, avail / L), 0.5, 1);
  const c = 1 - kEnd;
  const map = (tw: number) => {
    const d = clamp(tw - T0, 0, L);
    return T0 + d * (1 - (c * d) / L) + Math.max(0, tw - lastEnd);
  };

  return (
    <>
      {layout.lines.map((line, i) => {
        const w = lineWidth(line, track);
        const { knots, v } = lineKnots(line, track, map, s.revealSoftPx);
        const lastKnot = knots[knots.length - 1][0];
        // keep moving after the last word until the whole line is solid
        const frontPx = (tt: number) => Math.max(frontAt(knots, tt, v), tt > lastKnot ? w + s.revealSoftPx : -Infinity);
        const h = frontPx(t);
        const soft = s.revealSoftPx;
        // The ghost previews what the front reaches in the next ghostLead seconds, fading with time-to-reveal.
        const stops = [`#000 ${PAD_X + h - soft / 2}px`, `rgba(0,0,0,${s.ghostAlpha}) ${PAD_X + h + soft / 2}px`];
        let prev = PAD_X + h + soft / 2;
        for (let j = 1; j <= 4; j++) {
          const x = Math.max(prev + 0.5, PAD_X + frontPx(t + (s.ghostLead * j) / 4) + soft / 2);
          stops.push(`rgba(0,0,0,${(s.ghostAlpha * (1 - j / 4)).toFixed(3)}) ${x}px`);
          prev = x;
        }
        const reveal = `linear-gradient(to right, ${stops.join(", ")})`;

        const eEnd = T1 - (n - 1 - i) * s.eraseLineDelay;
        const eStart = eEnd - s.eraseLine;
        const q = clamp((t - eStart) / s.eraseLine, 0, 1);
        const e = -s.eraseSoftPx + q * (w + s.eraseSoftPx + PAD_X);
        const erase = `linear-gradient(to right, rgba(0,0,0,0) ${PAD_X + e}px, #000 ${PAD_X + e + s.eraseSoftPx}px)`;

        const top = s.capTopY - layout.capTopOffset + i * s.linePitch - PAD_Y;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              top,
              left: 0,
              width,
              display: "flex",
              justifyContent: "center",
              transform: `translateX(${s.centerX - width / 2}px)`,
            }}
          >
            <div style={{ display: "inline-block", maskImage: erase, WebkitMaskImage: erase }}>
              <div
                style={{
                  display: "inline-block",
                  padding: `${PAD_Y}px ${PAD_X}px`,
                  maskImage: reveal,
                  WebkitMaskImage: reveal,
                }}
              >
                <span
                  style={{
                    font: fontString(s),
                    lineHeight: `${s.linePitch}px`,
                    letterSpacing: `${track}px`,
                    marginRight: -track,
                    color: s.color,
                    textShadow: shadow,
                    whiteSpace: "pre",
                    display: "inline-block",
                  }}
                >
                  {line.text}
                </span>
              </div>
            </div>
          </div>
        );
      })}
    </>
  );
};

export const WipeCaptions: React.FC<Props> = ({ captions, style, width }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const wanted = useMemo(() => ({ ...YANDOU_STYLE, ...(style ?? {}) }), [style]);
  const [s, setS] = useState<CaptionStyle>(wanted);

  const [handle] = useState(() => delayRender("Loading caption font"));
  const [ready, setReady] = useState(false);
  useEffect(() => {
    const sample = Array.from(new Set(captions.map((c) => c.text).join(""))).join("") || "A";
    const load = async () => {
      let use = wanted;
      if (wanted.fontFile) {
        try {
          const face = new FontFace(wanted.fontFamily, `url("${staticFile(wanted.fontFile)}")`, {
            style: wanted.italic ? "italic" : "normal",
            weight: String(wanted.fontWeight),
          });
          await face.load();
          (document.fonts as unknown as { add: (f: FontFace) => void }).add(face);
        } catch {
          console.warn(`Caption font ${wanted.fontFile} not found in public/; using the Jost fallback.`);
          use = { ...wanted, ...JOST_FALLBACK, fontFile: undefined };
        }
      }
      await document.fonts.load(fontString(use), sample);
      await document.fonts.ready;
      setS(use);
      setReady(true);
      continueRender(handle);
    };
    load();
  }, [captions, wanted, handle]);

  const cap = captions.find((c) => t >= c.start && t < c.end);
  const layout = useMemo(() => (ready && cap ? layoutCaption(cap, s) : null), [ready, cap, s]);

  return (
    <AbsoluteFill style={{ backgroundColor: "transparent" }}>
      {cap && layout ? <CaptionView cap={cap} layout={layout} s={s} t={t} width={width} /> : null}
    </AbsoluteFill>
  );
};
