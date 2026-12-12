# Ra Movie Recaps: channel health and Shorts performance (vidIQ data, as of 2026-12-12)

Source key. Every number below came from a vidIQ MCP tool call made on 2026-12-12 (UTC ~05:56). Sources are written as the tool name plus its parameters, since vidIQ returns no public URL. Video links are the public YouTube URLs.
- **AUDIT** = `vidiq_youtube_channel_audit` (channel UCx3w0ravcwxIUTx8nORGFKQ). Current period 2026-11-10..2026-12-09 vs previous 2026-10-11..2026-11-09, Pacific time. YouTube Analytics had not reported 2026-12-10 yet.
- **UV** = `vidiq_user_videos` (lifetime public counters at call time, all privacy states)
- **CA-video** = `vidiq_channel_analytics`, dimension video, 2026-10-01..2026-12-11 (data in practice ends 2026-12-09)
- **CA-day** = `vidiq_channel_analytics`, dimensions day + creatorContentType, 2026-11-25..2026-12-11
- **CA-ret** = `vidiq_channel_analytics`, report audience_retention, video==U12sGp-Yq_c (2026-11-14..2026-12-12)
- **STW** = `vidiq_channel_analytics_extended`, report shorts_stayed_to_watch, 2026-11-12..2026-12-11 (exclusive end), read from YouTube Studio through the vidIQ extension
- **AUD** = `vidiq_channel_analytics_extended`, report audience (Studio, 28 days / 7 days)
- **VS** = `vidiq_video_stats`, hourly, U12sGp-Yq_c, 2026-12-09T07:00Z..2026-12-12T06:00Z
- **UC** = `vidiq_user_channels`

Videos: The Thing = [U12sGp-Yq_c](https://www.youtube.com/shorts/U12sGp-Yq_c) "One of them is not human: a shocking truth revealed" (1:58, published 2026-12-09 07:30 UTC). Gods of Egypt = [c-HFxNOvM-U](https://www.youtube.com/shorts/c-HFxNOvM-U) "Never Trust a God with a Gift" (2:21, 2026-12-07 19:47 UTC). John Carter = [gJFwTn6jRXc](https://www.youtube.com/shorts/gJFwTn6jRXc) "Earth Made Him Normal. Mars Made Him a God." (2:57, 2026-12-06 01:41 UTC, which is 2026-12-05 in Pacific reporting time).

Credits: the balance was 82 at the start. I spent 45 (audit 10, user_videos 5, channel_analytics 3×5, analytics_extended 2×5, video_stats 5). The account then showed 2 credits left, so about 35 more were spent by other tasks on the same vidIQ account at the same time. `vidiq_subscriber_insights` was refused for lack of credits, with nothing charged. No generation, upload or edit tools were called.

## Channel-level: subs, views trend, Shorts vs long-form share, cadence, 30/90-day trends

### Takeaway
The whole channel is one viral Short. John Carter took 278.8K Shorts views on a single day (Dec 6, Pacific). That was about 89% of the 30-day total of 314.9K views and 213 of the 257 subscribers gained. Outside that spike, daily Shorts views went back to the 5K–12K range within three days. Long-form is effectively absent. Its only video (Edge of Tomorrow, 2.2K views) is no longer in the channel's video list.

### Cited Findings
- 268 subscribers, 316,329 lifetime views, 3 public videos — UC
- 30-day totals, all formats (Nov 10–Dec 9 vs Oct 11–Nov 9): 314.9K views (+5,514%), 176.6K engaged views (+5,807%), 6.3K watch hours (+14,596%), 257 subscribers gained (+1,877%), 7 lost. Net +250 vs +13 the period before — AUDIT
- Shorts, 30 days: 312.6K views (prev 5.6K), 175.8K engaged views, 373.3K watch minutes, 255 subs gained / 7 lost, AVD 2:02 (prev 0:50), average percentage viewed 70.1% (prev 55.1%) — AUDIT
- Long-form, 30 days: 2.2K views, 815 engaged views, 3.4K watch minutes, 2 subs gained, AVD 3:42, APV 25.6% (prev period: 3 views) — AUDIT
- Shorts vs long-form share, 30 days: Shorts are about 99.3% of views (312.6K of 314.9K) and 255 of 257 subscribers gained — AUDIT (derived)
- Last 14 days vs the 14 before (Shorts): 310.5K views vs 1.6K; 252 subs vs 2 — AUDIT
- Daily Shorts views (Pacific): Nov 26–Dec 4 between 1 and 45 a day. Dec 5: 6,795. Dec 6: 278,785 (156,758 engaged, 187 subs). Dec 7: 12,473 (22 subs). Dec 8: 7,163 (21 subs). Dec 9: 5,112 (10 subs). Nov 25 had 1,449 (He Has Infinite Lives upload) — CA-day
- The audit's "biggest days" list for Shorts: Dec 6 156.8K engaged views (31,351× the period's median day of 5), Dec 7 6.6K, Dec 8 3.9K — AUDIT
- Daily long-form views: Dec 2 250, Dec 3 598, Dec 4 882, Dec 5 414, Dec 6 55, Dec 7 25, Dec 8 12, Dec 9 13 — CA-day
- Long-form traffic, 30 days (engaged views): suggested 464 (56.9%), browse/subscriber 315 (38.7%), search 2 (0.2%) — AUDIT
- Shorts traffic, 30 days (engaged views): Shorts feed 156.1K (88.8%), browse/subscriber 13.9K (7.9%), YouTube search 2.6K (1.5%), other YT pages 2.5K (1.4%), channel pages 668 (0.4%) — AUDIT
- Upload history (all Shorts; every pre-December upload is now unlisted): Oct 17, Oct 18, Oct 20, Oct 27, Nov 9, Nov 25, then Dec 6, Dec 7, Dec 9. Public now: only the three December Shorts — UV
- The long-form video does not appear in vidIQ's list of the channel's public, unlisted and private videos — UV. The repo's own post-mortem shows it was published 2026-12-02 as wbXdPUY1XTA, 14:27, with 2,201 views, CTR 2.8% on 22,940 impressions, and 26.6% still watching at 25% — [local POSTMORTEM.md](niches/movie-recaps/channels/ra-movie-recaps/projects/long/edge-of-tomorrow/POSTMORTEM.md)
- Monetization progress: subscribers 268 of 1K needed; public watch hours, last 365 days: 0 of 4K; Shorts views, last 90 days: 308.9K of 10M. From 2027-02-01 new applicants need 8K hours or 20M Shorts views — AUDIT
- The audit's similar channels by content (30-day public views): PlotNexa 14.1K subs, 9.3M (+354%); Flick Chronix 3.7K subs, 393.4K (−63.8%); Salley 418 subs, 7.3K; Thrillix 394 subs, 17.6K; Recap Vault 1.2K subs, no data — AUDIT

### Inferences
- The "+5,514%" headline growth is not a trend. It is one Short going viral on one day, and the 30-day comparison flatters it. A fair baseline outside John Carter is the ~5–12K Shorts views a day from Dec 7–9, which includes Gods of Egypt's own first days.
- Upload cadence has just changed: three public Shorts in four days (Dec 6–9), after a ~6-week stretch of one-off uploads that were later unlisted. There is not yet enough history for a cadence trend.
- Watch hours from Shorts don't count toward YPP's 4K-hour path. With the long-form gone, the channel shows 0 public long-form hours, so the 10M-Shorts-views path is the only one moving.
- I could not confirm why the long-form is missing (deleted, or removed by YouTube), because vidIQ only shows that it is absent. Check that in Studio, since a copyright removal would matter to the 2-second-rule workflow.

### Gaps
- A true 90-day breakdown wasn't pulled; the audit covers only 30+30 days. Before mid-October the channel had nothing public anyway.
- `vidiq_channel_performance_trends` (the channel's view-accumulation curve) wasn't run, because with 3 public videos the baseline would mean little and credits ran out.
- There's no thumbnail CTR or impressions data for Shorts. The audit states "Thumbnail impressions, click-through rate ... are not available here."

## The 3 latest Shorts: views, engagement, velocity, vs channel median, comments

### Takeaway
All three clear the user's ≥80% stayed-to-watch target, and The Thing's opening is the strongest (90.2%). Only John Carter reaches ≥70% average viewed, though, and none keeps the curve above 70%. The Thing loses about a quarter of its audience between ~8 s and ~13 s. Each newer Short got roughly 1/40th of John Carter's Shorts-feed impressions (4.5K–5.7K vs 204.8K). So the follow-ups were not refused on retention. YouTube tested them on a small pool and did not widen it.

### Cited Findings
**Lifetime public counters (UV, at call time):**
| Short | Views | Likes | Like rate | Comments |
|---|---:|---:|---:|---:|
| The Thing (U12sGp-Yq_c) | 8,316 | 361 | 4.3% | 2 |
| Gods of Egypt (c-HFxNOvM-U) | 7,011 | 283 | 4.0% | 3 |
| John Carter (gJFwTn6jRXc) | 305,535 | 5,315 | 1.7% | 33 |
(like rate derived = likes / views)

**Studio analytics through ~Dec 9–11 (CA-video):**
| Short | Views | Engaged | Engaged share | AVD | Avg % viewed | Subs gained | Subs / 1K views | Shares |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| John Carter, 2:57 | 298,750 | 167,633 | 56.1% | 124 s | 70.34% | 213 | 0.71 | 37 |
| Gods of Egypt, 2:21 | 6,722 | 3,792 | 56.4% | 90 s | 64.53% | 30 | 4.46 | 3 |
| The Thing, 1:58 | 3,483 | 2,336 | 67.1% | 71 s | 60.49% | 9 | 2.58 | 2 |
(engaged share and subs/1K derived)

**Stayed-to-watch, Nov 12–Dec 10 (STW):**
| Short | Stayed to watch | Shorts-feed impressions | Views |
|---|---:|---:|---:|
| The Thing | 90.22% | 5,696 | 7,736 |
| Gods of Egypt | 85.38% | 4,515 | 6,868 |
| John Carter | 82.24% | 204,796 | 300,833 |
| Older unlisted Shorts (6) | 65.87%–77.39% | 115–1,440 each | 151–1,829 |
| Channel total | 82.38% | 217,385 | 318,550 |

- vidIQ's outlier score against the channel's typical views at the same age: John Carter 182.85×, Gods of Egypt 3.31× — AUDIT. The Thing was not scored; it was published after the audit window's last full day.
- Retention quartiles (AUDIT). John Carter: 1% 151.7%, 10% 90.5%, 25% 80.8%, 50% 67.0%, 75% 60.9%, 100% 55.1%, better than 63.8% of similar-length videos at 50%. Gods of Egypt: 145.9%, 85.0%, 68.7%, 61.7%, 56.8%, 47.5%, better than 71.2% at 50%.
- The Thing's full retention curve (CA-ret; ratio of starting viewers, positions × 118 s): 1% 135.8%; 5% (~6 s) 109.2%; 7% (~8 s) 100.7%; 8% (~9 s) 92.1%; 10% (~12 s) 78.3%; 12% (~14 s) 72.2%; 16% (~19 s) 69.1% (first point under 70%); 20% (~24 s) 66.3%; 25% (~30 s) 63.9%; 40% (~47 s) 60.5%; 43–47% (~51–55 s) 59.2%→56.1%; 50% (~59 s) 55.2%; 75% 51.6%; 100% 49.2%.
- The Thing's retention against similar-length videos (relativeRetentionPerformance, CA-ret): 0.65 at 1%, falling to a low of 0.338 at 11–12% (~13–14 s). In other words, at that moment it holds viewers worse than about two-thirds of comparable videos. It then recovers to 0.61 at 30%, 0.75 at 70% and 0.82 at the end.
- The Thing's view velocity (VS, public counter): 398 views at 1.2 h (336 VPH), 1,451 at 3.5 h (451 VPH, the first-day peak), 2,065 at 6 h, 2,628 at 12.8 h (85 VPH), 3,027 at ~20 h (7 VPH). Then a second wave on Dec 10: 3,476 at 09:28 UTC → 6,839 at 20:40 UTC, peaking at 484 VPH around 18:00 UTC. Afterwards 7,418 at ~46 h, 8,158 at ~57 h, and 8,303 at ~68 h (Dec 12 03:06 UTC, 0–10 VPH, i.e. flat). Likes went from 31 → 361 and comments from 0 → 2.
- Channel median Shorts views. All 9 Shorts ever uploaded (lifetime, UV): 227; 1,426; 1,604; 1,634; 1,829; 2,432; 7,011; 8,316; 305,535 → median 1,829. The 3 public Shorts → median 8,316 (derived).
- Comments. The audit's sample of the most-liked comments (last 30 days) on John Carter is all positive or nostalgic: the Barsoom password (23 likes); "great movie, seriously underrated" (11); "Underrated as fuck" (6); a "no sequel / I wish Disney didn't abandon this project" lament (5); "very underrated" (5); "John Carter" (4); "decent movie, but the budget was outrageous" (1); "Goated movie" (1). On Gods of Egypt the only sampled comment is from another recap creator (@QuantumBinge) proposing a "recap the same movie" challenge (1 like). He also congratulated the channel on John Carter's "first big win" — AUDIT
- Daily data shows John Carter's Shorts views were 278,785 on Dec 6 and 12,473 / 7,163 / 5,112 on Dec 7–9. Those daily totals include Gods of Egypt from Dec 7 — CA-day

### Inferences
- **The follow-ups did not fail the opening test.** The Thing (90.2%) and Gods of Egypt (85.4%) beat John Carter's 82.2% on stayed-to-watch. That is a sample-size caveat, though: 5.7K and 4.5K impressions against 204.8K, and stayed-to-watch usually falls as a Short reaches colder viewers.
- **What separates them is the middle of the video.** John Carter is still at 80.8% at 25%. Gods of Egypt is at 68.7% and The Thing at ~63.9% there. For The Thing the problem is concentrated in ~8–14 s, where it loses ~29 points and sits at its worst against similar videos (0.338). That is the moment right after the hook, roughly where the setup or first exposition line plays. Someone needs to watch the cut at ~8–14 s and ~51–55 s (a second, smaller fall of ~3 points) to name the cause. I did not watch the footage.
- **The likely reason for the small test pools is the average percentage viewed and the falling curve, not the swipe rate.** John Carter's 70.3% APV over 2:57 earned the second, larger push; 60–65% did not. This is an inference: vidIQ does not expose YouTube's distribution decision.
- **The Thing's second wave on Dec 10** (~+3.4K views over ~11 hours) shows YouTube tested it a second time and then stopped. It ended flat at ~8.3K by 68 h.
- **Engagement runs opposite to reach.** The smaller Shorts have much higher like rates (4.0–4.3% vs 1.7%) and subs per 1K views (2.6–4.5 vs 0.7). The core viewers who get them like them, and John Carter's huge reach turned only weakly into subscribers.
- Against the user's own targets (≥80% stayed, ≥70% average viewed, curve never below 70%): John Carter passes 2 of 3, Gods of Egypt and The Thing 1 of 3. None keeps the curve above 70%. John Carter crosses below it between 25% and 50%, Gods of Egypt before 25%, The Thing at ~16% (~19 s).

### Gaps
- Comments on The Thing (2) and Gods of Egypt (3) weren't read in full: credits ran out before `vidiq_video_comments`. There are too few for any sentiment reading anyway.
- No full 100-point curves for John Carter or Gods of Egypt (only the audit's quartiles), and no `vidiq_video_stats` velocity series for those two. Both were skipped to save credits.
- No per-Short traffic-source split (Shorts feed vs browse vs search) for each Short.
- The numbers don't line up exactly across tools. Views include counting changes, which STW flags with its anomaly note on external views. UV views are lifetime and current; CA and STW end around Dec 9–10. Compare within one source.

## What vidIQ's channel audit flags, and which flags are real

### Takeaway
vidIQ's current audit is not an SEO checklist. It does not score titles, tags, descriptions or upload consistency at all; it is an analytics comparison. What it flags: one huge outlier (John Carter 182.85×), weak conversion of views into subscribers on that outlier (0.7 per 1K), long-form retention collapse (APV 25.6%), and how far the channel is from YPP. The tags flag below came from my own reading of the tag data, not from the audit, and it is a real problem.

### Cited Findings
- Sections the audit returns: long-form and Shorts period tables, traffic sources, retention quartiles, monetization, demographics, a comment sample, similar channels and niche breakouts. Its "reply format" asks the reader to find "the one thing holding this channel back". It has no title, tag, description or consistency scoring — AUDIT
- Long-form average percentage viewed: 25.6% (−61% vs the previous period's 66.5%, which was on 3 views) — AUDIT
- Outlier scores: John Carter 182.85×, Gods of Egypt 3.31×. Subscribers per 1K views: 0.7 vs 4.5 — AUDIT
- YPP gaps: 268 of 1K subscribers, 0 of 4K hours, 308.9K of 10M Shorts views — AUDIT
- The audit's niche label for the channel is "Action Movie Recaps" (Shorts). Its breakout examples there include an off-topic Islamic azan Short (2.4M, 206.4×) and many hashtag or date-titled uploads — AUDIT
- Tags currently on the public Shorts (UV):
  - The Thing: "mov", "movie recap", "story recap", "mc recap", "sci fi", "alien movies", "horror movie", "old movies", "viral shorts", "narration video"
  - Gods of Egypt: "Gods of Egypt", "movie recap", "Egyptian gods", "mythology movie", "set", "ancient egypt", "story recap", "egyptian mythology explained", "mc recap", "egyptian gods explained"
  - John Carter: "bruno mars", "movie recap", "story recap", "viral shorts", "viral"
- The older unlisted Shorts had no tags, or hashtag titles that named cast and film (e.g. "#therevenant #leonardodicaprio") — UV

### Inferences
- **Real problem (from the data, not the audit): the tags break the channel's own metadata policy.** All three public Shorts carry "movie recap", "story recap" and "mc recap". The policy bans "recap" terms in tags and descriptions. John Carter also carries "bruno mars", which has nothing to do with the film. It is probably a stray autocomplete or a mistake, and YouTube can treat unrelated tags as misleading metadata. The fix is to remove the "recap" tags and "bruno mars" in Studio; the user does that by hand.
- **Real:** the low subs per 1K views on John Carter (0.7) shows the viral viewers were film nostalgics, not channel followers. Comments are about the film, not the channel. The useful lesson: Gods of Egypt and The Thing convert 4–6× better per view.
- **Real, but moot right now:** long-form retention (25.6% APV, 26.6% at 25% in the repo post-mortem) is bad, but the only long-form video is gone from the channel.
- **Generic or not applicable:** the YPP table is accurate but far off (3% of the Shorts-views path). The niche "breakouts" are mostly unrelated or hashtag-stuffed Shorts, and their titles name films and studios or use #movierecap. Any advice to copy that metadata does not apply under our policy (no studio, cast, author or "recap" keywords).
- vidIQ gave no advice to add studio, cast or "recap" keywords anywhere in this run, so there was nothing to reject on those grounds. If later vidIQ advice suggests it, treat it as not applicable under the channel's metadata policy.

### Gaps
- The audit did not score titles or thumbnails. `vidiq_score_title` and `vidiq_score_thumbnail` were not run because credits ran out.
- No description text was pulled; `vidiq_user_videos` returns tags but not descriptions.

## Subscriber and audience insights

### Takeaway
The audience is adult men (25–44 is 59.5%, male 89.8%), and almost all of them are new: 99.9% of viewers in the last 28 days were first-time viewers, with no regular viewers at all. vidIQ could not yet say what other channels they watch or when they are online.

### Cited Findings
- Age, signed-in viewers, 30 days, all formats: 13–17 5.4%; 18–24 18.8%; 25–34 39.5%; 35–44 20.0%; 45–54 8.7%; 55–64 4.5%; 65+ 3.1% — AUDIT
- Gender: male 89.8%, female 10.0%, user-specified 0.2% — AUDIT
- Viewer segments, 28 days: new 99.92%, casual 0.08%, regular 0% — AUD
- "Other channels your audience watches", 28 days: insufficient data. "When your viewers are online": insufficient data — AUD
- "Other content your audience watches", 7 days: one Short, video CyrnlGlq6D8 from channel UC6rP6AkWMNTYGusn7dhmvbw (not identified; no credits left for a lookup) — AUD
- Subscriber overlap (`vidiq_subscriber_insights`): not retrieved, because the call was refused for lack of credits, with no charge
- Subscribers: +257 / −7 in 30 days, from 13 the month before — AUDIT

### Inferences
- With 0% regular viewers, the channel has no returning audience yet. Each Short depends almost entirely on cold Shorts-feed tests (88.8% of Shorts engaged views come from the feed). The opening seconds and the mid-video hold therefore count for everything.
- The 25–44 male tilt fits the films that worked, all 1980s–2010s sci-fi and fantasy (The Thing 1982, John Carter 2012, Gods of Egypt 2016), and the "underrated / nostalgia" comment tone.

### Gaps
- Geography (country split) wasn't pulled for lack of credits.
- There is no subscriber-overlap or "other channels" list yet; YouTube reports insufficient data at this size.

## Forecast for a next Short

### Takeaway
I made no forecast. vidIQ's `vidiq_view_forecast` needs the actual video file (`videoUrl`, 15 credits) to forecast a Short, and the account has 2 credits left.

### Cited Findings
- The tool's description: "A Short's forecast reads its frames and audio and always needs it [videoUrl]"; 15 credits with videoUrl — `vidiq_view_forecast` tool description
- Balance after this research: 2 credits (0 renewable, 2 add-on). Renewable credits reset 2026-12-22 to a 150 cap — `vidiq_balance`

### Inferences
- An empirical stand-in from this channel's data: with John Carter excluded, a public Short got ~7–8K views in its first 3–5 days (Gods of Egypt 7,011, The Thing 8,316; UV), off 4.5–5.7K feed impressions. A next Short with an 85–90% opening but ~60–65% average viewed should land in that range again. A breakout needs the mid-video hold to reach John Carter's level (~80% at 25%, ≥70% average viewed). This is a projection from 2 data points, not a forecast.

### Gaps
- A model-based forecast for the next Short needs the rendered file uploaded to vidIQ and 15 credits, after the Dec 22 reset or a top-up.
