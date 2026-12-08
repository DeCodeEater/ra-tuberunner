# Wipe captions (Remotion)

Renders Yandou-style captions as a transparent 1080×1080 video to lay over a CapCut edit. The look was calibrated on Yandou's 1080p frames (2026-12-05); the findings are in `niches/movie-recaps/research/2026-12-05-yandou-caption-calibration/README.md` and the `movie-recaps-shorts` playbook's visual-editing reference.

- Futura Bold Oblique, all caps, white, cap top fixed at y ≈ 627, second line 36 px below.
- A dark shadow/glow behind the text, in three soft black layers with no hard outline: a drop shadow down-right (2 px, 4 px blur, 60%), a tight rim that hugs the glyph edges (2 px blur, opacity 1.8) and a wide haze (14 px blur, 90%). An opacity above 1 stacks copies of that layer, which makes it denser without making it harder. Opacity 0 turns a layer off. The values are `shadow*`, `rim*` and `glow*` in `src/style.ts`. The drop shadow alone washed out on bright sand, so the rim and haze were added to match Yandou's darker edge (2026-12-05).
- Each line reveals with a soft left-to-right front, with a ~50% "ghost" of the next words ahead of it. The reveal follows each caption's word timings, starting in step with the voice and finishing ~70% of the way through the caption.
- Letter spacing widens 0 → 4.2 px while the caption is up. At the end it wipes out left to right, line by line.

Style values live in `src/style.ts`. A project can override any of them with a `"style": {...}` object in its captions JSON.

## Font

Futura is a commercial typeface, so it is not in the repo. Put a copy you're licensed to use at `public/fonts/futura-bold-oblique.otf` (the folder is gitignored). Without it, the renderer warns and falls back to Jost ExtraBold Italic (a free Futura revival, OFL), sized to the same cap height.

## Use

From the repo root, with CapCut **closed or the draft copied out first**:

```bash
# 1. Caption timings from the CapCut draft (auto-captions). overrides.json is optional: drops and text fixes.
uv run python tools/captions/capcut_to_captions.py "<draft folder>/draft_content.json" \
  --out <project>/captions/captions.json --overrides <project>/captions/overrides.json

# 2. Transparent overlay (ProRes 4444 with alpha, settings in remotion.config.ts). Use absolute paths.
cd tools/captions && npm install   # first time only
npx remotion render src/index.ts WipeCaptions "<abs project>/out/captions_overlay_prores4444.mov" --props="<abs project>/captions/captions.json"

# 3. The CapCut copy: QuickTime Animation (qtrle, argb), same size, fps and length.
ffmpeg -i "<abs project>/out/captions_overlay_prores4444.mov" -map 0 -c:v qtrle -pix_fmt argb -c:a aac \
  "<abs project>/out/alpha_full/full_qtrle.mov"
```

Then in CapCut, put the qtrle `.mov` on a track above the video at 0:00 and hide the auto-caption track.

To judge the look before a full render, add `--frames=0-299` (the first 10 s) to step 2 and lay the result over the picture: `ffmpeg -i <picture> -i <overlay.mov> -filter_complex "[0:v]scale=1080:1080[b];[b][1:v]overlay=shortest=1" ...`.

- The captions are baked into the overlay. To change a word or a timing, edit the captions in CapCut (or `overrides.json`) and run all three steps again. A 3-minute Short takes about 15 minutes to render on 4 cores.
- If the narration timing changes, the overlay has to be re-rendered.

`npx remotion studio` previews the composition with demo captions.

## Files

- `capcut_to_captions.py`: draft → props JSON. It uses each caption's start and end from CapCut. CapCut's word timings set the rhythm inside a caption. Where they're stale (CapCut doesn't update them when it splits a caption), they're re-based, scaled, or replaced by an even split, and the script logs which.
- `src/WipeCaptions.tsx`: the composition (reveal, ghost, tracking, erase).
- `src/layout.ts`: text measurement and line breaking (one line up to 790 px, else a bottom-heavy two-line split).
- `src/style.ts`: calibrated values.
- `ae/ra_wipe_captions.jsx`: After Effects 2023 ExtendScript generator for live, editable caption layers.

## After Effects 2023 workflow (live editable captions)

Instead of burning a separate Remotion overlay `.mov` for CapCut, you can finish the edit in CapCut and add live, editable Ra-style captions (plus any AE presets) in After Effects 2023 before doing a single final export.

### 1. CapCut to After Effects steps

1. **Finish cut and audio mix in CapCut**, generate `captions.json` with `capcut_to_captions.py` (above), and export a clean caption-free `1080x1080`, `30 fps`, high-bitrate (`20-30 Mbps`) `.mp4` from CapCut.
2. **Open After Effects 2023**, choose `File > Scripts > Run Script File...`, and select `tools/captions/ae/ra_wipe_captions.jsx`.
3. **Pick `captions.json`**, then either:
   - select your exported CapCut `.mp4` when prompted (creates `"RA Short Final"` with `"RA Captions"` overlaid at `0:00`), or
   - run the script while an existing comp is already open and active (overlays `"RA Captions"` on top of it).
4. **Review and tweak live:** open `"RA Captions"` to fix any typo, line break, or layer in/out timing directly on the visible Main text layers (the linked shy `[Ghost]` layers update automatically via expression). Leave audio at `0 dB` in `"RA Short Final"` so the `-8 to -9 LUFS / -1 dBTP` CapCut mix stays exact.
5. **Export once and run Gate 5:** add `"RA Short Final"` to AE 2023's Render Queue (`H.264`), export the final `.mp4`, and run the mandatory Gate 5 Private-upload YouTube Checks test on that exact exported file.

### 2. Saving a reusable `.ffx` Animation Preset

After running `ra_wipe_captions.jsx` once, you can save the Ra caption look as a 1-click AE preset for manual one-off text layers:

1. Open `"RA Captions"` and select any Main caption layer (`C1 ...`).
2. Hold `Ctrl` and select both `Text > Animators > RA Tracking` and the `Effects` group (`RA Rim`, `RA Drop`, `RA Haze`, `RA Reveal`, `RA Erase`).
3. Choose `Animation > Save Animation Preset...` and save as `RA_Movie_Recaps_Caption.ffx` in your AE User Presets folder.

Note: a `.ffx` preset transfers the look and tracking/wipe stack onto manual layers, whereas `ra_wipe_captions.jsx` handles bottom-heavy 2-line wrapping and word-timed reveal/ghost curves automatically from `captions.json`.

### 3. Font and PC performance tips

- **Font:** After Effects loads `Futura-BoldOblique` from Windows user fonts (`%LOCALAPPDATA%\Microsoft\Windows\Fonts\futura-bold-oblique.otf`), falling back to `Jost ExtraBold Italic` or `Arial Bold Italic` if absent.
- **Disk Cache & preview:** Set `Edit > Preferences > Media & Disk Cache` to `D:` (keeping `C:` clear) and scrub timelines at **Half** resolution, switching to **Full** only to inspect shadow/glow legibility on bright frames.
- **Calibration reference (for Claude review):** `niches/movie-recaps/research/2026-12-08-ae-caption-calibration/README.md` (`sbs_dark.png`, `sbs_sand.png`, and `gods-of-egypt` 89-caption smoke benchmark).

