# Post-mortem: edge-of-tomorrow

<!-- generated:start (youtube_analytics.py postmortem rewrites this block) -->
Video: [In Future, Aliens Can Reset Time to Win Every Battle Until One Coward Steals Their Power](https://youtu.be/wbXdPUY1XTA) · long · 14:27.0 · public · published 2026-12-02
Data pulled 2026-12-06T20:57:37+00:00 (YouTube runs 2-3 days behind). Measured numbers; the readings under each drop are [observed] guesses until someone watches the cut.

## Totals

- Views 1,745 · watch time 2,718 min · avg view 3:32.0 (25%)
- Likes 6 · comments 0 · shares 1 · subs +0/-0
- Impressions / CTR: no reach data yet (run `reach-job` once, then `pull` after ~2 days)

## Traffic sources

| Source | Views | Watch min |
|---|---:|---:|
| SUBSCRIBER | 1,199 | 977 |
| RELATED_VIDEO | 503 | 1,567 |
| NO_LINK_OTHER | 16 | 69 |
| YT_SEARCH | 8 | 14 |
| YT_OTHER_PAGE | 8 | 38 |
| YT_CHANNEL | 6 | 46 |
| EXT_URL | 1 | 2 |

## Retention

- Still watching at 30 s (hook): **60.4%** (first point 99.4%)
- At 25% / 50% / 75% of runtime: 25.9% / 22.8% / 20.7%

No CapCut draft found, so drops are timestamps only. Pass `--draft <draft_content.json>` (the draft you exported the upload from).

### Steepest drops (3% windows, hook and last 5% excluded)

| # | From | To | Viewers lost | On screen |
|---|---|---|---:|---|
| 1 | 0:34.7 | 1:00.7 | 13.2 pts |  |
| 2 | 1:00.7 | 1:26.7 | 6.8 pts |  |
| 3 | 1:35.4 | 2:01.4 | 3.0 pts |  |
| 4 | 2:01.4 | 2:27.4 | 3.3 pts |  |
| 5 | 4:20.1 | 4:46.1 | 2.3 pts |  |

### Rewatched moments (curve goes up)

| From | To | Gain | On screen |
|---|---|---:|---|
| 3:36.8 | 3:45.4 | +0.4 pts |  |
| 4:11.4 | 4:20.1 | +0.6 pts |  |
| 12:17.0 | 12:25.6 | +0.6 pts |  |

### Watch-list for Gemini

Watch each window in the final export and say what's on screen and in the audio when viewers leave. Cut a review proxy per window (AGENTS.md media rules) rather than attaching the full export:

```
ffmpeg -ss 0.0 -to 32.0 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k hook.mp4
ffmpeg -ss 29.7 -to 63.7 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop1.mp4
ffmpeg -ss 55.7 -to 89.7 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop2.mp4
ffmpeg -ss 90.4 -to 124.4 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop3.mp4
ffmpeg -ss 116.4 -to 150.4 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop4.mp4
ffmpeg -ss 255.1 -to 289.1 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop5.mp4
```
<!-- generated:end -->

## Notes

Written by hand (Claude, Gemini, the user). `postmortem` never rewrites this section.
