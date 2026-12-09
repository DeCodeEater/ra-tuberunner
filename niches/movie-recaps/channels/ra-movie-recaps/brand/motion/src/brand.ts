// Brand tokens (brand/long-form.md §2) and the two font pairings offered to the user on 2026-12-09.
export const INK = "#000000";
export const PAPER = "#FFFFFF";
export const EMBER = "#D98A2B";

export type FontSet = "A" | "B";
type Face = { family: string; weight: number };
export const FONTS: Record<FontSet, { title: Face; numeral: Face; tag: Face; label: string }> = {
  A: {
    label: "Cormorant Garamond + Inter",
    title: { family: "Cormorant Garamond", weight: 600 },
    numeral: { family: "Cormorant SC", weight: 600 },
    tag: { family: "Inter", weight: 600 },
  },
  B: {
    label: "Playfair Display + Montserrat",
    title: { family: "Playfair Display", weight: 500 },
    numeral: { family: "Playfair Display SC", weight: 400 },
    tag: { family: "Montserrat", weight: 600 },
  },
};
