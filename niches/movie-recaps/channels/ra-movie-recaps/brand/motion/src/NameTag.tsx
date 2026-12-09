import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig, Easing } from "remotion";
import { FONTS, PAPER, type FontSet } from "./brand";
import { useFonts } from "./fonts";

export type NameTagProps = {
  name: string;
  x: number; // anchor in canvas px: where the bar sits
  y: number; // vertical centre of the tag
  align: "left" | "right"; // which side of the bar the name opens to
  fontSet: FontSet;
  durationS: number; // match the shot the tag sits on (brand §4.2: exit on the shot cut)
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Transparent overlay (brand §4.2): a thin paper bar grows, then the name wipes out from it.
// Paper text with a 2 px ink outline and a soft shadow, no box. In 0.25 s; out in 0.2 s at the end.
export const NameTag: React.FC<NameTagProps> = ({ name, x, y, align, fontSet }) => {
  const face = FONTS[fontSet].tag;
  useFonts([face], name);
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const ease = Easing.out(Easing.cubic);
  const bar = interpolate(frame, [0, 0.25 * fps], [0, 1], { ...clamp, easing: ease });
  const wipe = interpolate(frame, [0.08 * fps, 0.45 * fps], [0, 1], { ...clamp, easing: ease });
  const out = interpolate(frame, [durationInFrames - 0.2 * fps, durationInFrames], [1, 0], clamp);
  const left = align === "left";
  const clip = left ? `inset(-20% ${100 - wipe * 100}% -20% 0)` : `inset(-20% 0 -20% ${100 - wipe * 100}%)`;
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <div style={{ position: "absolute", left: x - 1.5, top: y - 30, width: 3, height: 60, backgroundColor: PAPER,
                    transform: `scaleY(${bar})`, boxShadow: "0 0 10px rgba(0,0,0,0.55)" }} />
      <div style={{ position: "absolute", top: y, transform: `translateY(-50%) translateX(${(left ? 1 : -1) * (1 - wipe) * -14}px)`,
                    ...(left ? { left: x + 20 } : { right: 1920 - x + 20 }), clipPath: clip,
                    fontFamily: face.family, fontWeight: face.weight, fontSize: 52, color: PAPER, letterSpacing: "0.02em",
                    lineHeight: 1, whiteSpace: "nowrap", WebkitTextStroke: "2px rgba(0,0,0,0.85)", paintOrder: "stroke fill",
                    textShadow: "0 2px 4px rgba(0,0,0,0.6), 0 0 22px rgba(0,0,0,0.45)" }}>
        {name}
      </div>
    </AbsoluteFill>
  );
};
