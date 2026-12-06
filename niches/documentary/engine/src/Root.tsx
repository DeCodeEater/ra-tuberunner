import React from "react";
import { Composition } from "remotion";
import { SelfTest } from "./selftest/SelfTest";
import { PartitionWorld } from "./videos/test-partition-1947/World";
import TL_PART from "./videos/test-partition-1947/timeline.json";
// VIDEO-REGISTRY: Claude adds one <Composition> per video below (id = slug in PascalCase, duration from timeline.json).
export const Root: React.FC = () => <>
  <Composition id="SelfTest" component={SelfTest} width={1920} height={1080} fps={30} durationInFrames={120} />
  <Composition id="TestPartition1947" component={PartitionWorld} width={1920} height={1080} fps={30} durationInFrames={Math.ceil(TL_PART.duration * 30)} />
</>;
