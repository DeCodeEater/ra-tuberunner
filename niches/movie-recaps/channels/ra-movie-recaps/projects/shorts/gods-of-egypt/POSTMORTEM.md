# Post-mortem: gods-of-egypt

<!-- generated:start (youtube_analytics.py postmortem rewrites this block) -->
Video: [Never Accept Your Uncle's Gift](https://youtu.be/c-HFxNOvM-U) · short · 2:21.0 · public · published 2026-12-07
Data pulled 2026-12-08T04:44:13+00:00 (YouTube runs 2-3 days behind). Measured numbers; the readings under each drop are [observed] guesses until someone watches the cut.

## Totals

- Views 0 · watch time 0 min · avg view 0:00.0 (0%)
- Likes 0 · comments 0 · shares 0 · subs +0/-0
- Impressions / CTR: no reach data yet (run `reach-job` once, then `pull` after ~2 days)

## Retention

No retention curve yet. YouTube needs more views, or the data hasn't landed (2-3 days).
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
