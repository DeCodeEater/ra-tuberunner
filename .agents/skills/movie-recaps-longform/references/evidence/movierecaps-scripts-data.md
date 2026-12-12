# Long-Form Scripts: Method and Data (Movie Recaps, `@movierecapsofficial`)

Split from [../scripts.md](../scripts.md) on 2026-12-12 so each file fits one Antigravity read (800 lines / 45 KiB). Section numbers are kept.

## 1. Corpus, Methodology & Caveats

### Data Sources
- **Selection window:** Scanned the **150 most recent uploads** on `https://www.youtube.com/@movierecapsofficial/videos` (fetched 2026-12-03 via `yt-dlp`) and selected the **top 50 most-watched videos** from that recent pool.
- **Full timed-transcript corpus (`n = 50`, 0 skipped):** Every video exported with full text, upload date, view/like counts, duration, description, tags, chapters, and millisecond word-level caption timestamps (`json3`).
  - **Date window:** **2026-03-14** to **2026-11-26** (upload ranks `r006` to `r148` out of 150).
  - **Scale:** **16,529,719 total views** (209,490 to 1,171,327 views; median **267,839**; velocity 794 to 31,567 views/day, median **2,928/day**), **15.16 hours** of total runtime, **209,299 story words** (excluding outro CTAs), and **12,759 story sentences**.
  - **Exported plain-text corpus (gitignored):** [movierecapsofficial-recent-top-50.txt](../../../../../niches/movie-recaps/research/scripts/movierecapsofficial-recent-top-50.txt).
- **Visual-to-script cross-sync corpus (`n = 10`):** All 10 videos previously audited frame-by-frame in [visual-editing-audit.md](movierecaps-visual-audit.md) (`lCD7leAyMYo`, `SnAufo-cIao`, `lzp2qvAGVBc`, `b-Gt83Ve1S0`, `peGehvK_AaM`, `o4LGkWO0JtY`, `kFk3cAn06Jc`, `D3tG1bOAKag`, `ozGXHBgCL34`, `iASeZzV67JI`) fall inside our top 17 recent scripts, allowing direct cross-correlation between spoken WPM/sentence cadence and visual cut density.
- **Qualitative deep-read:** All **50 openings (first 3 sentences), closings (last 3 sentences), titles, and descriptions** were audited by eye; **6 representative full scripts** (`#01 Uncontained`, `#02 1381`, `#03 Project Hail Mary`, `#05 City of Blood`, `#11 Ted K`, and `#47` highest-velocity sci-fi portal hit at 31,567 views/day) were read across 0–90 s, midpoint, and finale windows.
- **Raw reproducible analysis files:** `C:\Users\idris\.gemini\antigravity\brain\5e1f39eb-c822-4c60-8fd7-281d7bf63327\scratch\` (`recent_150_catalog.json`, `top50_manifest.json`, `timed_corpus/*.json`, `subs/*.json3`, `movierecaps_script_forensics.json`, `all50_open_close_audit.txt`, `top50_summary_table.json`, `fetch_movierecaps_recent_top50.py`, `analyze_movierecaps_scripts.py`, `deep_forensics_part2.py`, `deep_forensics_part3.py`, `final_deep_checks.py`, `verify_all_numbers.py`).

### Methodological Controls & Confidence Labels
- **Confidence labels:** `[measured]` = exact counts/statistics computed from the 50 timed transcripts; `[observed]` = verified by reading openings, closings, descriptions, and multi-act excerpts directly; `[inferred]` = strategic or editorial synthesis.
- **Caption quality & calibration:** **49 of 50** tracks are YouTube `en-orig (auto)` `json3` captions (which include full modern punctuation, proper-noun capitalization, and per-word millisecond offsets); **1 of 50** (`#38 FEtvwVWaGgI`) carries `en (manual)` captions. Comparing `#38` (`17.0w` median / `18.1w` mean per sentence) against the 49 auto-punctuated scripts (`16.0w` median / `16.45w` mean) confirms that auto-punctuation splits slightly tighter by ~1 word/sentence. Word counts, WPM, tense ratios, and phrase rates are exact; inter-sentence pause checks are restricted strictly to the 49 word-timed `json3` files (`#38` lacks per-word offsets).
- **Controlling for upload age:** Because views accumulate over time, performance-lift checks split the 50 videos by both **raw views** and **views/day** (`views / days_since_upload`, reference date `2026-12-03`).

---

## Appendix A: Verified Reference Datasets `[measured]`

### A.1 Top 20 Most-Watched Recent Uploads (Out of 50 Analyzed from Last 150)

| # | Views | Vel. | Rank | Date | Dur. | Words | WPM | Mean Sent | Names | Format | Title |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | 1,171,327 | 16,498/d | `r044` | 2026-09-23 | 12m 52s | 2,959 | 232.9 | 15.7 | 12 | Film | Soldier Finds Kids Living Alone During a Zombie Apocalypse Unaware They Are Far More Dangerous |
| 02 | 953,221 | 15,374/d | `r038` | 2026-10-02 | 15m 31s | 3,586 | 233.6 | 15.9 | 20 | Film | In 1381, 1,000,000 Peasants Are Hunting the King After He Raises Taxes by 0.1% |
| 03 | 769,666 | 3,261/d | `r129` | 2026-04-11 | 18m 56s | 4,341 | 231.2 | 16.7 | 13 | Film | NASA Sent Him to Die in Space But He Finds Aliens and Decides to Live with Them |
| 04 | 588,387 | 16,811/d | `r021` | 2026-10-29 | 13m 53s | 3,260 | 237.5 | 16.9 | 13 | Film | Pilot Tries to Find Survivors After Flu Kills Most of Humanity But Discovers a Town of Cannibals |
| 05 | 576,657 | 10,297/d | `r034` | 2026-10-08 | 29m 03s | 6,690 | 231.5 | 16.0 | 21 | Series/Ext | In Future, The Rich Live Safely Under a Dome While Vampires Hunt the Poor for Sport |
| 06 | 460,204 | 3,048/d | `r084` | 2026-07-05 | 15m 01s | 3,450 | 232.4 | 15.9 | 12 | Film | Mysterious Blackout Causes Earth to Lose All Electricity, Forcing Humanity Back to the Stone Age |
| 07 | 459,880 | 2,527/d | `r101` | 2026-06-04 | 31m 34s | 7,394 | 235.4 | 15.9 | 24 | Series/Ext | Man Secretly Feeds Ancient Creatures With Old People in Exchange for Immortality |
| 08 | 417,366 | 5,420/d | `r047` | 2026-09-17 | 14m 27s | 3,329 | 233.1 | 15.7 | 16 | Film | Entire Neighborhood is Sent 200 Million Years in the Past and Ends Up Hunted by Dinosaurs |
| 09 | 385,948 | 1,532/d | `r139` | 2026-03-26 | 15m 16s | 3,563 | 235.8 | 15.8 | 7 | Film | She Secretly Kills the Rescuers So She Can Keep Her Boss as Her Pet on a Desert Island |
| 10 | 362,176 | 2,808/d | `r071` | 2026-07-27 | 30m 54s | 7,122 | 231.6 | 17.4 | 32 | Series/Ext | Anyone Who Walks Through This Town At Night Dies, Yet No One Can Leave |
| 11 | 346,562 | 5,874/d | `r036` | 2026-10-05 | 13m 43s | 3,011 | 222.1 | 16.6 | 16 | Film | Genius Student Spends 17 Years Sending Bombs Through Mail After CIA Experiments on Him |
| 12 | 338,755 | 5,212/d | `r040` | 2026-09-29 | 11m 11s | 2,614 | 237.1 | 14.8 | 7 | Film | 10 Years After The World Ends, The Last Humans Start Hunting And Eating Each Other |
| 13 | 332,595 | 2,393/d | `r076` | 2026-07-17 | 13m 59s | 3,247 | 234.9 | 16.7 | 8 | Film | Man Finds a Portal in His Basement to an Endless Maze Filled With Monsters |
| 14 | 330,203 | 7,026/d | `r028` | 2026-10-17 | 28m 13s | 6,663 | 237.5 | 16.8 | 31 | Series/Ext | Prehistoric Sea Creature Awakens After 10,000 Years and Starts Hunting Everyone in Town |
| 15 | 327,756 | 12,139/d | `r016` | 2026-11-06 | 15m 38s | 3,542 | 228.8 | 17.2 | 18 | Film | Millions of People Forced to Escape to Remote Islands After the Mainland is Overrun by Zombies |
| 16 | 308,526 | 2,410/d | `r070` | 2026-07-28 | 19m 39s | 4,482 | 230.1 | 17.6 | 17 | Film | The More These Zombies Kill, The Smarter They Become and All Share One Mind |
| 17 | 303,142 | 4,153/d | `r045` | 2026-09-21 | 14m 42s | 3,412 | 234.7 | 16.4 | 10 | Film | Cult Thinks the World is Ending So They Start Throwing Billionaires Into a Volcano as Sacrifices |
| 18 | 282,185 | 1,186/d | `r131` | 2026-04-09 | 28m 08s | 6,521 | 233.1 | 18.9 | 40 | Series/Ext | In This World, Humans Live Divided by a Giant Wall of Darkness Filled With Monsters |
| 19 | 282,079 | 2,766/d | `r059` | 2026-08-23 | 15m 02s | 3,536 | 237.8 | 17.7 | 14 | Film | They Destroy an Ancient Grave and Unknowingly Release a 1,000 Year-Old Vampire Trapped Underground |
| 20 | 278,810 | 2,081/d | `r074` | 2026-07-22 | 15m 01s | 3,501 | 235.8 | 16.7 | 20 | Film | In 1344 AD, Mysterious Girl Single-Handedly Wiped Out 99% of Humanity |

*(Remaining ranks `#21`–`#50` span 277,688 down to 209,490 views, including `#47 xUUUTqK42pM` at 31,567 views/day, `#40 PIxIb4bjHD4` at 20,862 views/day, `#49 DI44arkecVY` at 16,634 views/day [39m 03s, 8,795w], and `#38 FEtvwVWaGgI` [manual caption calibration video]. Full 50-video transcripts are stored in [movierecapsofficial-recent-top-50.txt](../../../../../niches/movie-recaps/research/scripts/movierecapsofficial-recent-top-50.txt).)*

### A.2 All 11 Extended / TV-Series Scripts (`>= 20m`, `0/11` Mention Episode Numbers)

| Rank | ID | Views | Dur. | Words | WPM | Names | Title |
|---|---|---|---|---|---|---|---|
| #05 | `b-Gt83Ve1S0` | 576,657 | 29m 03s | 6,690 | 231.5 | 21 | In Future, The Rich Live Safely Under a Dome While Vampires Hunt the Poor for Sport |
| #07 | `jkW3vIf7qKM` | 459,880 | 31m 34s | 7,394 | 235.4 | 24 | Man Secretly Feeds Ancient Creatures With Old People in Exchange for Immortality |
| #10 | `92XEtsJ7Dss` | 362,176 | 30m 54s | 7,122 | 231.6 | 32 | Anyone Who Walks Through This Town At Night Dies, Yet No One Can Leave |
| #14 | `D3tG1bOAKag` | 330,203 | 28m 13s | 6,663 | 237.5 | 31 | Prehistoric Sea Creature Awakens After 10,000 Years and Starts Hunting Everyone in Town |
| #18 | `5hGGvGez0cg` | 282,185 | 28m 08s | 6,521 | 233.1 | 40 | In This World, Humans Live Divided by a Giant Wall of Darkness Filled With Monsters |
| #22 | `f2YTaQmVHz8` | 275,700 | 32m 30s | 7,445 | 230.2 | 19 | The Rain Suddenly Turns Toxic and Kills 99% of Humanity Overnight |
| #26 | `UrKY3rps_Q4` | 267,768 | 22m 26s | 5,251 | 235.8 | 10 | Man Keeps Reliving the Same Day to Stop a God-Level AI From Wiping Out Humanity |
| #35 | `VJNUKdvhJow` | 238,185 | 38m 06s | 8,785 | 231.5 | 31 | Plane Crash Causes a Small Town to be Overrun by Violent Death Row Inmates |
| #43 | `ottfEp7NnO0` | 225,431 | 28m 43s | 6,587 | 230.7 | 33 | World Where a Deadly Virus Makes People Randomly Explode |
| #44 | `1EBLACQCbCQ` | 224,646 | 21m 19s | 4,738 | 224.0 | 28 | King Sails His Army to a Strange Island Only to End Up Hunted By Giant Soldiers |
| #49 | `DI44arkecVY` | 216,247 | 39m 03s | 8,795 | 226.1 | 34 | Astronaut Returns From Space Only to Discover She Landed on a Parallel Earth |

### A.3 Visual-to-Script Cross-Correlation (`n = 10` Overlapping Audited Videos)

| Rank | ID | Story WPM | `0–30 s` WPM | Mean Sent (w) | Spoken Sent Dur. | Coarse Scene CPM (`reference_metrics`) | Words / Coarse Cut | Coarse Cuts / Sent |
|---|---|---|---|---|---|---|---|---|
| #01 | `lCD7leAyMYo` | 232.9 | 208.0 | 15.7 | 4.03 s | 21.84 | 10.66 | 1.47 |
| #02 | `SnAufo-cIao` | 233.6 | 220.0 | 15.9 | 4.09 s | 22.94 | 10.18 | 1.57 |
| #04 | `lzp2qvAGVBc` | 237.5 | 232.0 | 16.9 | 4.27 s | 34.78 | 6.83 | 2.47 |
| #05 | `b-Gt83Ve1S0` | 231.5 | 220.0 | 16.0 | 4.15 s | 31.11 | 7.44 | 2.15 |
| #08 | `peGehvK_AaM` | 233.1 | 236.0 | 15.7 | 4.04 s | 19.80 | 11.77 | 1.33 |
| #11 | `o4LGkWO0JtY` | 222.1 | 230.0 | 16.6 | 4.48 s | 26.38 | 8.42 | 1.97 |
| #12 | `kFk3cAn06Jc` | 237.1 | 230.0 | 14.9 | 3.76 s | 30.13 | 7.87 | 1.89 |
| #14 | `D3tG1bOAKag` | 237.5 | 224.0 | 16.8 | 4.23 s | 29.52 | 8.05 | 2.08 |
| #15 | `ozGXHBgCL34` | 228.8 | 222.0 | 17.2 | 4.52 s | 31.91 | 7.17 | 2.40 |
| #17 | `iASeZzV67JI` | 234.7 | 222.0 | 16.4 | 4.20 s | 24.76 | 9.48 | 1.73 |
| **Median** | **n = 10** | **233.3** | **223.0** | **16.2** | **4.18 s** | **27.95** *(native-FPS: 36.84)* | **8.23** *(native: 6.33)* | **1.93** *(native: ~2.7)* |

### A.4 Master Phrase Bank (Verified High-Frequency Movie Recaps Building Blocks)
- **Temporal & scene pivots:** `Suddenly` (6.8/script), `Finally` (5.7), `At that moment` (5.5), `Soon` (5.4), `Meanwhile` (3.9), `Afterward` (3.7), `Eventually` (1.9), `Moments later` (1.9), `That night` (1.4), `The next day` (1.2), `The next morning` (1.1), `Sometime later` (1.1), `In the present` (1.1), `In the evening` (0.8), `In the morning` (0.8), `In the meantime` (0.6), `A flashback shows` / `Another flashback` (0.6).
- **Spatial pivots:** `Inside` (3.7/script), `Outside` (3.5), `Nearby` (1.2), `At home` (0.8), `Back at [Place]`, `In the [room/forest/basement]`.
- **Goal & causal engines:** `tries to` (9.5/script), `manages to` (2.9), `decides to` (2.5), `refuses to` (1.7), `it turns out` (1.0), `no choice but to` (0.7), `promises to` (0.7), `", but "` (33.6), `", so "` (23.4), `", which "` (6.9), `", revealing/causing/forcing..."` (6.8), `", only to "` (2.7).
- **Indirect dialogue verbs:** `tells` (11.1/script), `says` (7.5), `asks` (7.1), `explains` (4.9), `reveals` (2.7), `refuses` (2.2), `points out` (2.0), `agrees` (1.7), `admits` (1.5), `announces` (1.3), `reminds` (1.2), `promises` (1.2), `wonders` (1.2), `swears` (1.0), `mentions` (1.0), `informs` (0.8), `apologizes` (0.8), `insists` (0.8), `convinces` (0.8), `threatens` (0.7).
- **Monetization-safe euphemisms:** `self-delete / self-deleted / self-deleting` (suicide), `meet his/her end` (self-sacrifice), `getting naughty / sleep together` (sex), `abused / take advantage of` (non-consensual assault), `illegal substances` (street drugs).
