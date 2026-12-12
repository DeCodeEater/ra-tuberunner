# Post-mortem: john-carter

<!-- generated:start (youtube_analytics.py postmortem rewrites this block) -->
Video: [Earth Made Him Normal. Mars Made Him a God.](https://youtu.be/gJFwTn6jRXc) · short · 2:57.0 · public · published 2026-12-06
Data pulled 2026-12-12T02:51:13+00:00 (YouTube runs 2-3 days behind). Measured numbers; the readings under each drop are [observed] guesses until someone watches the cut.

## Totals

- Views 298,765 · watch time 362,189 min · avg view 2:04.0 (70%)
- Likes 5215 · comments 22 · shares 37 · subs +213/-7
- Impressions 107,153 · CTR 11.8% (5 days, 20261205–20261209; CSV scale read as fraction)

## Traffic sources

| Source | Views | Watch min |
|---|---:|---:|
| SHORTS | 257,683 | 324,233 |
| SUBSCRIBER | 31,979 | 28,044 |
| YT_SEARCH | 4,488 | 5,121 |
| YT_OTHER_PAGE | 4,189 | 4,477 |
| YT_CHANNEL | 214 | 128 |
| RELATED_VIDEO | 49 | 50 |
| NOTIFICATION | 44 | 51 |
| EXT_URL | 36 | 30 |
| PLAYLIST | 30 | 15 |
| SOUND_PAGE | 21 | 23 |
| NO_LINK_OTHER | 11 | 6 |
| HASHTAGS | 4 | 4 |
| IMMERSIVE_LIVE | 2 | 2 |

## Retention

- Still watching at 3 s (hook): **133.2%** (first point 151.7%)
- At 25% / 50% / 75% of runtime: 80.8% / 67.0% / 60.9%
- Shorts: values above 100% mean replays. The 'viewed vs swiped away' split is only in Studio.

Lines on screen come from `draft_v5_punch_fix_2026-12-05.json` (2:56.3 long).

### Steepest drops (3% windows, hook and last 5% excluded)

| # | From | To | Viewers lost | On screen |
|---|---|---|---:|---|
| 1 | 0:03.5 | 0:08.8 | 25.3 pts | “THIS MAN TOOK HIS VERY FIRST STEP IN A STRANGE DESERT” / “AND IT LAUNCHED HIM INTO THE AIR” / “THEN SLAMMED HIM FACE FIRST INTO THE DIRT” / “IT TURNS OUT” / “THIS PLACE HAD LESS THAN 40% OF EARTH'S GRAVITY” / “HIS BODY WAS BUILT FOR A MUCH HEAVIER WORLD” |
| 2 | 0:08.8 | 0:14.2 | 7.8 pts | “THIS PLACE HAD LESS THAN 40% OF EARTH'S GRAVITY” / “HIS BODY WAS BUILT FOR A MUCH HEAVIER WORLD” / “SO HERE IT HAD SUDDENLY BECOME INSANELY STRONG” / “EVERY TIME HE TRIED TO WALK” / “HE TUMBLED HEAD OVER HEELS” |
| 3 | 0:17.7 | 0:23.0 | 3.0 pts | “LIKE A TODDLER ON A TRAMPOLINE” / “BUT THIS MAN WAS A SOLDIER AND SOLDIERS LEARN FAST” / “WITHIN MINUTES” / “HE WAS CLEARING DOZENS OF METERS IN A SINGLE LEAP” / “JUST THEN HE SPOTTED A STRANGE WHITE SHELL ON THE ROCKS” |
| 4 | 1:03.7 | 1:09.0 | 2.5 pts | “IT TURNED OUT HIS NAME WAS JOHN CARTER” / “AND NOT LONG BEFORE” / “HE'D BEEN HIDING FROM APACHE WARRIORS” / “IN A CAVE IN ARIZONA” / “HE TOUCHED A STRANGE” / “GLOWING MEDALLION AND WOKE UP HERE ON MARS” |
| 5 | 1:09.0 | 1:14.3 | 4.6 pts | “HE TOUCHED A STRANGE” / “GLOWING MEDALLION AND WOKE UP HERE ON MARS” / “THAT MEDALLION WAS HIS ONLY WAY HOME” / “BUT HE HAD LEFT IT IN THE MOSS” / “COMPLETELY” / “UNAWARE THAT A GREEN HAND HAD JUST PICKED IT UP” |

### Watch-list for Gemini

Watch each window in the final export and say what's on screen and in the audio when viewers leave. Cut a review proxy per window (AGENTS.md media rules) rather than attaching the full export:

```
ffmpeg -ss 0.0 -to 5.0 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k hook.mp4
ffmpeg -ss 0.0 -to 11.8 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop1.mp4
ffmpeg -ss 3.8 -to 17.2 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop2.mp4
ffmpeg -ss 12.7 -to 26.0 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop3.mp4
ffmpeg -ss 58.7 -to 72.0 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop4.mp4
ffmpeg -ss 64.0 -to 77.3 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop5.mp4
```
<!-- generated:end -->

## Notes

Written by hand (Claude, Gemini, the user). `postmortem` never rewrites this section.

### 2026-12-08: the first-day curve (Claude)

- This report covers only the video's first Pacific-time day (01:41–08:00 UTC, ~6.3 h): 6,765 of its 294K views, before the breakout. That makes it the baseline for comparing later Shorts' first 6 h. Until 2026-12-08 the pull asked for retention from the UTC publish date, which missed this day. `tools/analytics` is fixed. Re-run `postmortem` after later pulls for the full picture.
- Drop 1 (0:03.5–0:08.8, 26 points) is mostly replays draining: the curve starts at 150% from loops. It isn't a story problem.
- Drops 4–5 (1:03.7–1:14.3, 7.4 points) are the backstory reveal, the same dip Studio showed. The lesson is already in the playbook (scripts.md §3). YouTube's relative retention, measured against videos of similar length, bottoms out here (0.60 at 1:14) and stays above the 0.5 median throughout (0.60–0.85).
- After the reveal the curve is close to flat: 68% at 1:14, 54% at the end.
- Comments: 1 in this window. The 33 public comments came after the breakout.
- Published 01:41 UTC (02:41 WAT, 20:41 New York). It's the only one of our 8 public Shorts published between 00:00 and 08:00 UTC.
- The Gods of Egypt Short's first 6 h are compared against this video in that project's POSTMORTEM.md.

### 2026-12-12: the full curve (Claude)

- [measured] With 298,765 views, the curve is almost the same as the first-day one: 80.1% / 65.5% / 59.7% at 25% / 50% / 75% of the runtime on 2026-12-08, and 80.8% / 67.0% / 60.9% now. On this video, the first ~6 hours predicted the final shape within 1.5 points. That's one video, not yet a rule.
- [measured] All three of the latest Shorts (John Carter, Gods of Egypt, The Thing) are at about 102–103% at 8 s, which supports the 12-08 reading that drop 1 is replays draining. The comparison at matching seconds is in the-thing's POSTMORTEM.md.
