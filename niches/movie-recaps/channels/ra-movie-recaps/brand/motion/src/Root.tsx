import React from "react";
import { Composition } from "remotion";
import { ChapterCard, type ChapterProps } from "./ChapterCard";
import { NameTag, type NameTagProps } from "./NameTag";

const FPS = 30;

export const RemotionRoot: React.FC = () => (
  <>
    <Composition
      id="ChapterCard"
      component={ChapterCard}
      width={1920}
      height={1080}
      fps={FPS}
      durationInFrames={75}
      defaultProps={{
        numeral: "II",
        title: "No Pity",
        actIndex: 2,
        totalActs: 4,
        withAudio: true,
        fontSet: "A",
      } satisfies ChapterProps}
    />
    <Composition
      id="NameTag"
      component={NameTag}
      width={1920}
      height={1080}
      fps={FPS}
      durationInFrames={75}
      defaultProps={{ name: "Philippe", x: 1180, y: 620, align: "left", fontSet: "A", durationS: 2.5 } satisfies NameTagProps}
      calculateMetadata={({ props }) => ({ durationInFrames: Math.max(15, Math.round(props.durationS * FPS)) })}
    />
  </>
);
