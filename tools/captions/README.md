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
