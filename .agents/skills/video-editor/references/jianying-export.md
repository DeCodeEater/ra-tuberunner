# JianYing / CapCut Multi-Track Draft Export

`export_jianying.py` is a one-way companion tool: it reads standard `timeline.json` (plus the bundled `references/jianying/` protocol templates) and writes a self-contained, portable JianYing / CapCut multi-track draft directory; the core render pipeline has no reverse dependency on this tool.

## Command Usage

```bash
python3 scripts/export_jianying.py timeline.json --out-dir out/jianying_draft
# When debugging locally on the same machine without copying large media files, pass --no-bundle-media
python3 scripts/export_jianying.py timeline.json --out-dir out/jianying_draft --no-bundle-media
```

## Export Contents & Limitations

- **Track Mapping**:
  - Main video track: Arranges `video[]` sequentially, preserving source in/out points and original audio gain; `crop` / `focus` / `canvas.viewport` are not converted—clips fill the canvas at source aspect ratio, so fine cropping/framing must be adjusted manually inside JianYing/CapCut.
  - Overlay track: Converts `overlays[]` (PNG or transparent `.mov`/`.webm`) from `rect` into JianYing center-origin coordinates and scale while preserving start/end timing; `fade_in` / `fade_out` / `motion` are not exported.
  - Separate audio tracks: Original kept audio, `audio.narration[]`, `audio.bgm[]`, and `audio.sfx[]` are placed on independent tracks.
  - Volume ducking keyframes: Generated via `_audio.ducking_keyframes`, matching the exact curve used by `render.py`'s `ducking_filters`.
  - Subtitle track: Converts each `subtitles[]` entry into editable text segments (handling UTF-16 code-unit ranges accurately) in plain white text; `subtitle_style` uses only `safe_y` for vertical placement, without line wrapping or trailing-punctuation stripping.
- **Portable Cross-Machine Bundling**: By default, deduplicates referenced media and overlays by real path (copying each file once) into `Resources/local/`, records each file's MD5 in `draft_meta_info.json`, and generates `draft_content.json`, `draft_info.json`, and `draft_meta_info.json` so copying the draft folder to another machine never drops assets.

## Common Notes

- After editing `timeline.json`, simply re-run `export_jianying.py` to regenerate the draft; manual edits made inside JianYing/CapCut are not written back to `timeline.json`.
- For protocol skeleton provenance and licensing, see `references/jianying/SOURCE.md` and `references/jianying/LICENSE.duo-video`.
