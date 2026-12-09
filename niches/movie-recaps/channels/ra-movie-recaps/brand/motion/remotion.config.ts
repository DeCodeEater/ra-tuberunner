import { Config } from "@remotion/cli/config";

Config.setEntryPoint("./src/index.ts");
// PNG frames so name tags keep their alpha. Codec is chosen per render (see README): ProRes 4444 for name tags,
// H.264 for chapter cards (opaque).
Config.setVideoImageFormat("png");
