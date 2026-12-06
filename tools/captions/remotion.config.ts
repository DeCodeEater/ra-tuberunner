import { Config } from "@remotion/cli/config";

Config.setEntryPoint("./src/index.ts");
// Transparent overlay: PNG frames into ProRes 4444 with alpha.
Config.setVideoImageFormat("png");
Config.setCodec("prores");
Config.setProResProfile("4444");
Config.setPixelFormat("yuva444p10le");
