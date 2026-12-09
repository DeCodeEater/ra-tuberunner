# Wipe captions

Yandou-style captions for Ra Shorts at 1080×1080. **The default is After Effects 2023** (user decision, 2026-12-08). `ae/ra_wipe_captions.jsx` turns a `captions.json` into live, editable text layers over the CapCut export, and the final `.mp4` comes out of AE's Render Queue. The older Remotion renderer, which burns a transparent overlay `.mov` for CapCut, is kept as a fallback (see the end of this file).

Ra's caption look is recorded in [brand/short-form.md](../../niches/movie-recaps/channels/ra-movie-recaps/brand/short-form.md); the order of work is in that channel's `CHANNEL.md` ("New Short", steps 6, 9, 10). Calibration studies:

- `niches/movie-recaps/research/2026-12-05-yandou-caption-calibration/`: the geometry, measured from Yandou's 1080p frames.
- `niches/movie-recaps/research/2026-12-08-ae-caption-calibration/`: AE against Remotion, and the approved grey glow.

## The look (After Effects defaults)

These are `DEFAULT_STYLE` in `ae/ra_wipe_captions.jsx`. A project can override any of them with a `"style": {...}` object in its `captions.json`. Values are for a 1080-wide comp and scale with comp width.

- **Text:** Futura Bold Oblique (`Futura-BoldOblique`), all caps, white, 31.3 px. A 0.55 px `Simple Choker` (`RA Stroke Slim`) slims the stems a little.
- **Placement:** line 1's cap top at y = 626.5, centred at x = 540, second line 36 px below. One line up to 790 px wide, otherwise a bottom-heavy two-line split (the same rule as `src/layout.ts`).
- **Glow:** dark grey `#3D3D3D` with no hard outline, built from stacked `Drop Shadow` effects. It matches CapCut's glow at Intensity 80% and Range 90%.

  | Effect | Distance | Softness | Opacity | `style` keys |
  |---|---|---|---|---|
  | `RA Glow Core` | 0 | 12 px | 100% | `rimBlur`, `rimOpacity` |
  | `RA Drop` | 2.83 px at 135° (2 px right, 2 px down) | 7 px | 85% | `shadowX/Y`, `shadowBlur`, `shadowOpacity` |
  | `RA Glow Range 1` + `2` | 0 | 46 px | 100% + 55% | `glowBlur`, `glowOpacity` (1.55) |

  An opacity above 1 adds another full-strength copy of that layer, so the glow gets denser without getting harder. Opacity 0 turns a layer off.
- **Motion:**
  - **Grow:** each caption scales smoothly from 100% to 108% while it's up (`scaleGrow`). In two-line captions the line pitch grows with it.
  - **Letter spacing:** widens from 1.2 to 4.2 px per character (`trackStart`, `trackEnd`) through the `RA Tracking` text animator.
  - **Reveal:** a soft left-to-right front, timed to each caption's words, with a ~50% ghost of the next words ahead of it. It finishes about 72% of the way through the caption.
  - **Erase:** wipes out left to right, line by line.

## After Effects 2023 workflow (default)

1. **Get `captions.json`.** Claude writes it with the edit (the project's caption builder). If the user's ChatCut pass moved any narration, Claude re-times it to the narration clips' new start frames on the ChatCut timeline. (`capcut_to_captions.py` below rebuilds it from an old CapCut draft.)
2. **Export from ChatCut** (the editor of record since 2026-12-09): a clean, caption-free 1080×1080, 30 fps, 20–30 Mbps `.mp4` with the final mix (about −8 to −9 LUFS, −1 dBTP). Make sure no caption track is enabled.
3. **In After Effects 2023**, choose `File > Scripts > Run Script File...` and pick `tools/captions/ae/ra_wipe_captions.jsx`. Pick `captions.json`, then either:
   - pick the exported `.mp4` when asked; this builds the `RA Short Final` comp with `RA Captions` on top at 0:00; or
   - cancel that dialog to get a captions-only comp; or
   - have a comp open and active before running the script; `RA Captions` goes on top of it.
4. **Review and fix in `RA Captions`.** Each caption line is a Main text layer (`C12 ...`, or `C12_L1` / `C12_L2` for two lines) with a shy, locked `[Ghost]` layer just below it. The ghost copies the Main layer's text by expression.
   - **Safe to change live:** a typo that keeps the line about the same width, and a layer's in or out point.
   - **Re-run the script instead:** for a reworded line, a different line break, or a timing change of more than a frame or two. The reveal and erase keyframes are computed from each line's measured width and word times, so they won't follow a big text change. Fix the text in `captions.json` or `overrides.json` and run the script again.
   - **Don't reorder or insert layers inside `RA Captions`.** Each ghost reads the layer directly above it (`index - 1`), so a layer moved between them makes the ghost show the wrong text.
5. **Keep the audio at 0 dB** in `RA Short Final` so the exported mix passes through unchanged.
6. **Export once:** add `RA Short Final` to the Render Queue as H.264 and render the final `.mp4`. AE re-encodes the audio, so check its loudness (`ffmpeg -i final.mp4 -af ebur128=peak=true -f null -`): about −8 to −9 LUFS integrated, true peak at or below −1 dBTP. That exact file is the one that goes to the Gate 5 Private-upload test.

A full Short builds in about 25 s ([measured]: Gods of Egypt, 89 captions, 127 lines, 254 layers). The Remotion overlay took about 15 minutes.

### Saving an `.ffx` preset for one-off text

The script handles line wrapping and word-timed reveals. For a single hand-made text layer you can carry the look over with a preset:

1. Run the script once, open `RA Captions` and select a Main layer.
2. Ctrl-select `Text > Animators > RA Tracking`, the effects (`RA Stroke Slim`, `RA Glow Core`, `RA Drop`, `RA Glow Range 1`, `RA Glow Range 2`, `RA Reveal`, `RA Erase`) and, for the grow, `Transform > Scale` and `Position`.
3. Choose `Animation > Save Animation Preset...` and save it as `RA_Movie_Recaps_Caption.ffx` in your AE User Presets folder.

The tracking, reveal, erase and grow keyframes come over at that caption's timing, so stretch them to the new layer's length. The reveal stays a plain wipe, not word-timed.

### Font and performance

- **Font:** Futura is a commercial typeface and isn't in the repo. AE loads `Futura-BoldOblique` from the Windows user fonts (`%LOCALAPPDATA%\Microsoft\Windows\Fonts\futura-bold-oblique.otf`). If it's missing, the script falls back to Jost ExtraBold Italic, then Arial Bold Italic; the closing alert names the font it used, so check it.
- **Disk cache and preview:** set `Edit > Preferences > Media & Disk Cache` to `D:` to keep `C:` clear. Scrub at Half resolution, and switch to Full only to check the glow on bright frames.

## `capcut_to_captions.py`: caption timings from a CapCut draft

From the repo root, with CapCut **closed or the draft copied out first**. `overrides.json` is optional; it holds drops and text fixes.

```bash
uv run python tools/captions/capcut_to_captions.py "<draft folder>/draft_content.json" \
  --out <project>/captions/captions.json --overrides <project>/captions/overrides.json
```

It takes each caption's start and end from CapCut, and uses CapCut's word timings for the rhythm inside a caption. Where those timings are stale (CapCut doesn't update them when it splits a caption), they're re-based, scaled, or replaced by an even split, and the script logs which.

## Remotion overlay (fallback)

Use this only when After Effects isn't available. It renders a transparent 1080×1080 overlay to lay over the CapCut edit. **It still has the 2026-12-05 look** (`src/style.ts`): three black layers (a drop shadow at 2 px, 4 px blur, 60%; a rim at 2 px blur, 1.8; a haze at 14 px blur, 90%), letter spacing 0 → 4.2 px, and no grow or stroke trim. It doesn't match the current brand look.

Without a licensed Futura at `public/fonts/futura-bold-oblique.otf` (gitignored), it falls back to Jost ExtraBold Italic sized to the same cap height.

```bash
# Transparent overlay (ProRes 4444 with alpha, settings in remotion.config.ts). Use absolute paths.
cd tools/captions && npm install   # first time only
npx remotion render src/index.ts WipeCaptions "<abs project>/out/captions_overlay_prores4444.mov" --props="<abs project>/captions/captions.json"

# The CapCut copy: QuickTime Animation (qtrle, argb), same size, fps and length.
ffmpeg -i "<abs project>/out/captions_overlay_prores4444.mov" -map 0 -c:v qtrle -pix_fmt argb -c:a aac \
  "<abs project>/out/alpha_full/full_qtrle.mov"
```

In CapCut, put the qtrle `.mov` on a track above the video at 0:00 and hide the auto-caption track. The captions are baked in: any word or timing change means rendering again, which takes about 15 minutes for a 3-minute Short on 4 cores. Add `--frames=0-299` to render only the first 10 s. `npx remotion studio` previews the composition with demo captions.

## Files

- `ae/ra_wipe_captions.jsx`: the After Effects 2023 generator (ExtendScript, ES3).
- `capcut_to_captions.py`: CapCut draft → `captions.json`.
- `src/WipeCaptions.tsx`, `src/layout.ts`, `src/style.ts`: the Remotion fallback (composition, line breaking, 2026-12-05 style values).
