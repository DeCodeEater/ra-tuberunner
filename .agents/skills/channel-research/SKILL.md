---
name: competitor-video-research
user-invocable: true
description: Download a competitor YouTube channel's top 5 most watched and top 5 most recent videos in compact low-resolution MP4 format, run local pacing/audio/contact-sheet analysis, and distill reusable editing and storytelling craft notes.
---

# Competitor Video Research

Use this skill when researching a competitor YouTube channel's editing pace, shot rhythm, audio density, and visual packaging across both its all-time hits and its newest uploads.

## 1. Run the Fetcher and Batch Analyzer

Run `tools/research/fetch_competitor_videos.py` from the repository root with `uv run python` (or `.venv\Scripts\python.exe`):

```bash
uv run python tools/research/fetch_competitor_videos.py <channel_url> \
  --content-type videos \
  --top-n 5 \
  --recent-n 5 \
  --max-height 360
```

### Flags

- `--content-type {videos,shorts,all}`: Choose long-form uploads (`videos`, default), Shorts (`shorts`), or both tabs merged (`all`).
- `--niche <slug>`: Which niche this research is for (a folder under `niches/`, default `movie-recaps`). Research is shared by every channel in the niche. Outputs go to `niches/<niche>/research/videos/<channel_slug>/` unless `--out-dir` is given.
- `--top-n 5`: Number of all-time highest-view videos to include.
- `--recent-n 5`: Number of newest uploads to include.
- `--max-height 360`: Caps downloads at 360p MP4 (compact, fast to download, and fast for AI agent analysis). Increase to `480` or `720` only if fine on-screen text is unreadable at 360p.
- `--max-scan N`: Optional limit on playlist entries scanned per tab (`0` scans the entire tab). Combine with `--top-n 10 --recent-n 0` to pick the top 10 highest-viewed uploads from the N most recent videos.
- `--skip-analysis`: Download MP4s only without running `analyze_reference.py`.
- `--with-thumbnails`: Also download full-resolution thumbnails into `thumbnails/` and generate numbered contact sheets.
- `--with-titles`: Also export title pattern analysis (`titles/analysis_report.md`, `titles/top_titles.txt`, `titles/manifest.json`) for the selected videos.
- `--include-all-assets`: Shorthand that enables both `--with-thumbnails` and `--with-titles`.
- `--refresh-catalog`, `--refresh-videos`, `--refresh-analysis`: Bypass cached catalog JSON, existing MP4s, or existing analysis outputs.

### Example: Top 10 Highest-Viewed from Last 50 Uploads (All Assets)

```bash
uv run python tools/research/fetch_competitor_videos.py https://www.youtube.com/@movierecapsofficial \
  --content-type videos \
  --max-scan 50 \
  --top-n 10 \
  --recent-n 0 \
  --max-height 360 \
  --include-all-assets \
  --out-dir "niches/movie-recaps/research/videos/movierecapsofficial-recent-top-10"
```

## 2. Deduplicated Storage Layout

Outputs land under `niches/<niche>/research/videos/<channel_slug>/` (gitignored):

- `videos/<video_id>_<slug>.mp4`: Each unique video is downloaded **once**. If a video appears in both Top 5 Most Watched and Top 5 Most Recent, it is saved once on disk and listed in both sets (tagged `[both]` in `summary.md`, with both `top_rank` and `recent_rank` in `manifest.json`).
- `analysis/<video_id>/reference_metrics.json`: Aspect ratio, duration, shot cut timestamps, median/P10/P90 shot lengths, cuts per minute, 10-second cut-density curve, loudness (LUFS / LRA / True Peak), and active audio share.
- `analysis/<video_id>/contact_sheet.jpg`: Evenly sampled 4x4 visual grid for inspecting framing, transitions, overlays, and subtitle placement.
- `manifest.json`: Full structured index and aggregate medians for `top_watched`, `most_recent`, and `all_unique`.
- `summary.md`: Side-by-side comparison table of Top Watched vs. Most Recent metrics and per-video links.

## 3. Inspect and Distill Craft Notes

1. Read `niches/<niche>/research/videos/<channel_slug>/summary.md` first to compare Top Watched vs. Most Recent medians (duration, cuts/min, median shot length, integrated LUFS, active audio share).
2. Inspect `analysis/<video_id>/contact_sheet.jpg` across the top-performing and newest videos to observe opening visual hooks, subtitle styling, aspect ratio handling, and scene transitions.
3. Open `analysis/<video_id>/reference_metrics.json` for videos with notable pacing shifts to inspect `shots.density_curve_10s_cpm` and `shots.review_windows`.
4. Synthesize a reusable, **spoiler-free** editing and storytelling style guide:
   - Keep only transferable craft patterns (shot rhythm, hook pacing, audio ducking/density, subtitle placement, packaging cadence) alongside measured metric ranges.
   - Do **not** include character names, verbatim plot dialogue, or plot-spoiling scene descriptions from the competitor's videos, matching the local craft rules in `.agents/skills/video-reference/SKILL.md`.
