# Post-mortem: edge-of-tomorrow

<!-- generated:start (youtube_analytics.py postmortem rewrites this block) -->
Video: [In Future, Aliens Can Reset Time to Win Every Battle Until One Coward Steals Their Power](https://youtu.be/wbXdPUY1XTA) · long · 14:27.0 · public · published 2026-12-02
Data pulled 2026-12-09T00:20:10+00:00 (YouTube runs 2-3 days behind). Measured numbers; the readings under each drop are [observed] guesses until someone watches the cut.

## Totals

- Views 2,201 · watch time 3,316 min · avg view 3:41.0 (26%)
- Likes 11 · comments 0 · shares 1 · subs +2/-0
- Impressions 22,940 · CTR 2.8% (5 days, 20261202–20261206; CSV scale read as fraction)

## Traffic sources

| Source | Views | Watch min |
|---|---:|---:|
| SUBSCRIBER | 1,586 | 1,409 |
| RELATED_VIDEO | 561 | 1,765 |
| YT_CHANNEL | 15 | 51 |
| YT_OTHER_PAGE | 14 | 65 |
| NO_LINK_OTHER | 12 | 5 |
| YT_SEARCH | 11 | 14 |
| EXT_URL | 1 | 2 |
| NOTIFICATION | 1 | 1 |

## Retention

- Still watching at 30 s (hook): **60.6%** (first point 99.1%)
- At 25% / 50% / 75% of runtime: 26.6% / 23.4% / 21.8%

No CapCut draft found, so drops are timestamps only. Pass `--draft <draft_content.json>` (the draft you exported the upload from).

### Steepest drops (3% windows, hook and last 5% excluded)

| # | From | To | Viewers lost | On screen |
|---|---|---|---:|---|
| 1 | 0:34.7 | 1:00.7 | 12.6 pts |  |
| 2 | 1:00.7 | 1:26.7 | 6.3 pts |  |
| 3 | 1:35.4 | 2:01.4 | 2.8 pts |  |
| 4 | 2:01.4 | 2:27.4 | 3.4 pts |  |
| 5 | 2:27.4 | 2:53.4 | 2.1 pts |  |

### Rewatched moments (curve goes up)

| From | To | Gain | On screen |
|---|---|---:|---|
| 4:02.8 | 4:11.4 | +0.4 pts |  |
| 4:11.4 | 4:20.1 | +0.5 pts |  |
| 13:17.6 | 13:26.3 | +0.5 pts |  |

### Watch-list for Gemini

Watch each window in the final export and say what's on screen and in the audio when viewers leave. Cut a review proxy per window (AGENTS.md media rules) rather than attaching the full export:

```
ffmpeg -ss 0.0 -to 32.0 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k hook.mp4
ffmpeg -ss 29.7 -to 63.7 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop1.mp4
ffmpeg -ss 55.7 -to 89.7 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop2.mp4
ffmpeg -ss 90.4 -to 124.4 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop3.mp4
ffmpeg -ss 116.4 -to 150.4 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop4.mp4
ffmpeg -ss 142.4 -to 176.4 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop5.mp4
```
<!-- generated:end -->

## Notes

Written by hand (Claude, Gemini, the user). `postmortem` never rewrites this section.

### 2026-12-09 (Claude, from the pull of 2026-12-09, 2,201 views)

Drops are mapped to `SCRIPT_V7_FULL_NARRATION.md` times. The upload (14:27) is about 10 s longer than that script (14:17.6) after the CapCut polish, so line positions are ±10 s. Why viewers left stays [observed] until Gemini watches the hook, drop1 and drop2 windows.

**1. The opening loses the audience; the body holds it.** [measured]
- Retention: 99% → 65% by 0:26, 50% by 0:43, 38% by 1:18, 30% by 2:27. Then the curve goes almost flat: 25% at 4:00, 20% at the end.
- Relative retention (against YouTube videos of similar length): 0.26–0.31 for the first 1:30, which puts us in the bottom third. From 4:00 on it's 0.43–0.56, above the median.
- Lines on screen during the losses [observed mapping]:
  - **0:11–0:29:** backstory block (meteor, Mimics, Verdun, Rita's legend). The loss starts inside the hook.
  - **0:35–1:27 (−19 pts, the worst window):** the Brigham office scene, about a minute of two men talking in a room.
  - **1:35–2:53 (−8 pts):** arrest, Heathrow, J Squad, suit-up.
- The premise the title sells ("reset time") first appears at **4:23** (n34: Cage wakes at Heathrow). By then 75% of viewers had left.

**2. Subscribers watched least; suggested viewers watched most.** [measured]
- SUBSCRIBER traffic (the Shorts-built audience): 1,586 views at about 0.9 min each.
- RELATED_VIDEO (suggested): 561 views at about 3.1 min each, and more watch minutes in total (1,765 vs 1,409).

**3. CTR 2.8% on 22,940 impressions** [measured, 5 days of reach reports]. The title is 87 characters. No comparison yet: this is our only long-form video.

**4. Engagement:** 11 likes, 0 comments, 1 share [measured].

**Carry into the next long-form video (proposed; brand changes need the user's approval):**
- Reach the title's premise within about 60 s. Open on the premise scene, not on backstory.
- No setup block of more than about 20 s of talk in one room before the premise lands. Move backstory to where it pays off.
- Keep the mid-film pacing. It held better than similar videos.
- Pass `--draft` with the exported CapCut draft so drops map to the exact lines.
