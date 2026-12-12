# Post-mortem: the-thing

<!-- generated:start (youtube_analytics.py postmortem rewrites this block) -->
Video: [One of them is not human: a shocking truth revealed](https://youtu.be/U12sGp-Yq_c) · short · 1:58.0 · public · published 2026-12-09
Data pulled 2026-12-12T02:51:13+00:00 (YouTube runs 2-3 days behind). Measured numbers; the readings under each drop are [observed] guesses until someone watches the cut.

## Totals

- Views 3,483 · watch time 2,867 min · avg view 1:11.0 (60%)
- Likes 132 · comments 1 · shares 2 · subs +9/-0
- Impressions 72 · CTR 11.1% (1 days, 20261209–20261209; CSV scale read as fraction)

## Traffic sources

| Source | Views | Watch min |
|---|---:|---:|
| SHORTS | 3,373 | 2,793 |
| YT_SEARCH | 50 | 34 |
| YT_OTHER_PAGE | 45 | 30 |
| YT_CHANNEL | 11 | 6 |
| SUBSCRIBER | 2 | 0 |
| EXT_URL | 1 | 0 |
| NOTIFICATION | 1 | 0 |
| NO_LINK_OTHER | 0 | 0 |

## Retention

- Still watching at 3 s (hook): **116.9%** (first point 135.8%)
- At 25% / 50% / 75% of runtime: 63.9% / 55.2% / 51.6%
- Shorts: values above 100% mean replays. The 'viewed vs swiped away' split is only in Studio.

Lines on screen come from `captions.json` (1:56.7 long).
**Warning:** the draft is 1:56.7 but the upload is 1:58.0. It's probably not the cut you uploaded, so the lines below may be off.

### Steepest drops (3% windows, hook and last 5% excluded)

| # | From | To | Viewers lost | On screen |
|---|---|---|---:|---|
| 1 | 0:04.7 | 0:08.3 | 10.7 pts | “AND A SECOND MOUTH” / “FULL OF TEETH TORE ITS WAY OUT.” / “TURNS OUT HE WASN'T A MAN AT ALL,” / “BUT A CREATURE FROZEN” / “IN THE ICE FOR 100,000 YEARS.” |
| 2 | 0:08.3 | 0:11.8 | 22.5 pts | “BUT A CREATURE FROZEN” / “IN THE ICE FOR 100,000 YEARS.” / “AND IT COULD COPY ANY LIVING THING,” / “CELL BY CELL.” / “BUT THERE WAS ONE THING” |
| 3 | 0:11.8 | 0:15.3 | 6.8 pts | “AND IT COULD COPY ANY LIVING THING,” / “CELL BY CELL.” / “BUT THERE WAS ONE THING” / “IT COULDN'T COPY: METAL.” / “MINUTES BEFORE TAKEOFF,” / “A YOUNG SCIENTIST NAMED KATE” |
| 4 | 0:17.7 | 0:21.2 | 2.9 pts | “A YOUNG SCIENTIST NAMED KATE” / “HAD FOUND FOUR BLOODY TOOTH FILLINGS” / “NEXT TO A SHOWER FULL OF BLOOD.” / “SOMEONE HAD BEEN COPIED,” / “AND THE COPY HAD SPAT THEM OUT.” |
| 5 | 0:51.9 | 0:55.5 | 2.8 pts | “THE CAMP LEADER SENT TWO MEN” / “TO DRIVE TO THE NEXT BASE.” / “ONLY ONE PERSON SEEMED TO BELIEVE HER,” / “A WOMAN NAMED JULIETTE.” / “SHE SAID THE RADIO OPERATOR,” |

### Rewatched moments (curve goes up)

| From | To | Gain | On screen |
|---|---|---:|---|
| 0:30.7 | 0:31.9 | +0.0 pts | “IN THE BACK,” / “THE CREATURE WAS STILL PLAYING HUMAN.” |
| 1:16.7 | 1:17.9 | +0.0 pts | “A MAN POKED HIS HEAD INTO THE HALLWAY,” / “AND IT RAN HIM STRAIGHT THROUGH.” / “BY THE TIME A FLAMETHROWER ARRIVED,” |
| 1:19.1 | 1:20.2 | +0.0 pts | “BY THE TIME A FLAMETHROWER ARRIVED,” / “IT WAS ON TOP OF HIM,” / “FUSING ITS BODY INTO HIS.” |

### Watch-list for Gemini

Watch each window in the final export and say what's on screen and in the audio when viewers leave. Cut a review proxy per window (AGENTS.md media rules) rather than attaching the full export:

```
ffmpeg -ss 0.0 -to 5.0 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k hook.mp4
ffmpeg -ss 0.0 -to 11.3 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop1.mp4
ffmpeg -ss 3.3 -to 14.8 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop2.mp4
ffmpeg -ss 6.8 -to 18.3 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop3.mp4
ffmpeg -ss 12.7 -to 24.2 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop4.mp4
ffmpeg -ss 46.9 -to 58.5 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop5.mp4
```
<!-- generated:end -->

## Notes

Written by hand (Claude, Gemini, the user). `postmortem` never rewrites this section.

### 2026-12-12: the first 3 days, compared with John Carter (Claude)

- [measured] Up to 8 s the curve matches the other two Shorts: all three are at about 102% at 8 s, as replays drain. From 8 s to 15 s The Thing falls from 102% to 72%. Over the same seconds John Carter falls from 103% to 92% and Gods of Egypt from 102% to 83%. After 15 s the slopes are similar (The Thing 72% to 64% at 30 s, John Carter 92% to 85%), so most of the gap opens in those 7 seconds.
- [measured] YouTube's relative retention (against videos of similar length) is below the 0.5 median from 4.7 s to 26 s, lowest at 0.34 around 12–15 s. John Carter never goes below 0.58, and Gods of Egypt bottoms at 0.48.
- [measured] The lines in `captions.json` at 8–15 s: "in the ice for 100,000 years. / And it could copy any living thing, cell by cell. / But there was one thing it couldn't copy: metal." The curve flattens at 15 s, where "Minutes before takeoff, a young scientist named Kate…" starts. `captions.json` is 1.3 s shorter than the upload, so these times may be off by up to 1.3 s.
- [observed, not checked against the cut] Those three lines explain the creature's rules, while John Carter's lines at the same seconds describe what he is doing (becoming strong, tumbling). Gemini: watch 0:05–0:18 of the final export and say what's on screen and in the audio during those lines, then add the finding here.
