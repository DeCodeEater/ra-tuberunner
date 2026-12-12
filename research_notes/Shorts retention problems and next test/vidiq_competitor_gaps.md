# vidIQ competitor gaps: movie-recap Shorts vs Ra Movie Recaps (data as of 2026-12-12)

Run by Claude (subagent), 2026-12-12. Read-only. vidIQ data was pulled at about 05:56 UTC.

**Credits:** the balance was 62 at the start (2 renewable + 60 add-on, renews 2026-12-22). This run spent **35**: `vidiq_channel_search` 5, `vidiq_similar_channels` 5, `vidiq_outliers` 5, `vidiq_channel_videos` ×3 15, `vidiq_trending_videos` 5. Other agents running at the same time used the rest of the shared pool (the `vidiq_credit_usage_list` log shows a channel audit and analytics calls at 05:55–05:56). The balance reached **2**, so two planned calls were refused uncharged: `vidiq_channel_videos` on Ethan Movies and `vidiq_keyword_research` on "stargate movie". **No keyword research ran,** so this note has no search-volume numbers.

**Not used:** `vidiq_title_thumbnail_wins`. Its description says it covers long-form only, not Shorts.

**Local research read first** (not repeated here):
- `niches/movie-recaps/research/2026-12-08-yandou-film-selection/` (README, SHORTLIST, films.csv, shorts.csv)
- `2026-12-12-gemini-shorts-retention/README.md`
- `competitor-film-picks/README.md`
- `.agents/skills/movie-recaps-shorts/SKILL.md` and `references/scripts.md` §10
- `niches/movie-recaps/channels/ra-movie-recaps/analytics/OVERVIEW.md`

**Source keys used below:**
- **[vidIQ channel_videos Yandou]** = `vidiq_channel_videos` on UC-A7mIsly1-_MECSQR0LdXA, 50 most recent Shorts.
- **[vidIQ outliers]** = `vidiq_outliers`, Shorts, keyword "movie recap story explained fantasy sci-fi film", last 3 months, top 50 by breakout score.
- Every video is linked as https://www.youtube.com/shorts/ID.

---

## Q1. Who are the top movie-recap Shorts competitors now, and what are their median vs outlier view counts?

### Takeaway
Yandou is still the strongest lane match. His last 48 settled Shorts have a median of about 382K views, 29% passed 1M, and the top Short has 6.76M. vidIQ lists about 20 English faceless recap-Shorts channels averaging 150K–1M views per video. The fastest growers (Beacon Movies, Ethan Movies, JimmyCinePro) have moved into feel-good, underdog and comedy lanes, not fantasy spectacle. Every channel is driven by outliers: the median is a small fraction of the mean.

### Cited findings

**Yandou (烟斗侃故事, @yandou-stories)** [vidIQ channel_search, channel_videos Yandou]
- Channel: 76.0K subscribers, 100.5M lifetime views, 147 videos.
- Growth: +16.7% subscribers and +19.9% views in 30 days.
- Pace: 11 Shorts in the last 30 days and 4 in the last 7. Average Short length 137 s over 30 days, 145 s over 7 days.
- His last 50 Shorts (2026-09-19 to 2026-12-10):
  - Median views 304,716 (382,338 without the 2 newest).
  - Mean 1.14M.
  - 29% have 1M or more; 21% have under 100K.
  - Durations 90–180 s, median 137 s.
- Top recent Shorts. Films come from `metadata/yandou-stories/descriptions.txt`.

  | Video | Film | Views |
  |---|---|---:|
  | "Don't Touch the Cursed Treasure" ([Rb0eNLLTfHk](https://www.youtube.com/shorts/Rb0eNLLTfHk)) | Narnia: Voyage of the Dawn Treader | 6.76M |
  | "300 Men vs. 300,000" ([kkCv2sgPk60](https://www.youtube.com/shorts/kkCv2sgPk60)) | 300 | 5.44M |
  | "They Messed With the Wrong Robot" ([QZp6hNHhMUs](https://www.youtube.com/shorts/QZp6hNHhMUs)) | Enthiran | 4.95M |
  | "For an Elf, 20 Years Is Nothing…" ([lXpsm9pUdS0](https://www.youtube.com/shorts/lXpsm9pUdS0)) | Rings of Power S1 | 4.71M |
  | "Cops Picked a Fight With the Wrong Guy" ([KE-3xzuSm0U](https://www.youtube.com/shorts/KE-3xzuSm0U)) | Ghost Rider | 4.27M |
  | "One Kid vs. the Entire Pantheon" ([0zAOZx1LrvI](https://www.youtube.com/shorts/0zAOZx1LrvI)) | Percy Jackson S1 | 3.92M |
  | "The Sword Chose Him. The World Wants Him Dead." ([PdLdxgfCR6s](https://www.youtube.com/shorts/PdLdxgfCR6s)) | King Arthur: Legend of the Sword | 3.31M, breakout 29.9× |

**Other channels from `vidiq_similar_channels` (channelId = Yandou)** [vidIQ similar_channels]

| Channel | Subscribers | Avg views per video | 30-day change |
|---|---:|---:|---|
| LunaSea Recaps | 84.9K | 1.05M | subs +21% |
| SenioMUMO | 114K | 748K | |
| WickeD FoulS | 75.8K | 560K | |
| Film Explorer | 133K | 522K | |
| Cmm6789 | 73.9K | 505K | |
| levanluoomovie | 99.7K | 496K | |
| Movie Analyst | 88.8K | 317K | |
| Beacon Movies | 24.6K | 302K | subs +122%, views +212% |
| Ethan Movies | 22.4K | 291K | subs +152%, views +186% |
| Sarena Recap | 68.8K | 228K | |
| Joke Flicks | 50.5K | 231K | |
| MIX KING BY PAWAN | 104K | 203K | |
| Zhen Yao | 9.7K | 200K | subs +52% |
| YANfilm | 23.6K | 161K | fantasy sub-niche |
| FLICKSFYP | 140K | 159K | subs +0.7%, stalling |
| Moviez Hub | 121K | 160K | subs −0.8% |
| JimmyCinePro | 9.8K | 146K | subs +139% |

All are US/English Shorts-first channels, most of them faceless.

**LunaSea Recaps (84.9K)** [vidIQ channel_videos, 50 recent Shorts]
- Median 82,050 views (the 47 that are 3+ days old).
- 6 of 47 have 1M or more. Two mega-outliers: "He defeated the karate champion after practicing Chinese kung fu for just seven days" at 28.27M (134× breakout) and "Superman does his best to play the role of an ordinary person" at 15.78M (308×).
- Lane: comedy, kung fu, feel-good and TV-episode recaps. Titles are plain sentences with emoji plus #movie #fyp.

**Beacon Movies (24.6K)** [vidIQ channel_videos, 50 recent Shorts]
- Median 409,012 views; 16 of 47 have 1M or more.
- Top Short: "His homemade tiles won an order his tiny workshop could never fill!" at 12.39M (140×).
- Lane: nearly all underdog, kindness and craft "motivation" stories, apparently from Chinese films and dramas. Every title is one premise-plus-payoff sentence plus "#motivation #movie #viral".
- Pace: 50 Shorts in 66 days, often two a day.

### Inferences
- Yandou's median (about 380K) at 76K subscribers is the benchmark for our lane. Ra's three public current-format Shorts sit at 305K (John Carter), 7.0K (Gods of Egypt) and 8.3K (The Thing). Source: `analytics/OVERVIEW.md`, live views 2026-12-12.
- The breakout channels this quarter aren't in fantasy spectacle. They're in feel-good/underdog (Beacon) and comedy/kung fu (LunaSea). Fantasy myth is crowded: on top of Yandou, YANfilm and edit channels post the same IP.
- Cadence gap:
  - Yandou: ~4.3 Shorts a week (50 in 82 days; daily in late Sept to mid Oct, about every 2 days since).
  - LunaSea: ~3.6 a week (50 in 96 days).
  - Beacon: ~5.3 a week.
  - Ra: 3 public current-format Shorts so far (Dec 6, 7, 9).

### Gaps
- No per-channel numbers for Ethan Movies, Film Explorer or SenioMUMO: credits ran out.
- vidIQ breakout scores are its own channel-baseline measure. They aren't the same as the local study's "rel_views" (÷ 10 nearest uploads), so don't compare the two directly.

---

## Q2. What do the outlier Shorts share (film genre and age, hook type, length, title formula, first frame)?

### Takeaway
Outliers in this niche are mostly 2:00–3:00 long, and they sell one impossible premise or rule in the title, often as a long plain sentence. Yandou's hits are older, critically panned fantasy, myth or superhero films and series, under short taglines. The local study already showed panned films beat acclaimed ones for Yandou; this quarter's data fits that.

### Cited findings

**Length** [vidIQ outliers]
- Of the 50 outlier Shorts, 27 are 2:00 or longer and 13 are 1:00 or shorter.
- The biggest ones in our lane:
  - "A Man Wakes Up in a World Where Gender Roles Are Reversed": 2:44, 4.8M, 115× ([drasKDmdLYQ](https://www.youtube.com/shorts/drasKDmdLYQ))
  - "The Rich Live Above the Poor… But Gravity Pulls Them in Opposite Directions | Upside Down (2012)": 2:05, 1.1M, 3.7× ([AuooiPhAJto](https://www.youtube.com/shorts/AuooiPhAJto))
  - "In this world, if you're running — you're poor.": 2:59, 611K, 24× ([q4pXkfFwjr4](https://www.youtube.com/shorts/q4pXkfFwjr4))
  - "Humanity's Worst Nightmare Rises From the Sea…": 2:59, 514K, 58× ([5kw5RDN6aFs](https://www.youtube.com/shorts/5kw5RDN6aFs))
  - "What Happens When He Becomes Invisible?": 2:13, 1.7M, 3.6× ([WIjSAFCQH-0](https://www.youtube.com/shorts/WIjSAFCQH-0))
  - "His Blood Turned Into Water": 0:59, 2.1M, 24× ([BbZ-D5G8crA](https://www.youtube.com/shorts/BbZ-D5G8crA))
- **Yandou's length vs views** (last 48 Shorts) [vidIQ channel_videos Yandou; Claude's calculation]:

  | Length | Shorts | Median views |
  |---|---:|---:|
  | under 120 s | 13 | 163K |
  | 120–149 s | 22 | 190K |
  | 150–180 s | 13 | 1.64M |

**Title formula** [vidIQ outliers]
- The commonest outlier title states the world's rule or the impossible event as a sentence ("In this world, if you're running — you're poor"; "A Mysterious Barrier Started Pulling Everything Made of Metal", 506K, [GGgooHUjyTU](https://www.youtube.com/shorts/GGgooHUjyTU); "Every time he sleeps, he wakes up with a completely different face!", 150K, 3.1×).
- Many add emoji or #movie #shorts.
- Yandou dropped hashtags from his titles from 2026-10-21. Every Short before that carried "#movie #film #movieclips … #shorts #4k". His later titles are clean 4–10-word taglines in the archetypes the local titles study names: "Wrong X" ("They Just Woke the WRONG Dragon", 466K in 6 days), "vs." ("One Man vs. Wolverine & Sabretooth", 779K) and prohibition ("Don't Touch the Cursed Treasure", 6.76M). [vidIQ channel_videos Yandou]

**Film traits of Yandou's recent hits** [vidIQ channel_videos Yandou + `metadata/yandou-stories/descriptions.txt` + `2026-12-08-yandou-film-selection/shorts.csv`]
- Narnia 3 (2010), 300 (2006), Ghost Rider (2007, RT 28%), King Arthur (2017, RT 31%), Enthiran (2010), Gods of Egypt (2016, RT 14%; 7.25× his neighbours on 2026-12-02), 2012 (2009; "He Thought It Was Over, Then the Ground Split Open", 1.64M, 3.75×).
- Plus fantasy TV he has returned to: Percy Jackson S1 (three Shorts, 2.28M–3.92M) and Rings of Power S1.
- All of it is older, mixed-to-panned spectacle, or mythology. That fits the local rule-level finding (RT 70%+ films: median 0.32×; under 40%: 1.49×).

**Edit channels** [vidIQ trending_videos, Shorts, since 2026-11-12, sorted by recent VPH; vidIQ outliers]
- Unnarrated "#edit" Shorts on the same films sit in the same feed:
  - "Even gods bleed. | 300(2006) #movie #edit": 912K, 8,047 VPH ([u_GzYbrss3c](https://www.youtube.com/shorts/u_GzYbrss3c))
  - "Gods of Egypt #edit #movie #film": 77.5K, 2.5× ([LbWDnIna9FI](https://www.youtube.com/shorts/LbWDnIna9FI))

**First frame and thumbnail**
- Not measured this run. No thumbnails were opened, by text-only policy and to save credits. Local evidence: Yandou uses a raw in-video frame, a shocked close-up or glowing spectacle shot (`references/thumbnails.md`, 10 audited Shorts).

### Inferences
- **Length isn't our gap.** Ra's Shorts (John Carter 2:57, Gods of Egypt 2:21, The Thing 1:58) already sit in the 2:00–3:00 band where most outliers are. Yandou's 150–180 s Shorts have the highest median, but that is confounded: his big set-piece films get the longer cuts [observed, n=13].
- **"The world's rule in the title" is the shared hook in this quarter's outliers.** It matches our Beat 2 "rule" idea, but these titles put the rule in the title or the first line, as one concrete image ("gravity pulls them in opposite directions"), not as lore. That fits the retention finding that The Thing's three-sentence rule lost the most viewers at 0:08–0:15.
- **Copyright:** "#edit" channels and some recap accounts (LunaSea's comedy scenes, for example) probably rely on long uninterrupted film clips with the original audio. Ra can't copy that, because of the 2-second rule. [observed from title and format; clip lengths not measured]

### Gaps
- No thumbnail or first-frame analysis. A Gemini contact-sheet pass on the top 10 outliers would answer it.
- Several outlier films aren't identified: "His Blood Turned Into Water", "A Mysterious Barrier…", "What Happens When He Becomes Invisible?", "A Man Wakes Up in a World Where Gender Roles Are Reversed".
- Outlier breakout scores from channels with 1–2K subscribers (932×, 630×) are tiny-baseline artifacts. Treat them as noise.

---

## Q3. Which films or topics are trending, or in high demand with few recent recap Shorts (gaps)?

### Takeaway
No search-volume data: keyword research was blocked by credits. Feed evidence does show which films are saturated right now, and Gods of Egypt is one of them. That is the most actionable finding: **Yandou posted a 1.7M-view Gods of Egypt Short covering the same eye-ripping scene 5 days before ours, and ours drew 7K.** The open space is older, lukewarm-reviewed, daylight sci-fi and fantasy with a one-line physical rule, which competitors haven't touched recently.

### Cited findings

**Gods of Egypt was saturated when we posted** [vidIQ channel_videos Yandou; vidIQ outliers; `analytics/OVERVIEW.md`]
- Yandou's "The God Who Got His Eye Stolen" ([LhL9IULiNIU](https://www.youtube.com/shorts/LhL9IULiNIU), Gods of Egypt) went up 2026-12-02: 1.78M views, breakout 2.98, 7.25× his neighbours in the local study.
- His earlier Gods of Egypt Short (2026-10-28, 825K) also predates ours.
- An edit channel posted a Gods of Egypt edit 2026-12-05 (77.5K).
- Ra's Gods of Egypt Short, "Never Trust a God with a Gift" (2026-12-07): 7,005 live views. Its narration opens on the same eye-ripping beat.
- The Thing Short (2026-12-09): 8,302 views.
- John Carter (2026-12-06): 305K. Our tracked competitors posted no John Carter Short in this window [observed: absent from the 50 Yandou Shorts and from the outlier and trending samples].

**What's trending in Shorts right now (since 2026-11-12, by recent VPH)** [vidIQ trending_videos]
- Percy Jackson: "Percy refuses to sacrifice Bessie…" 58K at 3,593 VPH from a 138-subscriber channel; "Gods defying #pjo" 69K at 6,093 VPH. Disney: Extreme tier under G0.2.
- 300 edit: 912K. Warner: High, older catalog.
- "The evil fairy became the princess's true protector" (Maleficent, Disney): Giant Cat Recape, 1.89M subscribers, 412K at 15,198 VPH.
- Planet of the Apes recap (Disney/Fox): 66.6K.
- Godzilla edits: 254K.
- Children of Blood and Bone: 7.6K, a book-adaptation topic.

**Lane-fit outliers from the last 3 months** [vidIQ outliers]
- Upside Down (2012), on LAST SCENARIO: 1.1M, 3.7×. Local data: RT 28%, Metacritic 45, tier High via Warner. Yandou's own Upside Down Short in April 2026 drew 5.1K (0.18×), in his small-channel months. Source: `films.csv`, `shorts.csv`.
- Downsizing (2017, Paramount): 585K, 55×.
- Evolution (2001): 202K, 3.9×.
- Nope (2022, Universal): 401K, 3×.
- In Time (2011, Fox/Disney) "Part 4": 24.9K, 7.3×.
- Meander (2020): 61K, 8.4×. Mostly dark: skip.
- Slither (2006): 29.7K, 8.3×. Mostly dark: skip.

### Inferences
- **Coverage timing may matter more than the film itself.** The same film and the same scene were posted 5 days apart, and Yandou got 1.7M while we got 7K. Our Gods of Egypt pick followed the study (RT 14%, myth, Moderate tier), but Yandou was cashing in on it that same week. [observed, n=1; the hook, our channel size and audience overlap also differ]
- **New check for the film shortlist:** before committing to a film, search its title in YouTube Shorts and Yandou's last 30 days. Drop or delay it if a big channel posted the same stretch in the last 2–4 weeks.
- **Gap zone:** older (10+ years), panned or mixed, daylight, high-concept sci-fi or fantasy with a single visual rule (gravity, time, a curse, a prophecy) that competitors haven't posted in the last 3 months. The current trending heat (Percy Jackson, Maleficent, Apes) is all Disney, which Gate 0 rules out.

### Gaps
- **No `vidiq_keyword_research` data,** so search volume and competition per film are unknown. Retry once credits renew (2026-12-22), on Stargate, Knowing, Divergent, The Last Witch Hunter, Upside Down and Moonfall.
- The local study found fame (Wikipedia views, TMDB votes, box office) didn't predict Yandou's results, so raw search demand may matter less than saturation.

---

## Q4. What do competitors do differently from us in hook and runtime?

### Takeaway
Runtime matches. Ra's 1:58–2:57 is inside Yandou's 1:30–3:00. The differences are in film timing (we followed him onto Gods of Egypt the same week), cadence (he posts ~4×/week), and where the rule lands. Outlier titles and Yandou's taglines put one concrete impossible image up front. Our two weak Shorts spent 0:08–0:15 on lore or rule explanation.

### Cited findings
- **Runtime:**
  - Yandou: 7-day average 145 s, 30-day 137 s [vidIQ channel_search]; range 90–180 s [vidIQ channel_videos Yandou].
  - Ra: John Carter 2:57, Gods of Egypt 2:21, The Thing 1:58 (`2026-12-12-gemini-shorts-retention/README.md`).
- **Retention dip:** our 15-s retention was John Carter 92%, Gods of Egypt 83%, The Thing 72%. Gods of Egypt spent 0:08–0:15 on world lore; The Thing spent it on three sentences of creature rules (same README, from the 2026-12-12 analytics pull).
- **Titles:**
  - Ra: "Never Trust a God with a Gift" (prohibition archetype); "One of them is not human: a shocking truth revealed" (lowercase, two clauses, closer to clickbait).
  - Yandou's December titles are 4–8-word taglines with one twist word ("WRONG Dragon", "Doesn't Take Cash", "Got His Eye Stolen") [vidIQ channel_videos Yandou].
- **Cadence:** Yandou 4 Shorts in 7 days, 11 in 30 [vidIQ channel_search]; Beacon about 2 a day on peak days [vidIQ channel_videos].

### Inferences
- The Thing's title breaks the titles.md format (5–8-word tagline, no "shocking truth revealed" filler). That may have cost CTR, but its 11.1% CTR on 72 impressions is too small a sample to say.
- If the next Short tests one variable (CHANNEL.md, one test per Short), the strongest candidate this data supports is the **rule as one concrete image in the first 3 s, with no lore at 0:08–0:15**. The **film-saturation check** is a selection step, not a test variable.

### Gaps
- No competitor retention data: vidIQ can't see other channels' retention.
- The hook wording of competitor outliers wasn't checked, because no transcripts were pulled (credits). Titles stand in for hooks here.

---

## Shortlist: candidate films and angles for the next Short

Ranked using local Gate 0 tiers and RT scores (`2026-12-08-yandou-film-selection/SHORTLIST.md`, `films.csv`) plus this run's saturation evidence. None of them showed up in the 50 Yandou Shorts, the 50 outliers or the 11 trending results pulled today. That only shows they aren't saturated in these samples, not that demand is proven. Confirm the distributor by hand (Gate 0) and check the luma before choosing.

| # | Film / angle | Evidence | Cautions |
|---|---|---|---|
| 1 | **Knowing (2009)**: "a list of numbers predicts every disaster, and three dates are left" | SHORTLIST: Summit (Moderate), RT 35%, 18 years old, score +3. Matches the outlier formula "a rule as one sentence" [vidIQ outliers] | Plane-crash and subway set pieces are daylight; parts of the ending are night. No vidIQ demand data |
| 2 | **Stargate (1994)**: "the pyramids were landing pads, and Ra still rules the other side" | SHORTLIST: Moderate (confirm the StudioCanal/MGM tier), RT 53%, mythology, 32 years old, score +4. Fits the brand (Ra is the villain). Mythology lead: median 3.2× in Yandou's age window | Keyword call blocked. Desert daylight is mostly fine |
| 3 | **Upside Down (2012)**: "two worlds, opposite gravity, and touching the other side burns" | [vidIQ outliers] LAST SCENARIO 1.1M at 3.7× within the last 2 months. Local: RT 28%, MC 45 | Tier High via Warner, older catalog: strictest settings. Yandou's April Short drew 0.18× (small-channel era). One competitor just used it, so it's partly saturated |
| 4 | **Divergent (2014)**: "a test sorts you for life, and her result means death" | SHORTLIST: Lionsgate (Moderate), RT 41%, film series, score +4 | YA; mostly daylight. Not in any competitor sample |
| 5 | **The Last Witch Hunter (2015)**: "cursed with immortality by the Witch Queen" | SHORTLIST: Lionsgate (Moderate), RT 18%, curse rule, score +3 | Many night interiors: check the luma first |
| 6 | **Moonfall (2022)**: "the Moon is hollow, and it's falling" | SHORTLIST: Moderate, RT 35%, score +2; disaster spectacle. Yandou's 2012 Short drew 1.64M and his 3.75× breakout [vidIQ channel_videos Yandou] | Only 4 years old; the study's age lead favours older films |
| 7 | **Power Rangers (2017)** | Yandou 1.58M, 23.8× (2026-07-11) [shorts.csv]; Lionsgate (Moderate) | Hasbro owns the brand now: check. Yandou covered it 5 months ago |
| 8 | **Evolution (2001)**, a daylight sci-fi comedy | [vidIQ outliers] Immerse movie 202K at 3.9× (2026-12-07) | Columbia/DreamWorks, High, older catalog. Just covered by one channel |

**Not recommended now:**
- A second Gods of Egypt Short: Yandou posted it 2026-12-02 at 1.78M, and there was an edit 2026-12-05.
- Percy Jackson, Maleficent, Planet of the Apes and In Time: Disney or Fox, Extreme tier.
- Meander and Slither: mostly dark.
- Narnia 3, 300 and Ghost Rider: Yandou's hits are recent and the edits are trending.
