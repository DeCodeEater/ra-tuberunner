# Vertical/Horizontal Packaging & Sound Effects Standards

Visual packaging and SFX are data-driven: all runtime layout parameters live inside `timeline.json` (`canvas`, `overlays[]`, `audio.sfx[]`, `subtitle_style`), consumed by `render.py` for compositing and exported by `export_jianying.py`. Promotional titles and cover-frame picks belong in `PROMO.md`, separate from render configuration.

## 1. Remotion Dynamic Packaging (Recommended Path)

Requires local `node`/`npx` (headless local rendering; see `references/remote-services.md` for network disclosure):

```bash
python3 scripts/packaging.py remotion-init timeline.json --out-dir media/remotion \
  --theme drama-recap --title "Clean Title or Key Hook" [--kicker "Minimal Subtitle"] \
  [--cards cards.json] [--callouts callouts.json]

python3 scripts/packaging.py remotion-render media/remotion --timeline timeline.json \
  [--out-video media/plates/remotion_overlay.mov] [--codec prores|vp9] [--out timeline.json]
```

The resulting transparent video is written into `overlays[]` with `id: "remotion_packaging"`, composited with alpha directly by `render.py`, and exported onto a video track by `export_jianying.py`.

- **Treat `src/PackagingOverlay.tsx` as a customizable canvas and tune it to each film's tone**: `remotion-init` scaffolds an editorial starting point; tailor color palette, font weight pairing, and entrance pacing to match the genre (cool suspense, warm-gold romance, crisp comedy, restrained documentary), making full use of Remotion easing, mask reveals, and vector lines rather than relying on heavy black boxes or static presets.
- **Drama-recap default starting point (`drama-recap` theme)**: `1080x1440` (3:4) full-bleed `fit="cover"` with per-shot `focus` cropping (avoiding wide footage trapped in giant 9:16 letterbox bars), built-in top/bottom darkening gradients (`scrim`), and a clean modern **two-line sans-serif title card** (bold main title + 28px warm-gold accent bar + crisp white subtitle, `show_progress_bar: false`, no extraneous vertical bars or corner badges).
  - `kind: "huazi"`: Frameless **two-tier staggered animated callouts** (first line light white fade-in + second line warm-gold gradient scale-in with soft shadow, no decorative clutter or background box), **4–8 words/characters without trailing punctuation** used to add subtext or contrast, held 3.0–4.5s, 3–5 placements spread across the video in the upper-left clear of faces and subtitles.
  - `kind: "reaction"`: Frameless heavy-stroke reaction callout (2–7 word/character colloquial quip or shock beat), delayed half a beat so it never steps on the punchline.
- **Knowledge / character stories**: Use translucent frosted `chapter`/`quote`/`scene` cards and `callouts` from `portrait-cinema`, `portrait-stage`, or `landscape-editorial`.

## 2. Static PNG Packaging (Fast / 100% Offline Fallback)

When Node/Remotion is unavailable, use `packaging.py apply` (falls back across Pillow -> ImageMagick -> `ffmpeg drawtext`, overwriting idempotently by `id` while validating collisions and `safe_y`):

```bash
python3 scripts/packaging.py apply timeline.json --theme portrait-stage \
  --title "Main Title" [--cards cards.json] [--callouts callouts.json] \
  [--plates-dir media/plates] [--out timeline.json]
```

- `--cards`: `[{"title": "...", "subtitle": "...", "kind": "huazi|reaction|chapter|quote|scene", "side": "left|right", "start": 1.0, "end": 4.0}]`
- `--callouts`: `[{"slot": "callout_upper|callout_lower", "text": "...", "start": 5.0, "end": 7.5, "motion": "none|slide_up"}]` (if `slot` is omitted, alternates upper/lower; `motion` defaults to `none`)

## 3. Real Audio SFX Assets & Speech-Safe Placement

Always use real audio assets for SFX (located via `library.py` or a user asset directory), never hand-synthesized waveforms:

```bash
python3 scripts/packaging.py place-sfx timeline.json --sfx sfx.json --out timeline.json
```

`place-sfx` automatically avoids `audio.narration` and `video[].keep_windows`; afterward, extract frames with `frames.py` to verify overlays do not obscure typography or subject faces.
