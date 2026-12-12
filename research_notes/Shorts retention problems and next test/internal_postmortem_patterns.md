# Internal post-mortem patterns: Ra Movie Recaps' 3 latest Shorts (data as of 2026-12-12)

Scope: built only from our own repo files. Paths below are relative to `C:/Anitgravity/ra-tuberunner/`. Short source labels used throughout:

- **latest.json** = `niches/movie-recaps/channels/ra-movie-recaps/analytics/latest.json` (pull 2026-12-12T02:51 UTC; YouTube lags 2-3 days). Per-second numbers were read from its 100-point `retention` arrays (`watch` = audience share incl. replays, `relative` = YouTube's relative retention vs. videos of similar length, 0.5 = median).
- **history** = `.../analytics/history/2026-12-06.json`, `2026-12-08.json`, `2026-12-09.json`, `2026-12-12.json`
- **reach CSVs** = `.../analytics/reach/channel_reach_basic_a1/*.csv` (daily thumbnail impressions + CTR per video)
- **OVERVIEW** = `.../analytics/OVERVIEW.md`
- **PM-JC / PM-GoE / PM-Thing** = `.../projects/shorts/{john-carter,gods-of-egypt,the-thing}/POSTMORTEM.md`
- **SCRIPT-JC / SCRIPT-GoE / SCRIPT-Thing** = `.../projects/shorts/<p>/SCRIPT_NOTES.md`
- **BRIEF-Thing**, **EDIT-Thing**, **CUTREV-Thing** = `.../projects/shorts/the-thing/{BRIEF,EDIT_PLAN,CUT_REVIEW}.md`; **PROMO-Thing / PROMO-JC**; **EDIT-JC** = `john-carter/EDIT_PLAN.md`; **CUTREV-GoE** = `gods-of-egypt/GEMINI_CUT_REVIEW.md`
- **scripts.md** = `.agents/skills/movie-recaps-shorts/references/scripts.md` (working-tree version, uncommitted edits present)
- **brand** = `.../ra-movie-recaps/brand/short-form.md`; **CHANNEL** = `.../ra-movie-recaps/CHANNEL.md`
- **Gemini study** = `niches/movie-recaps/research/2026-12-12-gemini-shorts-retention/README.md`

Tags: **[measured]** = read from analytics data; **[observed]** = stated in a project/playbook file from someone looking at a cut, script or frames; **[inferred]** = my reasoning from the numbers. Retention targets (BRIEF-Thing §1, user 2026-12-08): ≥80% stayed to watch, ≥70% average viewed, curve never below 70%.

---

## Q1. Per-Short performance: what each Short got and where its curve drops

### Takeaway
Only John Carter met the 70% average-viewed target (70.34%), and none of the three kept the curve above 70% (JC falls under at 74 s, GoE at 32 s, The Thing at 19 s). All three hold the hook equally well (≈100-102% at 8 s); their big losses all sit between about 0:08 and 0:21, where the newest Short, The Thing, lost the most of the three: 29 points in 7 seconds.

### Cited Findings

**Headline numbers [measured]**

| | John Carter | Gods of Egypt | The Thing |
|---|---:|---:|---:|
| Video / title | gJFwTn6jRXc, "Earth Made Him Normal. Mars Made Him a God." | c-HFxNOvM-U, "Never Trust a God with a Gift" | U12sGp-Yq_c, "One of them is not human: a shocking truth revealed" |
| Published (UTC) | 2026-12-06 01:41 | 2026-12-07 19:47 | 2026-12-09 07:30 |
| Length | 177 s (2:57) | 141 s (2:21) | 118 s (1:58) |
| Analytics views | 298,765 | 6,726 | 3,483 |
| Live views (Data API) | 305,141 | 7,005 | 8,302 (still climbing; Analytics lags) |
| Avg view duration | 124 s (2:04) | 90 s (1:30) | 71 s (1:11) |
| Avg % viewed | 70.34% | 64.49% | 60.49% |
| Retention at 3 s ("hook kept") | 133% (first point 152%) | 125% (146%) | 117% (136%) |
| At 25 / 50 / 75% of runtime | 80.8 / 67.0 / 60.9% | 68.7 / 61.7 / 56.8% | 63.9 / 55.2 / 51.6% |
| End of curve | 55% (relative 0.82) | 48% (0.83) | 49% (0.82) |
| First second below 70% | 74.3 s | 32.4 s | 18.9 s |
| Lowest relative retention | 0.58 at 74 s | 0.48 at 15.5 s | 0.34 at 14.2 s |
| Subs gained / lost | +213 / −7 (0.07% of views) | +30 / −0 (0.45%) | +9 / −0 (0.26%) |
| Likes / view (Analytics) | 1.75% | 4.06% | 3.79% |
| Comments / shares | 22 / 37 | 2 / 3 | 1 / 2 |
| Thumbnail impressions, CTR | 107,153, 11.8% (5 days) | 5,065, 7.6% (3 days) | 72, 11.1% (1 day only) |

Sources: latest.json (per-video `analytics`, `public_stats`, `retention_summary`, `reach`); OVERVIEW; PM-JC, PM-GoE, PM-Thing generated blocks.

- **Stayed to watch / swiped away** is Studio-only (not in the API) — PM-JC, PM-GoE ("The 'viewed vs swiped away' split is only in Studio"). The only figures in our files are Studio's first 6 h: John Carter 81.5% stayed, Gods of Egypt 80.5% — [PM-GoE 2026-12-08 table]. None recorded for The Thing.
- **Traffic sources [measured]** (latest.json `traffic`):
  - JC: SHORTS 257,683 (86.3%), SUBSCRIBER 31,979, YT_SEARCH 4,488, YT_OTHER_PAGE 4,189, YT_CHANNEL 214, others <50 each.
  - GoE: SHORTS 5,584 (83.1%), SUBSCRIBER 771, YT_SEARCH 292, YT_OTHER_PAGE 44, YT_CHANNEL 26.
  - The Thing: SHORTS 3,373 (96.8%), YT_SEARCH 50, YT_OTHER_PAGE 45, YT_CHANNEL 11, SUBSCRIBER 2.
- **Daily thumbnail impressions [measured]** (reach CSVs): JC 320 (12-05), **92,336 (12-06, CTR 11.6%)**, 11,388 (12-07, 14.1%), 2,144 (12-08, 10.9%), 965 (12-09, 7.7%). GoE 1,356 (12-07, 7.7%), 2,849 (12-08, 8.9%), 860 (12-09, 3.4%). The Thing 72 (12-09, 11.1%). JC's breakout was a roughly one-day burst; by the 12-08 pull live views were already 294,112 (history/2026-12-08.json).

**Retention curve at matching seconds [measured]** (latest.json, nearest of 100 points):

| Second | JC | GoE | The Thing |
|---|---:|---:|---:|
| 3 s | 125% | 126% | 114% |
| 8 s | 100% | 100% | 101% |
| 10 s | 97% | 95% | 92% |
| 12 s | 94% | 88% | 78% |
| 15 s | 92% | 81% | 71% |
| 21 s | 88% | 75% | 67% |
| 30 s | 85% | 71% | 64% |
| 60 s | 77% | 64% | 55% |
| 90 s | 67% | 60% | 52% |
| Loss 8→15 s | 7.8 pts | 18.7 pts | 29.3 pts |
| Loss 15→30 s | 6.6 pts | 10.9 pts | 7.5 pts |
| Loss rate after 30 s | 0.21 pts/s | 0.21 pts/s | 0.17 pts/s |

**Drop windows and what was narrated/on screen**

- **The Thing** [measured drops, PM-Thing]: 0:04.7–0:08.3 −10.7 pts; **0:08.3–0:11.8 −22.5 pts**; 0:11.8–0:15.3 −6.8; 0:17.7–0:21.2 −2.9; 0:51.9–0:55.5 −2.8. Narration at 8–15 s: "but a creature frozen in the ice for 100,000 years. And it could copy any living thing, cell by cell. But there was one thing it couldn't copy: metal." The curve flattens at 15 s where "Minutes before takeoff, a young scientist named Kate…" starts (PM-Thing notes; captions.json is 1.3 s shorter than the upload, so ±1.3 s). Relative retention below 0.5 from 4.7 s to 26 s, low 0.34 at 12–15 s (PM-Thing).
  - Footage under those lines [observed, from the cut list, not checked against the final export]: v005 "bright Antarctic mountains" at 8.33 s, v006–v007 microscope shots of alien cells at 10.0–12.5 s, v008–v009 titanium plate at 12.5–14.9 s (EDIT-Thing cut list v1). In v1.3 the user had v003–v007 (0:05–0:11) replaced with: Henrik's copied face in the sac, the creature in the ice block ("reads murky on a phone"), a crewman and Kate peering into the ice, Kate at the microscope, microscope POV of the cells (EDIT-Thing v1.3).
- **Gods of Egypt** [measured, PM-GoE]: 0:04.2–0:08.5 −16.7; **0:08.5–0:12.7 −12.4**; 0:12.7–0:16.9 −9.1; 0:16.9–0:21.1 −4.0; 1:45.8–1:50.0 −2.5. 27 points lost 0:08–0:21, only 8 between 0:21 and 0:43; relative retention under 0.5 only 0:10–0:20. Narration there: "In this world, gods stood taller than men, bled liquid gold, and could turn into monsters at will. His name was Horus, and that morning, tens of thousands packed the arena to watch his father, the king, hand him the throne." (PM-GoE 2026-12-12). Planned footage [observed]: 7–12 s "gods among mortals, a golden god in flight, a god turning into a beast" (the rule's b-roll taken from the film's prologue, source 77–94), 12–18 s "Horus walks up to the throne, the packed arena, the king" (CUTREV-GoE beat table; SCRIPT-GoE beat map).
  - Post-hook stretches tested by the 12-08 hypotheses: after the dagger (1:08–1:20) only −1.8 pts; the fight before the eye payoff (1:20–1:58) −7.3 pts over 38 s (0.19 pts/s), same as 0:43–1:08 (0.21 pts/s); relative retention 0.62–0.81 from 0:30, 0.75–0.81 from 1:58 to end (PM-GoE 2026-12-12).
- **John Carter** [measured, PM-JC]: 0:03.5–0:08.8 −25.3 (replays draining from 152%); 0:08.8–0:14.2 −7.8; 0:17.7–0:23.0 −3.0; **1:03.7–1:09.0 −2.5 and 1:09.0–1:14.3 −4.6** (the backstory reveal: "It turned out his name was John Carter… hiding from Apache warriors in a cave in Arizona… glowing medallion… woke up here on Mars"). Relative retention 0.58–0.85 throughout, low 0.58–0.60 at 1:14 (PM-JC; latest.json). Footage at 6–17.7 s showed what the narration said: "waking, looking around, alien landscape, stumbling, tumbling" (EDIT-JC §3) [observed].

**Older Shorts in latest.json (comparison).** The edge-of-tomorrow, monster-hunter and a-quiet-place project folders are pre-script (BRIEFs say "ready for the film watch", 2026-12-11/12), so they have **no** analytics. latest.json does hold 6 older, now-unlisted Shorts of an older/shorter format [measured]:

| Title (published) | Len | Views | Avg % | 8 s → 15 s | Subs |
|---|---:|---:|---:|---|---:|
| He Has Infinite Lives (11-25) | 100 s | 1,824 | 46.5% | 80% → 58% (−21.9) | +2 |
| Gun's Don't Work (11-09) | 67 s | 2,423 | 56.3% | 103% → 77% (−25.9) | +6 |
| One man revenge #… (10-27) | 46 s | 1,425 | 70.9% | 94% → 75% (−19.1) | +1 |
| I was the weakest so i hunted a dragon (10-20) | 42 s | 1,635 | 67.1% | 83% → 64% (−19.6) | +2 |
| I hunted monsters to cure my dying mom (10-18) | 69 s | 225 | 103.5% | 132% → 116% (−15.5) | +1 (only 14 Shorts-feed views; 192 from channel page) |
| His darkside got super-powers (10-17) | 179 s | 1,602 | 55.7% | 116% → 82% (−34.4) | +4 |

(latest.json; OVERVIEW.) Their typical reach was 1.4K–2.4K views each (PM-GoE notes).

### Inferences
- [inferred] The Thing's 1-day impressions (72) are far too thin to read its CTR; its reach story is about the Shorts feed (96.8% of views) not stopping on it, not about clicks.
- [inferred] `SUBSCRIBER` in the YouTube Analytics API is the "Browse features" source (home/subscription feeds). JC drew 31,979 views there, GoE 771, The Thing 2. That is consistent with JC being pushed to browse surfaces during its breakout and The Thing getting no such push (so far).
- [inferred] JC's thumbnail impressions (107K) are much smaller than its views (299K), so CTR here mainly describes non-feed surfaces (browse/search), not the Shorts swipe feed.
- [inferred] Ranking by average % viewed follows the size of the 8–21 s loss exactly (JC < GoE < Thing), while the post-30 s slope is the same for all three. That makes the 8–21 s window the main thing that separates them.

### Gaps
- No Studio "stayed to watch / swiped away" figure for The Thing; JC/GoE figures are first-6 h only. The 80% stayed-to-watch target can't be checked on The Thing from our files.
- The Thing's analytics cover only ~3 days and 1 day of reach; live views (8,302) are 2.4× Analytics views (3,483), so its numbers will move.
- The Thing is "not linked" in OVERVIEW (format guessed from length) even though `the-thing/youtube.json` holds the id; the drop table's captions come from a draft 1.3 s shorter than the upload, so line-to-second matches are ±1.3 s (PM-Thing warning).
- Nobody has watched the final exports at the drop windows yet: PM-Thing asks Gemini to watch 0:05–0:18, PM-GoE 0:05–0:22. What was literally on screen in the shipped cut (vs the cut list) is unverified.

---

## Q2. Which problems repeat across all three (patterns) and which are one-offs

### Takeaway
One problem repeats in all three and in 8 of our 9 Shorts: a heavy loss in roughly 0:08–0:21, right after the hook stops holding replays. It is small when the narration describes the on-screen action (JC: 7.8 pts) and large when it is lore or "rules of the world" (GoE 18.7, The Thing 29.3). The other drops are one-offs: JC's backstory dip at 1:04–1:14, The Thing's dim "talky" middle, GoE's single-scene segment. The post-30 s decay and the endings look healthy and alike across all three.

### Cited Findings
- **Pattern 1: all three are ≈100–102% at 8 s, then split.** "From 8 s to 15 s The Thing falls from 102% to 72%. Over the same seconds John Carter falls from 103% to 92% and Gods of Egypt from 102% to 83%. After 15 s the slopes are similar… so most of the gap opens in those 7 seconds." [measured, PM-Thing 2026-12-12]. Confirmed in latest.json (table in Q1).
- **Pattern 1 is channel-wide, not just these three:** every older Short also lost 15–34 pts between 8 s and 15 s (Infinite Lives −21.9, Gun's Don't Work −25.9, darkside −34.4, dragon −19.6, revenge −19.1) [measured, latest.json]. JC is the only Short we have under 10 pts there.
- **What fills the window:** JC narrates what he's doing on screen (low gravity told as he tumbles and leaps); GoE narrates world lore ("In this world, gods stood taller than men…"); The Thing narrates the creature's rules ("frozen in the ice… could copy any living thing… couldn't copy metal") [measured timing + observed content, Gemini study "What our own curves add"; PM-GoE; PM-Thing].
- **Same Beat-2 rule, different delivery:** "The research's fix is to state the 'fatal rule' in seconds 3–10. scripts.md already says that (Beat 2…). The Thing did it, in three sentences, and lost the most. John Carter's rule came through what the character was doing on screen. So the lead is about how Beat 2 is told, not whether it's there." [Gemini study README, Claude's check].
- **Pattern 2: the replay inflation at the start is normal and similar:** first points 136–152%, all draining to ~100% by 8 s; PM-JC 2026-12-08 says JC's drop 1 "is mostly replays draining… It isn't a story problem", and PM-JC 2026-12-12 confirms all three are at 102–103% at 8 s [measured].
- **Pattern 3: the middle and end are not the problem.** After 30 s all three lose 0.17–0.21 pts/s; end-of-video relative retention is 0.82–0.83 for all three; GoE's relative retention is 0.62–0.81 from 0:30 on [measured, latest.json; PM-GoE].
- **Pattern 4: none meets the "never below 70%" target**, and the crossing point moves earlier as the 8–21 s loss grows: 74.3 s (JC), 32.4 s (GoE), 18.9 s (The Thing) [measured, latest.json].
- **Pattern 5: small Shorts convert better per view.** GoE +30 subs on 6,726 views (0.45%), The Thing +9 on 3,483 (0.26%), JC 0.07%; GoE first 6 h: +9 on 1,603 (0.56%) vs JC +10 on 5,826 (0.17%), likes 4.6% vs 3.0% [measured, PM-GoE]. GoE "The shortfall is mid-video retention, and with it Shorts-feed reach" (12-08 reading, later moved to 0:08–0:21) [PM-GoE].
- **One-off, JC:** backstory reveal 1:03.7–1:14.3 lost 7.1 pts, "about 4x the rate across the rest of the curve" in Studio; viewers came back at the line tying it to a present threat [measured, PM-JC; scripts.md §3].
- **One-off, The Thing (weak middle predicted pre-publish):** the script itself flagged "Weakest stretch: 40–63 s (Kate's warning and Juliette's setup)… mostly faces in rooms, at 'dim' to 'OK' brightness" [observed, SCRIPT-Thing]; Gemini's cut review flagged 45–60 s "15 seconds of dim indoor talking heads (mostly muted lips)" as the "highest Half-1 scroll-away risk" [observed, CUTREV-Thing]. The data show only one small drop there (0:51.9–0:55.5, −2.8 pts) [measured, PM-Thing], so this predicted problem barely showed.
- **One-off, GoE:** the cut covered 7.1 film-minutes in one coronation scene, vs JC's 19.4 film-minutes across five settings; but "through the long coronation scene (0:30–1:58) it lost viewers no faster than John Carter" [measured, PM-GoE; scripts.md §10].
- **One-off, The Thing (production):** several changes nobody named as a test happened at once on this Short: the hook shot is a 2.67 s unsplit hold (only approved hold; BRIEF-Thing §3, EDIT-Thing), a user-applied LUT + sharpen + film grain and a 1440×1440 export (EDIT-Thing v1.3), the High-tier studio and G0.3 trailer-skip experiment (BRIEF-Thing §3), captions in After Effects (CHANNEL step 11; brand, user decision 2026-12-08), and the same music track JC used, "Desert Signal Loop" (EDIT-Thing v1.1 music; EDIT-JC G3.3).

### Inferences
- [inferred] The common factor in the 8–21 s loss is not the hook sentence (all three hold to 8 s) but sentences 2–4: when they leave the on-screen action to explain lore/rules, viewers swipe. The Thing put 3 explanatory sentences there over footage cut away from the action (ice block, microscope, mountains, a titanium plate); GoE put 2 lore sentences over prologue b-roll and a ceremonial set-up; JC's rule played over the very action it described.
- [inferred] Because the post-30 s slope is the same for all three, fixes aimed at the middle (segment breadth, shorter runtime, more set pieces) are unlikely to close most of the gap; fixes aimed at 0:05–0:21 are.
- [inferred] The older Shorts show the same early cliff, so this has been the channel's main retention problem since October, and JC escaped it, rather than the two newer Shorts slipping into it.

### Gaps
- The footage-vs-narration explanation is unproven: the narration and the footage both change at the 8 s mark, so the cause isn't separated, and the final exports haven't been watched at those windows (PM-GoE, PM-Thing, Gemini study all mark the cause [observed]).
- No scripts or cut lists for the older unlisted Shorts are in the repo, so I couldn't check what their 8–15 s narration was.

---

## Q3. What each POSTMORTEM concluded and recommended; were the recommendations applied, and did they help?

### Takeaway
The lessons drawn from the first 6 hours (keep the reveal short, don't put the climax in the hook, use several settings, keep it short) were all applied to The Thing, and The Thing did worse. That's because the 12-08 diagnosis of Gods of Egypt was wrong: its gap opened at 0:08–0:21, not mid-video. Meanwhile The Thing followed the one playbook rule that may be hurting most: state the rule early. It did that with three lore sentences.

### Cited Findings
- **JC POSTMORTEM (2026-12-08 and 12-12):** drop 1 is replay drain, "not a story problem"; drops 4–5 (1:03.7–1:14.3) are the backstory reveal, "The lesson is already in the playbook (scripts.md §3)": keep the reveal to ~2 sentences (~6 s), show main-setting footage, end on a present threat [PM-JC; scripts.md §3]. Also: "the first ~6 hours predicted the final shape within 1.5 points" (80.1/65.5/59.7% → 80.8/67.0/60.9%) — "one video, not yet a rule" [measured, PM-JC 2026-12-12]. Upload time: JC is "the only one of our 8 public Shorts published between 00:00 and 08:00 UTC" [PM-JC].
- **GoE POSTMORTEM 2026-12-08 (first 6 h, via Studio):** (1) "The hook gives away the climax" — true of the script, effect [observed]; (2) "One long scene, not a chain of set-pieces" — true and measurable; (3) comments drove JC — "Not supported"; (4) upload time — "Untested"; (5) film familiarity — not testable. Yandou's version of the same film hooks on Horus's power, gouges the eye at 0:45 (33%), and covers a dungeon, vault heist, chase, underworld and Sphinx; both lessons were written into scripts.md §3 and §10 [PM-GoE].
- **GoE POSTMORTEM 2026-12-12 (full curve) reversed the 12-08 reading:** "the 12-08 reading, also written into `movie-recaps-shorts` scripts.md §3 ('It lost them mid-video'), doesn't hold. The early 6 h average-viewed gap came from 0:08–0:21. The curve can't say whether the hook spending the climax made those viewers leave." No cliff after the dagger, no leak waiting for the eyes [measured, PM-GoE]. scripts.md §3 and §10 now carry the correction ("this pair doesn't show that one long scene cost viewers") [scripts.md].
- **The Thing POSTMORTEM (2026-12-12):** most of the gap opens 8–15 s; relative retention 0.34 there; the lines are the creature's rules while JC's describe action; asks Gemini to watch 0:05–0:18 [PM-Thing]. No recommendation yet; it was written before the "name one test" step existed.
- **What The Thing applied (script and brief written 2026-12-08, after the 12-08 PMs):**
  - "The hook isn't the climax… Gods of Egypt hooked on its climax and fell to 52% average viewed" → helicopter face-split hook, Juliette's bigger turn at 56–74% [SCRIPT-Thing "How it's built"].
  - "Several set pieces and settings" (scripts.md §10) → segment B′, ~13 film-minutes, cabin/shower/crash/base/attack/test [BRIEF-Thing §4].
  - "No exposition stops… the rule gets one or two sentences, laid over creature and crash footage" [BRIEF-Thing §4] → in the script the rule took sentences 2–4 (~5–14 s, 4–11%) "over microscope and titanium-plate shots" [SCRIPT-Thing].
  - Keep the step back short: 5 sentences, same camp, ~16 s [SCRIPT-Thing].
  - Runtime cut to ~110–120 s: "Every extra second is another chance to drop under the 70% floor" [BRIEF-Thing §1].
  - Mid-action hook (scripts.md §4 formula 1) [BRIEF-Thing].
- **Result [measured]:** The Thing ended lowest on every retention metric: 60.49% average viewed (vs GoE 64.49%, JC 70.34%), first below 70% at 18.9 s, relative low 0.34 (latest.json). Shorter runtime did not lift average % viewed.
- **New process applied after these three (2026-12-12, user decision):** "one named test per Short" in BRIEF.md and the post-mortem, because "The Gods of Egypt vs John Carter comparison couldn't separate the hook from the segment, because both changed at once"; and a loop-ending test (scripts.md §9, "[not yet measured]") [Gemini study "What the user decided"; CHANNEL "New Short" steps 4 and 14]. Still undecided: the proposed Beat-2 edit ("one sentence, told through what the character does on screen at that moment; lore over unrelated footage moves to the Reveal beat") [Gemini study, Proposed edits 2].

### Inferences
- [inferred] The 12-08 GoE lessons came from first-6-hour averages and Studio's commentary before the curve landed; acting on them sent The Thing's fixes at the middle and the climax, where the data later showed no problem, while leaving 0:05–0:21 alone. The early-data method itself (6 h ≈ final shape on JC) is fine for totals but wasn't used to locate *where* the loss happened.
- [inferred] The JC backstory lesson was probably over-applied: The Thing avoided a mid-video backstory, but moved exposition (the creature's origin + rules) into the first 15 s instead, the most expensive seconds on our curves.
- [inferred] Because The Thing changed many things at once (title style, hold length, grade/grain, segment shape, runtime, studio tier, caption pipeline), its result can't be pinned on any one recommendation. The new one-test rule addresses exactly this.

### Gaps
- No Studio first-6 h panel for The Thing in the repo, so it can't be compared on "stayed to watch" with the 12-08 JC/GoE table.
- No record of why GoE and The Thing shipped titles other than the scored candidates (see Q4); no file documents the final title choice.

---

## Q4. How our scripts, hooks and titles differ from the Yandou playbook

### Takeaway
On paper all three scripts pass the playbook's checklist. Where they differ from Yandou is how Beat 2 is told in GoE and The Thing (lore over cutaway footage), the GoE hook that previews the climax (against scripts.md §3), and The Thing's shipped title, which breaks the title rules on format, length and punctuation and was not one of the five scored candidates. Runtime runs the opposite way to the Gemini study's advice: our longest Short did best.

### Cited Findings
- **Playbook Beat 2:** "State the power, curse, law, or contest in one plain sentence so the viewer knows the game", at 5–15% [scripts.md §3]. Self-checks: JC "Rule in one plain sentence inside the first 15% (5%)" [SCRIPT-JC]; GoE "Rule in one plain sentence inside the first 15% (6%)" [SCRIPT-GoE]; The Thing "The rule is stated plainly inside the first 15% (8–11%)" but in fact spans "Twist + rule… 5–14 s (4–11%)": not a man; frozen 100,000 years; copies any living thing cell by cell; but not metal (4 clauses over 3 sentences) [SCRIPT-Thing beat map].
- **Playbook hook rule:** "Never the segment's biggest payoff"; "62 of 65 [Yandou Shorts] don't preview their own peak" [scripts.md §3]. GoE sentence 2 ("his own uncle ripped both eyes out of his skull") pays off at 1:58 (84%) — "True of the script" [PM-GoE]. JC and The Thing comply (first strange moment; Juliette's turn is bigger than the helicopter) [SCRIPT-JC, SCRIPT-Thing].
- **Hook formulas:** JC "This man took his very first step…" ("This…" pointer); GoE "This god was seconds away from being crowned…" ("This…" pointer + flash-forward); The Thing "Mid-flight, this man's face suddenly split down the middle…" (mid-action extreme) [SCRIPT files; scripts.md §4]. All three held to ~100% at 8 s [measured].
- **Common mistake listed by the playbook:** "Starting with background ('In a world where...', 'Long ago...') instead of the peak moment. Backstory belongs in the Reveal beat." [scripts.md §15]. GoE's sentence 3 begins "In this world, gods stood taller than men…" [SCRIPT-GoE].
- **Yandou's own Gods of Egypt Short** opened on Horus's power ("He stands over twenty-six feet tall… a god who can turn into any creature he wants") rather than the eye theft, and covered ~32 film-minutes in 2:18 [scripts.md §3, §10; PM-GoE].
- **Reveal:** JC's reveal at 44% ran ~11 s ("It turned out his name was John Carter…" + Arizona cave + medallion) [SCRIPT-JC beat map; EDIT-JC 62.2–73.2 s]; the playbook now caps it at ~2 sentences (~6 s) [scripts.md §3].
- **Length and pace:** the playbook says 100–180 s, ~210 wpm, word target = seconds × 3.5 [scripts.md §1]. JC ~644 words / 177 s; GoE 521 words + 4 clips / 141 s; The Thing 424 words + 4 clips / 118 s; measured Fish TTS pace 237–246 wpm, faster than Yandou's ~210 [SCRIPT files; EDIT-Thing v1.1: 242.76 wpm]. The Gemini study's 30–55 s / 150–170 wpm advice was not adopted [Gemini study "Not adopted"].
- **Titles — playbook spec:** "5–8 words, 26–45 characters (hard cap 55; 46–55 only for two-beat splits)… Title Case. No `?`, `!`, `:`"; ship only candidates scoring ≥8/10 on the titles.md §10 rubric [scripts.md §11; CHANNEL step 12].
  - JC shipped "Earth Made Him Normal. Mars Made Him a God." = PROMO-JC candidate A (two-beat contrast, 9w/43c, 10/10) [PROMO-JC].
  - GoE shipped "Never Trust a God with a Gift" (7 words, Imperative archetype). Not in the scored list, whose top pick was "Never Accept Your Uncle's Gift" [SCRIPT-GoE working titles; PM-GoE header]. Close to spec.
  - The Thing shipped "One of them is not human: a shocking truth revealed": 10 words, 51 characters, a colon, sentence case, and a generic "shocking truth revealed" tail. None of PROMO-Thing's five scored candidates (A "Never Trust Anyone With Perfect Teeth" 10/10; B "Someone in This Camp Isn't Human" 9/10) was used [PROMO-Thing; PM-Thing header]. Its CTR (11.1%) rests on 72 impressions over 1 day [measured].
- **Captions / look / audio vs brand:** brand specifies small italic wipe captions with a glow, 1:1 square, music 12–14 dB under VO, −8 to −9 LUFS [brand]. The Thing measured −8.1 LUFS, music 12.5–15 dB under narration, but "peak 0.0 dBFS… needs a −1 dBTP limiter before export" [EDIT-Thing v1.1]. Gemini's cut review once found the live timeline's music "clipping louder than the VO" (finding #1, CRITICAL) [CUTREV-Thing]; the user kept Desert Signal Loop [EDIT-Thing v1.2]. Whether the final export fixed the peaks isn't recorded.
- **Copyright-driven departures in The Thing:** a 2.67 s unsplit hook hold (the 2-s ceiling softened for this project only), High-tier studio under normal Shorts rules, trailer inventory skipped [BRIEF-Thing §3; EDIT-Thing "The one long hold"].

### Inferences
- [inferred] Our scripts copy Yandou's beat percentages faithfully, but a "Beat 2 within 5–15%" checkbox can be met with lore (GoE, The Thing) or with on-screen action (JC). The checklist doesn't tell the two apart, and that's where the early loss differs.
- [inferred] The Thing's shipped title reads as generic clickbait and is the only one of the three that breaks the measured title spec. Its effect can't be measured yet (72 impressions), and titles matter little in the Shorts feed, where 96.8% of its views came from. It's a packaging-process slip worth fixing, not a proven retention cause.
- [inferred] Runtime doesn't explain our results: the longest Short (JC, 177 s) had the best average % viewed and the shortest (The Thing, 118 s) the worst, the opposite of the "shorter is safer" idea in BRIEF-Thing (n=3, confounded).

### Gaps
- No Yandou per-second retention data exists in our files (competitor curves aren't public), so "Yandou's 0:08–0:21" can't be compared numerically.
- titles.md (46 KB) was not read in full here; title rules are taken from scripts.md §11 and the PROMO files.
- No file says who chose the GoE and The Thing titles or why.

---

## Q5. Likely root causes, ranked by strength of evidence

### Takeaway
The best-supported cause is how sentences 2–4 (0:05–0:21) are told: lore or rule exposition over footage that cuts away from the hook's action. It's the only factor that lines up with the measured loss in all three Shorts and in the size order. Reach follows retention. Film choice, title, length, ending and music are weak or untested explanations.

### Cited Findings
Ranked list (each row cites its evidence):

1. **Beat 2 told as lore/rules over cutaway footage at 0:05–0:21 (strong, but the cause is still [observed]).**
   - Size order matches exactly: 8→15 s losses 7.8 / 18.7 / 29.3 pts for JC (action-told rule) / GoE (2 lore sentences) / The Thing (3 rule sentences) [measured, latest.json; content from PM-GoE, PM-Thing, Gemini study].
   - Relative retention lowest exactly there for GoE (0.48 at 15.5 s) and The Thing (0.34 at 14.2 s); JC's lowest point is elsewhere (0.58 at 74 s) [measured, latest.json].
   - The curve flattens the moment The Thing returns to a person acting ("Minutes before takeoff, a young scientist named Kate…" at 15 s) [measured, PM-Thing].
   - Footage under The Thing's window was ice block ("murky on a phone"), people peering, microscope, mountains, titanium plate [observed, EDIT-Thing].
   - Caveat: narration and footage change together; final exports not watched yet [PM-Thing; PM-GoE; Gemini study].
2. **Reach depends on early retention / feed testing; only JC broke out (moderate, inferred).** JC: one-day burst of 92,336 thumbnail impressions on 12-06, 257,683 Shorts-feed views and 31,979 browse views; GoE 5,584 and 771; The Thing 3,373 and 2 [measured, reach CSVs, latest.json]. Our earlier Shorts sat at 1.4K–2.4K views; "John Carter is the outlier" [PM-GoE]. That reach tracks the 0–30 s curve is [inferred]: our data hold only one breakout.
3. **The channel-wide early cliff since October (moderate).** All six older Shorts lost 15–34 pts between 8 and 15 s [measured, latest.json]. So the problem is structural to how we open Shorts, not unique to the two newest.
4. **Hook previews the climax (GoE only; weak).** The script did it [PM-GoE], but the curve shows no leak while viewers waited for the payoff, and the gap opened at 0:08–0:21 [measured, PM-GoE 12-12]. scripts.md now says the curve "can't show whether the spent climax made those early viewers leave".
5. **Segment breadth / one long scene (weak, largely refuted for the middle).** GoE's single coronation scene lost no faster than JC after 0:30 [measured, PM-GoE; scripts.md §10]. The Thing used several settings and still did worst [measured].
6. **Backstory/Reveal dips (real but small, JC only).** −7.1 pts over 1:03.7–1:14.3 [measured, PM-JC]; the fix is already in scripts.md §3.
7. **Packaging: title (weak, untested).** The Thing's off-spec title [PROMO-Thing vs PM-Thing]; GoE CTR 7.6% vs JC 11.8% on thumbnail impressions [measured]; Shorts-feed views don't depend on titles in the same way [inferred].
8. **Upload time (weak, now partly contradicted).** JC was published at 01:41 UTC, the only Short in 00:00–08:00 UTC at the time [PM-JC]; The Thing was then published at 07:30 UTC, in the same window, and didn't break out [measured, latest.json].
9. **Runtime (weak, points the other way).** 177 s → 70.3%, 141 s → 64.5%, 118 s → 60.5% average viewed [measured]; the Gemini study's 30–55 s advice was not adopted [Gemini study].
10. **Film choice (untestable with n=3).** GoE: Lionsgate, RT 14%, mythology, 10 years old, fits every Yandou film-selection trait [scripts.md §10]; The Thing: RT 34%, series, 15 years old [BRIEF-Thing §1]; JC: Disney Extreme tier [BRIEF-JC]. "Film familiarity… Not testable with our data" [PM-GoE].
11. **Audio/music, captions, grade (untested confounds).** The Thing reused JC's "Desert Signal Loop" [EDIT-Thing; EDIT-JC], so music doesn't separate JC from The Thing. The Thing alone had AE captions, a grain/sharpen grade and the 2.67 s hook hold [EDIT-Thing; brand]. No data isolate any of these.

### Inferences
- [inferred] The single highest-value next test is the undecided Beat-2 change: keep sentences 2–4 on the hook's own action (rule told through what the character does on screen, as JC did) and move lore to a later Reveal. Read it on the 8→15 s and 8→21 s loss against these three (7.8 / 18.7 / 29.3 pts and 11.4 / 25.5 / 33.4 pts from 8 s to 21 s, nearest-point reads of latest.json), holding title format, runtime band and music style constant.
- [inferred] A cheaper diagnostic before that: have Gemini watch 0:05–0:22 of the GoE and The Thing finals (already requested in both POSTMORTEMs) to rule the footage in or out.
- [inferred] Packaging hygiene (ship a scored title per titles.md §10; link the-thing in analytics) should be fixed regardless, so they don't confound the next test.

### Gaps
- Causation isn't established for any item; n=3 current-format Shorts with many simultaneous changes.
- No Studio swipe-away data for The Thing; no per-second data for Yandou; The Thing's numbers will still move (3 days of data).
- No record of whether The Thing's final export carried a −1 dBTP limiter, or of its final caption/look settings vs JC and GoE, beyond the plan files.
