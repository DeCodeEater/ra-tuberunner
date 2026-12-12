# Post-mortem: gods-of-egypt

<!-- generated:start (youtube_analytics.py postmortem rewrites this block) -->
Video: [Never Trust a God with a Gift](https://youtu.be/c-HFxNOvM-U) · short · 2:21.0 · public · published 2026-12-07
Data pulled 2026-12-12T02:51:13+00:00 (YouTube runs 2-3 days behind). Measured numbers; the readings under each drop are [observed] guesses until someone watches the cut.

## Totals

- Views 6,726 · watch time 6,441 min · avg view 1:30.0 (64%)
- Likes 273 · comments 2 · shares 3 · subs +30/-0
- Impressions 5,065 · CTR 7.6% (3 days, 20261207–20261209; CSV scale read as fraction)

## Traffic sources

| Source | Views | Watch min |
|---|---:|---:|
| SHORTS | 5,584 | 5,683 |
| SUBSCRIBER | 771 | 506 |
| YT_SEARCH | 292 | 190 |
| YT_OTHER_PAGE | 44 | 42 |
| YT_CHANNEL | 26 | 15 |
| NOTIFICATION | 3 | 1 |
| PLAYLIST | 2 | 0 |
| NO_LINK_OTHER | 0 | 0 |

## Retention

- Still watching at 3 s (hook): **124.8%** (first point 145.9%)
- At 25% / 50% / 75% of runtime: 68.7% / 61.7% / 56.8%
- Shorts: values above 100% mean replays. The 'viewed vs swiped away' split is only in Studio.

Lines on screen come from `captions.json` (2:20.0 long).

### Steepest drops (3% windows, hook and last 5% excluded)

| # | From | To | Viewers lost | On screen |
|---|---|---|---:|---|
| 1 | 0:04.2 | 0:08.5 | 16.7 pts | “BUT BEFORE THE CROWN COULD TOUCH HIS HEAD,” / “HIS OWN UNCLE RIPPED” / “BOTH EYES OUT OF HIS SKULL.” / “IN THIS WORLD, GODS STOOD TALLER THAN MEN,” / “BLED LIQUID GOLD,” |
| 2 | 0:08.5 | 0:12.7 | 12.4 pts | “IN THIS WORLD, GODS STOOD TALLER THAN MEN,” / “BLED LIQUID GOLD,” / “AND COULD TURN INTO MONSTERS AT WILL.” / “HIS NAME WAS HORUS, AND THAT MORNING,” |
| 3 | 0:12.7 | 0:16.9 | 9.1 pts | “AND COULD TURN INTO MONSTERS AT WILL.” / “HIS NAME WAS HORUS, AND THAT MORNING,” / “TENS OF THOUSANDS PACKED” / “THE ARENA TO WATCH HIS FATHER, THE KING,” / “HAND HIM THE THRONE.” |
| 4 | 0:16.9 | 0:21.1 | 4.0 pts | “THE ARENA TO WATCH HIS FATHER, THE KING,” / “HAND HIM THE THRONE.” / “EVEN HIS LOVER, THE GODDESS OF LOVE,” / “HAD COME TO SEE IT.” / “JUST AS THE CROWN WAS LIFTED,” |
| 5 | 1:45.8 | 1:50.0 | 2.5 pts | “THEY SMASHED THROUGH PILLARS AND TORE” / “ACROSS THE SKY” / “WHILE THE CROWD RAN SCREAMING.” / “BUT SET WAS STRONGER,” / “AND HORUS CAME CRASHING DOWN” / “ONTO THE MARBLE FLOOR.” / “THE NEXT SECOND, SET WAS BACK IN HUMAN FORM,” |

### Watch-list for Gemini

Watch each window in the final export and say what's on screen and in the audio when viewers leave. Cut a review proxy per window (AGENTS.md media rules) rather than attaching the full export:

```
ffmpeg -ss 0.0 -to 5.0 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k hook.mp4
ffmpeg -ss 0.0 -to 11.5 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop1.mp4
ffmpeg -ss 3.5 -to 15.7 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop2.mp4
ffmpeg -ss 7.7 -to 19.9 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop3.mp4
ffmpeg -ss 11.9 -to 24.1 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop4.mp4
ffmpeg -ss 100.8 -to 113.0 -i <final_export.mp4> -vf scale=-2:540,fps=24 -c:v libx264 -crf 31 -c:a aac -b:a 64k drop5.mp4
```
<!-- generated:end -->

## Notes

Written by hand (Claude, Gemini, the user). `postmortem` never rewrites this section.

### 2026-12-08: first 6 hours against John Carter (Claude)

YouTube Studio compared the two Shorts' first 6 h (the user pasted its analysis). Our pull has no Gods of Egypt numbers yet (2–3 day lag), so Studio's John Carter figures were checked against our API instead. Those cover John Carter's first Pacific-time day (01:41–08:00 UTC), its first ~6.3 h, so the windows match.

| First 6 h | Gods of Egypt | John Carter (Studio) | John Carter (our API, ~6.3 h) |
|---|---:|---:|---:|
| Length | 2:21 | 2:57 | 2:57 |
| Published (UTC) | 12-07 19:47 | 12-06 01:41 | |
| Views | 1,603 | 5,826 | 6,765 |
| Stayed to watch | 80.5% | 81.5% | Studio only |
| Average view | 1:13 | 1:58 | 2:03 |
| Average % viewed | 52.4% | 67.1% | 69.7% |
| Shorts-feed views | 1,429 | 5,588 | 6,487 |
| Subscribers | +9 | +10 | +11 / −1 |
| Comments | 0 | | 1 |

Studio's points, checked:

1. **The hook gives away the climax.** True of the script. The hook ("his own uncle ripped both eyes out of his skull") pays off at 1:58 (84%). That this caused the mid-video loss is [observed], not measured.
2. **One long scene, not a chain of set-pieces.** True, and measurable. The cut covers 7.1 film-minutes in 2:20, all in the coronation. John Carter covers 19.4 film-minutes in 2:56 across five settings. Here the first threat (the soldiers) arrives at 0:43.6 (31%) and the dagger at 1:07.8 (48%). The 1:13 average view ends just after the dagger.
3. **Comments kept John Carter circulating.** Not supported. John Carter had 1 comment in its first ~6.3 h. Its 33 came after the breakout, so they followed reach instead of causing it. The playbook's no-call-to-action rule stands.
4. **Upload time.** Untested. John Carter is the only one of our 8 public Shorts published between 00:00 and 08:00 UTC (02:41 WAT, 20:41 New York). The other seven went out between 11:20 and 19:56 UTC.
5. **Film familiarity.** Not testable with our data.

Also measured: the viewers this Short did keep converted well. It gained +9 subscribers from 1,603 views (0.56%) against John Carter's +10 from 5,826 (0.17%), and 74 likes on 1,624 views (4.6%, live counts at ~9 h) against John Carter's first-day 3.0%. The shortfall is mid-video retention, and with it Shorts-feed reach. Its ~1.6K views are in the range of our earlier Shorts (1.4K–2.4K each, an older and shorter format). John Carter is the outlier.

**When the curve lands (~2026-12-10):** run `pull --channel ra-movie-recaps`, then `postmortem` on this folder. Lines now come from `captions/captions.json` automatically, because the CapCut draft has no text track. Read the curve against these windows:

- **0:05–0:43** covers the rule, Horus, Set's arrival, the joke, the hug and the horn, with nothing threatening yet. A steady leak here means a slow setup, with the ending already known.
- **1:08–1:20** comes right after the dagger. A cliff here means viewers took the betrayal as the payoff.
- **1:20–1:58** is the fight, before the promised eyes. A steady leak here means the wait for the hook's payoff ran too long.

**Yandou's version of the same story** (Gemini's watch log, cross-checked by Claude; `niches/movie-recaps/research/2026-12-08-goe-vs-yandou/`): its hook sells Horus's power and never mentions the eye. The eye is gouged at 0:45 (33%). The coup that fills all of this Short takes Yandou 37 s, followed by a dungeon, Set's tyranny, a vault heist, a chase, the underworld and a Sphinx cliffhanger. Both lessons are now in `movie-recaps-shorts` scripts.md §3 (hook) and §10 (segment choice).

### 2026-12-12: the curve against the 12-08 windows (Claude)

The pull now covers 3 days: 6,726 Analytics views, 64% average viewed, CTR 7.6% on 5,065 impressions, +30/−0 subscribers (0.45% of views, against John Carter's 0.07% over its whole run). The lines come from `captions.json`, which is 1.0 s shorter than the upload, so they may be off by up to 1 s.

- [measured] **0:05–0:43 (setup):** 46 points lost, but not as a steady leak. 11 points go by 0:08 as replays wear off, the same in all three recent Shorts. 27 points go between 0:08 and 0:21, and only 8 between 0:21 and 0:43. YouTube's relative retention (against videos of similar length) is below the 0.5 median only from 0:10 to 0:20.
- [measured] **1:08–1:20 (after the dagger):** 1.8 points lost. No cliff, so viewers didn't take the betrayal as the payoff.
- [measured] **1:20–1:58 (the fight, before the eyes):** 7.3 points over 38 s (0.19 points/s), the same slow rate as 0:43–1:08 (0.21 points/s). No sign that the wait for the payoff ran too long.
- [measured] From 0:30 on, relative retention stays between 0.62 and 0.81, and it's 0.75–0.81 from the eyes payoff (1:58) to the end.
- [measured] Against John Carter at the same seconds, the gap is 14 points at 0:20, 15 at 0:30, 13 at 1:00 and 7 at 1:30. It opens before 0:21 and narrows after, so this Short lost fewer viewers than John Carter in the middle.
- So the 12-08 reading, also written into `movie-recaps-shorts` scripts.md §3 ("It lost them mid-video"), doesn't hold. The early 6 h average-viewed gap came from 0:08–0:21. The curve can't say whether the hook spending the climax made those viewers leave.
- [observed, not checked against the cut] The lines at 0:08–0:21 are world lore: "In this world, gods stood taller than men, bled liquid gold, and could turn into monsters at will. His name was Horus, and that morning, tens of thousands packed the arena to watch his father, the king, hand him the throne." The Thing's Short also spends 0:08–0:15 on lore (the creature's rules) and lost even more there. In the same seconds, John Carter's lines explain what's happening to him on screen. Gemini: watch 0:05–0:22 of the final export and say what's on screen during these lines.
