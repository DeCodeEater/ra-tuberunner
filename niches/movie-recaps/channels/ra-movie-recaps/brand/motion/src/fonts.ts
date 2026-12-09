import "@fontsource/cormorant-garamond/600.css";
import "@fontsource/cormorant-sc/600.css";
import "@fontsource/inter/500.css";
import "@fontsource/inter/600.css";
import "@fontsource/playfair-display/500.css";
import "@fontsource/playfair-display-sc/400.css";
import "@fontsource/montserrat/600.css";
import { useEffect, useState } from "react";
import { continueRender, delayRender } from "remotion";

// Hold the frame until every face it uses has loaded, so no frame renders in a fallback font.
export const useFonts = (faces: { family: string; weight: number }[], sample: string) => {
  const [handle] = useState(() => delayRender("Loading fonts"));
  useEffect(() => {
    Promise.all(faces.map((f) => document.fonts.load(`${f.weight} 64px "${f.family}"`, sample)))
      .then(() => document.fonts.ready)
      .then(() => continueRender(handle))
      .catch((e) => {
        console.warn("Font load failed", e);
        continueRender(handle);
      });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
};
