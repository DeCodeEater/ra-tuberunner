import React from "react";
import { Composition } from "remotion";
import { WipeCaptions } from "./WipeCaptions";
import type { Props } from "./types";

const demo: Props = {
  width: 1080,
  height: 1080,
  fps: 30,
  duration: 4,
  captions: [
    {
      start: 0.2,
      end: 2.3,
      text: "HE GRABBED A MACHETE AND STARTED CHECKING THEM ONE BY ONE",
      words: "HE GRABBED A MACHETE AND STARTED CHECKING THEM ONE BY ONE".split(" ").map((w, i) => ({
        text: w,
        start: 0.2 + i * 0.19,
        end: 0.2 + (i + 1) * 0.19,
      })),
    },
    {
      start: 2.5,
      end: 3.9,
      text: "SWEAT RAN DOWN JACK'S FOREHEAD",
      words: "SWEAT RAN DOWN JACK'S FOREHEAD".split(" ").map((w, i) => ({
        text: w,
        start: 2.5 + i * 0.26,
        end: 2.5 + (i + 1) * 0.26,
      })),
    },
  ],
};

export const RemotionRoot: React.FC = () => (
  <Composition
    id="WipeCaptions"
    component={WipeCaptions}
    width={1080}
    height={1080}
    fps={30}
    durationInFrames={120}
    defaultProps={demo}
    calculateMetadata={({ props }) => ({
      width: props.width,
      height: props.height,
      fps: props.fps,
      durationInFrames: Math.max(1, Math.ceil(props.duration * props.fps)),
    })}
  />
);
