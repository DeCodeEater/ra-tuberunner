import React from "react";
import {
  AbsoluteFill,
  Audio,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { EMBER, FONTS, PAPER, type FontSet } from "./brand";
import { useFonts } from "./fonts";

export type ChapterProps = {
  numeral: string;
  title: string;
  actIndex?: number;
  totalActs?: number;
  withAudio?: boolean;
  fontSet?: FontSet;
};

const CLAMP = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

const toTwoDigits = (n: number) => String(n).padStart(2, "0");

/**
 * Deterministic subtle SVG grain overlay so dark backgrounds feel tactile rather than flat digital black.
 */
const GrainOverlay: React.FC<{ frame: number; opacity?: number }> = ({ frame, opacity = 0.045 }) => {
  const shiftX = ((frame * 37) % 120) - 60;
  const shiftY = ((frame * 53) % 120) - 60;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity, mixBlendMode: "screen" }}>
      <svg width="100%" height="100%" style={{ transform: `translate(${shiftX}px, ${shiftY}px) scale(1.15)` }}>
        <filter id="ra-grain">
          <feTurbulence type="fractalNoise" baseFrequency="0.72" numOctaves="2" seed={17} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width="100%" height="100%" filter="url(#ra-grain)" />
      </svg>
    </AbsoluteFill>
  );
};

// VelvetPrestige chapter card (brand §4.4): deep obsidian backdrop with warm ember bokeh & grain,
// CHAPTER overline, ember numeral, glowing ember hairline with specular sweep, masked word-by-word title,
// and optional act-progress pips.
export const ChapterCard: React.FC<ChapterProps> = ({
  numeral,
  title,
  actIndex,
  totalActs,
  withAudio = true,
  fontSet = "A",
}) => {
  const f = FONTS[fontSet];
  useFonts(
    [f.title, f.numeral, { family: "Inter", weight: 500 }],
    numeral + title + "CHAPTER ACT OF 0123456789",
  );

  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();

  // Global entrance/exhale
  const enterOpacity = interpolate(frame, [0, 8], [0, 1], CLAMP);
  const exitProgress = interpolate(frame, [62, durationInFrames], [0, 1], CLAMP);
  const exitOpacity = interpolate(exitProgress, [0, 1], [1, 0], CLAMP);
  const exitBlur = interpolate(exitProgress, [0, 1], [0, 4], CLAMP);
  const cardOpacity = Math.min(enterOpacity, exitOpacity);

  // Subtle continuous camera push
  const cameraScale = interpolate(frame, [0, durationInFrames], [1.0, 1.038], CLAMP);

  // Center ember hairline (0-16f expand, 62-75f softly retract)
  const ruleSpring = spring({ frame, fps, config: { damping: 24, stiffness: 120 } });
  const ruleRetract = interpolate(frame, [62, durationInFrames], [1, 0.25], CLAMP);
  const ruleWidth = 440 * ruleSpring * ruleRetract;

  // Numeral drops down from behind clip-mask above the rule (6-26f)
  const numeralSpring = spring({ frame: frame - 6, fps, config: { damping: 22, stiffness: 115 } });
  const numeralY = interpolate(numeralSpring, [0, 1], [-76, 0], CLAMP);
  const numeralOpacity = interpolate(frame, [6, 15], [0, 1], CLAMP);
  const numeralBlur = interpolate(frame, [6, 22], [6, 0], CLAMP);

  // Title words rise up word-by-word from behind clip-mask below the rule (6-26f, staggered 4f)
  const words = title.split(" ");
  const titleFontSize = title.length > 13 ? 156 : 188;
  const titleWordGap = Math.round(titleFontSize * 0.24);

  // Act pips + micro-label settle (14-32f)
  const footerOpacity = interpolate(frame, [14, 28], [0, 1], CLAMP);
  const footerY = interpolate(frame, [14, 30], [10, 0], CLAMP);

  // Specular light sweep across divider (20-56f)
  const sweepProgress = interpolate(frame, [20, 56], [-0.3, 1.3], CLAMP);
  const sweepLeftPct = sweepProgress * 100;

  // Procedural warm bokeh orb drift
  const orb1X = interpolate(frame, [0, durationInFrames], [34, 39]);
  const orb1Y = interpolate(frame, [0, durationInFrames], [42, 37]);
  const orb2X = interpolate(frame, [0, durationInFrames], [68, 62]);
  const orb2Y = interpolate(frame, [0, durationInFrames], [62, 57]);
  const orb3X = interpolate(frame, [0, durationInFrames], [52, 48]);
  const orb3Y = interpolate(frame, [0, durationInFrames], [26, 32]);

  const showActProgress = actIndex != null && totalActs != null && totalActs > 0;

  return (
    <AbsoluteFill style={{ backgroundColor: "#030304", overflow: "hidden", alignItems: "center", justifyContent: "center" }}>
      {withAudio && <Audio src={staticFile("sfx/velvet_prestige.wav")} volume={0.75} />}

      {/* Warm obsidian ambient spotlight */}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse 65% 55% at 50% 50%, rgba(217, 138, 43, 0.08) 0%, rgba(16, 11, 6, 0.35) 45%, rgba(3, 3, 4, 1) 85%)",
          opacity: cardOpacity,
        }}
      />

      {/* 3 slow-drifting warm ember procedural bokeh orbs */}
      <AbsoluteFill style={{ opacity: cardOpacity, pointerEvents: "none" }}>
        <div
          style={{
            position: "absolute",
            left: `${orb1X}%`,
            top: `${orb1Y}%`,
            width: 740,
            height: 740,
            transform: "translate(-50%, -50%)",
            borderRadius: "50%",
            background: "radial-gradient(circle, rgba(217, 138, 43, 0.16) 0%, rgba(217, 138, 43, 0) 70%)",
            filter: "blur(64px)",
          }}
        />
        <div
          style={{
            position: "absolute",
            left: `${orb2X}%`,
            top: `${orb2Y}%`,
            width: 640,
            height: 640,
            transform: "translate(-50%, -50%)",
            borderRadius: "50%",
            background: "radial-gradient(circle, rgba(196, 108, 28, 0.13) 0%, rgba(196, 108, 28, 0) 72%)",
            filter: "blur(56px)",
          }}
        />
        <div
          style={{
            position: "absolute",
            left: `${orb3X}%`,
            top: `${orb3Y}%`,
            width: 520,
            height: 520,
            transform: "translate(-50%, -50%)",
            borderRadius: "50%",
            background: "radial-gradient(circle, rgba(242, 178, 99, 0.10) 0%, rgba(242, 178, 99, 0) 70%)",
            filter: "blur(48px)",
          }}
        />
      </AbsoluteFill>

      <GrainOverlay frame={frame} opacity={0.045 * cardOpacity} />

      {/* Hero Typography Block */}
      <div
        style={{
          opacity: cardOpacity,
          transform: `scale(${cameraScale})`,
          filter: exitBlur > 0.05 ? `blur(${exitBlur}px)` : undefined,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          position: "relative",
          padding: "40px 80px",
        }}
      >
        {/* Micro overline */}
        <div
          style={{
            fontFamily: "Inter",
            fontWeight: 500,
            fontSize: 30,
            letterSpacing: "0.42em",
            marginRight: "-0.42em",
            color: "rgba(255, 255, 255, 0.78)",
            textTransform: "uppercase",
            marginBottom: 20,
            opacity: numeralOpacity,
          }}
        >
          CHAPTER {numeral.toUpperCase()}
        </div>

        {/* Masked Roman Numeral dropping down */}
        <div style={{ overflow: "hidden", padding: "6px 28px" }}>
          <div
            style={{
              fontFamily: f.numeral.family,
              fontWeight: f.numeral.weight,
              fontSize: 96,
              lineHeight: 1,
              color: EMBER,
              letterSpacing: "0.26em",
              marginRight: "-0.26em",
              transform: `translateY(${numeralY}px)`,
              opacity: numeralOpacity,
              filter: numeralBlur > 0.1 ? `blur(${numeralBlur}px)` : undefined,
              textShadow: "0 0 28px rgba(217, 138, 43, 0.36)",
            }}
          >
            {numeral.toLowerCase()}
          </div>
        </div>

        {/* Glowing center ember hairline */}
        <div
          style={{
            position: "relative",
            width: ruleWidth,
            height: 3,
            backgroundColor: EMBER,
            margin: "30px 0 38px",
            boxShadow: "0 0 18px rgba(217, 138, 43, 0.58)",
            overflow: "hidden",
          }}
        >
          <div
            style={{
              position: "absolute",
              top: -2,
              left: `${sweepLeftPct}%`,
              width: 130,
              height: 8,
              background: "linear-gradient(90deg, transparent, rgba(255, 240, 210, 0.95), transparent)",
            }}
          />
        </div>

        {/* Masked Title rising word-by-word */}
        <div style={{ overflow: "hidden", padding: "10px 36px 26px" }}>
          <div style={{ display: "flex", gap: titleWordGap, alignItems: "baseline", position: "relative" }}>
            {words.map((word, idx) => {
              const startFrame = 7 + idx * 4;
              const wordSpring = spring({
                frame: frame - startFrame,
                fps,
                config: { damping: 24, stiffness: 115 },
              });
              const wordY = interpolate(wordSpring, [0, 1], [135, 0], CLAMP);
              const wordBlur = interpolate(frame, [startFrame, startFrame + 16], [8, 0], CLAMP);
              const wordOpacity = interpolate(frame, [startFrame, startFrame + 9], [0, 1], CLAMP);
              return (
                <span
                  key={`${word}-${idx}`}
                  style={{
                    display: "inline-block",
                    fontFamily: f.title.family,
                    fontWeight: f.title.weight,
                    fontSize: titleFontSize,
                    lineHeight: 1.02,
                    color: PAPER,
                    letterSpacing: "0.03em",
                    transform: `translateY(${wordY}px)`,
                    opacity: wordOpacity,
                    filter: wordBlur > 0.1 ? `blur(${wordBlur}px)` : undefined,
                    textShadow: "0 8px 36px rgba(0, 0, 0, 0.65)",
                  }}
                >
                  {word}
                </span>
              );
            })}
          </div>
        </div>

        {/* Minimal Act-Progress Pips + Micro Label */}
        {showActProgress && (
          <div
            style={{
              marginTop: 44,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: 18,
              opacity: footerOpacity,
              transform: `translateY(${footerY}px)`,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
              {Array.from({ length: totalActs }).map((_, idx) => {
                const actNum = idx + 1;
                const isPast = actNum < actIndex;
                const isCurrent = actNum === actIndex;
                return (
                  <div
                    key={actNum}
                    style={{
                      width: isCurrent ? 44 : 12,
                      height: 12,
                      borderRadius: 999,
                      backgroundColor: isCurrent ? EMBER : isPast ? "rgba(217, 138, 43, 0.45)" : "rgba(255, 255, 255, 0.22)",
                      boxShadow: isCurrent ? "0 0 16px rgba(217, 138, 43, 0.78)" : undefined,
                    }}
                  />
                );
              })}
            </div>
            <div
              style={{
                fontFamily: "Inter",
                fontWeight: 500,
                fontSize: 26,
                letterSpacing: "0.36em",
                marginRight: "-0.36em",
                color: "rgba(255, 255, 255, 0.70)",
              }}
            >
              ACT {toTwoDigits(actIndex)} OF {toTwoDigits(totalActs)}
            </div>
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
