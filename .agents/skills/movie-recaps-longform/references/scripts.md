# Long-Form Script System Research & Skill Blueprint: Movie Recaps (`@movierecapsofficial`)

> Part of the `movie-recaps-longform` playbook. Precedence: copyright rules > the channel's brand file (Ra: `brand/long-form.md`) > this file.

> **How to read this file:** Gemini wrote it (2026-12-03) as a blueprint for a separate `ra-longform-scriptwriter` skill. This file now *is* that content, as the scripts reference of the `movie-recaps-longform` playbook. Wherever it says `ra-longform-scriptwriter`, read "this playbook's scripts reference". Its Ra-specific override columns follow the niche copyright rules (Gate 1), so they apply to any channel in the niche; voice details still come from the channel's brand file.

> **Ra update (user decision, 2026-12-03): no Spotter beats.** Ra now writes long-form in Movie Recaps' own voice, and The Spotter persona is retired. Wherever this file asks for Spotter beats, `[SPOTTER]` cues or `COMMENTARY_VOICE.md`, skip them. Meet Gate 1 with the calm analytical commentary beats only (about one per 60 s), and score rubric item 10 without the Spotter count. See Ra's [brand/long-form.md](../../../../niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md) §1.

**Competitor Analyzed:** Movie Recaps (https://www.youtube.com/@movierecapsofficial/videos)
**Target Channel:** Ra Movie Recaps ([CHANNEL.md](../../../../niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md))
**Audience:** Claude Code agents creating a dedicated long-form scriptwriter skill (`.agents/skills/ra-longform-scriptwriter/SKILL.md`) for Ra Movie Recaps, harmonized with [COPYRIGHT_SAFETY.md](../../../../niches/movie-recaps/COPYRIGHT_SAFETY.md), [brand/long-form.md](../../../../niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md), [COMMENTARY_VOICE.md](../../../../niches/movie-recaps/channels/ra-movie-recaps/projects/long/edge-of-tomorrow/COMMENTARY_VOICE.md), [movie-recaps-longform titles reference](titles.md), and [movie-recaps-longform](../SKILL.md).
**Scope:** Complete reverse-engineering of Movie Recaps' recent long-form script system (runtime/word budgets, WPM and pause cadence, visual-edit coupling, opening/hook architecture, act compression, flashback and TV-season rules, sentence syntax, transition engines, indirect dialogue compression, character-introduction economy, monetization-safe euphemisms, ending/CTA sync, description format, and the mandatory Gate 1 commentary overrides required for Ra Movie Recaps).

---

## 1. Corpus, Methodology & Caveats

### Data Sources
- **Selection window:** Scanned the **150 most recent uploads** on `https://www.youtube.com/@movierecapsofficial/videos` (fetched 2026-12-03 via `yt-dlp`) and selected the **top 50 most-watched videos** from that recent pool.
- **Full timed-transcript corpus (`n = 50`, 0 skipped):** Every video exported with full text, upload date, view/like counts, duration, description, tags, chapters, and millisecond word-level caption timestamps (`json3`).
  - **Date window:** **2026-03-14** to **2026-11-26** (upload ranks `r006` to `r148` out of 150).
  - **Scale:** **16,529,719 total views** (209,490 to 1,171,327 views; median **267,839**; velocity 794 to 31,567 views/day, median **2,928/day**), **15.16 hours** of total runtime, **209,299 story words** (excluding outro CTAs), and **12,759 story sentences**.
  - **Exported plain-text corpus (gitignored):** [movierecapsofficial-recent-top-50.txt](../../../../niches/movie-recaps/research/scripts/movierecapsofficial-recent-top-50.txt).
- **Visual-to-script cross-sync corpus (`n = 10`):** All 10 videos previously audited frame-by-frame in [visual-editing-audit.md](evidence/movierecaps-visual-audit.md) (`lCD7leAyMYo`, `SnAufo-cIao`, `lzp2qvAGVBc`, `b-Gt83Ve1S0`, `peGehvK_AaM`, `o4LGkWO0JtY`, `kFk3cAn06Jc`, `D3tG1bOAKag`, `ozGXHBgCL34`, `iASeZzV67JI`) fall inside our top 17 recent scripts, allowing direct cross-correlation between spoken WPM/sentence cadence and visual cut density.
- **Qualitative deep-read:** All **50 openings (first 3 sentences), closings (last 3 sentences), titles, and descriptions** were audited by eye; **6 representative full scripts** (`#01 Uncontained`, `#02 1381`, `#03 Project Hail Mary`, `#05 City of Blood`, `#11 Ted K`, and `#47` highest-velocity sci-fi portal hit at 31,567 views/day) were read across 0–90 s, midpoint, and finale windows.
- **Raw reproducible analysis files:** `C:\Users\idris\.gemini\antigravity\brain\5e1f39eb-c822-4c60-8fd7-281d7bf63327\scratch\` (`recent_150_catalog.json`, `top50_manifest.json`, `timed_corpus/*.json`, `subs/*.json3`, `movierecaps_script_forensics.json`, `all50_open_close_audit.txt`, `top50_summary_table.json`, `fetch_movierecaps_recent_top50.py`, `analyze_movierecaps_scripts.py`, `deep_forensics_part2.py`, `deep_forensics_part3.py`, `final_deep_checks.py`, `verify_all_numbers.py`).

### Methodological Controls & Confidence Labels
- **Confidence labels:** `[measured]` = exact counts/statistics computed from the 50 timed transcripts; `[observed]` = verified by reading openings, closings, descriptions, and multi-act excerpts directly; `[inferred]` = strategic or editorial synthesis.
- **Caption quality & calibration:** **49 of 50** tracks are YouTube `en-orig (auto)` `json3` captions (which include full modern punctuation, proper-noun capitalization, and per-word millisecond offsets); **1 of 50** (`#38 FEtvwVWaGgI`) carries `en (manual)` captions. Comparing `#38` (`17.0w` median / `18.1w` mean per sentence) against the 49 auto-punctuated scripts (`16.0w` median / `16.45w` mean) confirms that auto-punctuation splits slightly tighter by ~1 word/sentence. Word counts, WPM, tense ratios, and phrase rates are exact; inter-sentence pause checks are restricted strictly to the 49 word-timed `json3` files (`#38` lacks per-word offsets).
- **Controlling for upload age:** Because views accumulate over time, performance-lift checks split the 50 videos by both **raw views** and **views/day** (`views / days_since_upload`, reference date `2026-12-03`).

---

## 2. Executive Summary: The Movie Recaps Script Philosophy

Movie Recaps treats a long-form script as **invisible, zero-friction screenplay prose delivered at a metronomic 232.5 WPM** `[measured + observed]`.

There is no host persona, no intro hook speech, no verbal announcement of the movie's title, no original film dialogue, no rhetorical questions, and zero commentary (`0/50` scripts). Every sentence starts immediately at **`0.34 s`** with a screenplay-style location/time anchor (`In 1381 in England, ...`, `On a spacecraft, ...`, `Late at night, ...`), narrates the plot strictly in **present tense** (`87.0%` median) via **15–18 word cause-and-effect clauses** (`", but "`, `", so "`, `before/after + -ing`), converts 100% of film dialogue into ultra-compressed **indirect reported speech** (`71.6` reporting verbs/script), and closes with an **epilogue beat** followed by an identical **19-word CTA** timed precisely over the `9.40 s` black end card.

### Side-by-Side System Matrix: Movie Recaps vs. Yandou Shorts vs. Ra Movie Recaps Target `[measured]`

| Property | Movie Recaps: Standard Film (`<20m`, n=39) | Movie Recaps: Extended / TV Series (`>=20m`, n=11) | Yandou Stories Shorts (Top 50, `movie-recaps-shorts` scripts reference) | Ra Movie Recaps Long-Form Target (`ra-longform-scriptwriter`) |
|---|---|---|---|---|
| **Core role of script** | Full-film chronological narration | Full-season seamless movie narration | One act / single set-piece viral hook | Full-film clean narration **+ Gate 1 thesis & commentary** |
| **Duration (min / med / max)** | 11m 11s / **15m 01s** / 19m 39s | 21m 19s / **29m 03s** / 39m 03s | 61s / **139s** / 180s | **12m–17m** (films); **22m–35m** (TV seasons) |
| **Story word count (med / range)** | **3,450w** (2,561–4,482w) | **6,690w** (4,738–8,795w) | **~490w** (194–645w) | **2,600–3,700w** (films at 210–230 WPM) |
| **Spoken pace (WPM)** | **232.9** (P10–P90: 226–238) | **231.5** (224–238) | **~210** (167–236) | **210–230 WPM** (3.5–3.83 words/sec) |
| **First word onset** | **0.34 s** median (0.00–0.44 s) | **0.34 s** | ~0.0–0.5 s mid-action | **<= 0.5 s** (fade-in over intro title card) |
| **Sentence length (med / mean)** | **16.0w / 16.5w** (63% in 11–20w) | **16.0w / 16.4w** | ~13w avg (punchy SVO) | **14–19w** narration; **6–12w** Spotter beats |
| **Primary verb tense** | **Present** (87.8% med; past in flashbacks) | **Present** (84.6% med) | **Past** (~80% of scripts) | **Present** (primary timeline); **Past** (flashbacks/epilogues) |
| **Point of view** | **100% 3rd-person omniscient** | **100% 3rd-person omniscient** | 96% 3rd-person; 4% 1st-person | **3rd-person narrator** (+ wry Spotter observations) |
| **Original film audio** | **0%** (fully muted; 100% indirect speech) | **0%** | 1–4 short `orig` lines (1–2 s) | **0%** (per `brand/long-form.md` §7) |
| **Opening formula** | **92.3% Screenplay slugline** (`36/39`) | **100% Screenplay slugline** (`11/11`) | Mid-action extreme / `"This man..."` | **Slugline opener + integrated 1–2 sentence thesis hook** |
| **Movie title spoken** | **0%** (on-screen title card only) | **0%** | **0%** (description only) | **0%** (on-screen `Movie Title (YYYY)` card at 0.5–4.0 s) |
| **Named cast (med recurring)** | **13 names** (74% intro'd in Act 1) | **31 names** (up to 40) | Minimal (often role-only) | **8–16 names** (first-appearance `[TAG: Name]` cues) |
| **Commentary / thesis beats** | **0%** (`0/50` videos) | **0%** | Low (1 required by Ra Gate 1) | **Mandatory Gate 1:** thesis (intro/acts/end) + >=1 beat/60 s + Spotter every 3–4 min |
| **Chapter cards / structure** | **0%** (`0/50` chapters/episodes) | **0%** (erases episode breaks) | None | **3–4 chapter cards** at act turns (`brand/long-form.md` §4.4) |
| **Outro CTA** | **98%** verbatim 19w line at `9.30 s` left | **100%** verbatim 19w line | Open loop / sting (no CTA) | **Ra custom CTA** (~10–14w) over 10.0 s black end card |

**Critical skill-boundary rule for Claude:** `ra-longform-scriptwriter` is strictly for **16:9 long-form continuous-narration recaps**. Agents must NEVER blend `movie-recaps-shorts` scripts reference (past tense, staccato 13w fragments, 1–4 original film audio clips, mid-action cold opens, cliffhanger cutoffs) into long-form scripts, and must NEVER follow `.agents/skills/video-editor/references/long-form-script.md`'s 50/50 original-dialogue clip rules on Ra Movie Recaps (see Section 8.4).

---

## 3. Runtime, Word Budget, Pacing & Visual-Edit Coupling `[measured]`

### 3.1 Bimodal Runtime & Word-Budget Distribution (`n = 50`)
Movie Recaps operates two clean format lanes within its long-form feed, both governed by the exact same speaking speed:

| Duration Bucket | Count (`% of 50`) | Typical Source Format | Median Words | Median Views |
|---|---|---|---|---|
| `10–13 min` (`600–779 s`) | 8 (16.0%) | Tight indie/thriller film | 2,818 | 240,923 |
| **`13–16 min` (`780–959 s`)** | **24 (48.0%)** | **Core single-feature film (sweet spot)** | **3,450** | **275,856** |
| `16–20 min` (`960–1199 s`) | 7 (14.0%) | Complex/long feature film (`2h+`) | 3,960 | 267,290 |
| `20–25 min` (`1200–1499 s`) | 2 (4.0%) | Epic film / short miniseries | 4,994 | 246,207 |
| **`25–33 min` (`1500–1979 s`)** | **7 (14.0%)** | **Full TV season (6–10 episodes)** | **6,690** | **330,203** |
| `33–40 min` (`1980–2400 s`) | 2 (4.0%) | Dense multi-thread TV season (8–10 eps) | 8,790 | 227,216 |

- **Standard films (`< 20m`, `39/50 = 78%`):** Median **`15m 01s` (`901 s`)**, median **`3,450` story words**, median **`215` sentences** (overall corpus median across all 50: `15m 23s` / `3,542w`). This represents roughly a **6.5:1 compression ratio** for a 95–110 minute movie.
- **Extended / TV seasons (`>= 20m`, `11/50 = 22%`):** Median **`29m 03s` (`1,743 s`)**, median **`6,690` story words** (range `4,738–8,795w`), representing roughly a **12:1–15:1 compression ratio** for a 6–10 hour TV season.

### 3.2 Metronomic WPM Curve & Zero-Dead-Air Cadence
Across 15.16 hours of audio, speaking rate variance is remarkably narrow — behaving like a calibrated broadcast/TTS cadence:

| Segment Window | Min WPM | P25 WPM | **Median WPM** | P75 WPM | P90 WPM | Max WPM |
|---|---|---|---|---|---|---|
| **Opening (`0–30 s`)** | 202.0 | 220.5 | **227.0** | 233.5 | 238.0 | 254.0 |
| **Early Hook (`30–90 s`)** | 205.0 | 226.3 | **233.0** | 238.8 | 244.0 | 259.0 |
| **Q1 (`0–25%`)** | 215.7 | 228.0 | **232.2** | 236.2 | 237.8 | 244.5 |
| **Q2 (`25–50%`)** | 215.8 | 231.0 | **234.9** | 237.0 | 239.4 | 243.3 |
| **Q3 (`50–75%`)** | 223.1 | 229.3 | **232.4** | 236.6 | 241.5 | 246.9 |
| **Q4 (`75–100%` story)** | 216.4 | 227.8 | **230.3** | 235.3 | 237.7 | 242.0 |
| **Outro (`last 30 s`, incl. end card)** | 130.0 | 182.0 | **188.0** | 194.0 | 198.0 | 206.0 |
| **Full Story (excl. CTA/end card)** | **222.1** | **230.1** | **232.5** | **235.7** | **238.0** | **240.7** |

- **Immediate entry:** First spoken word lands at median **`0.34 s`** (`P10 = 0.00 s`, `P90 = 0.40 s`, `max = 0.44 s`), starting before the `~0.75 s` fade-from-black even finishes.
- **Zero dead air (`n = 49` word-timed `json3` videos, ~14.9 hours):** Only **1 single gap `>= 2.0 s`** occurs inside the story body across the entire 49-video dataset (`median = 0`, `P90 = 0`). Even gaps `>= 1.5 s` have a **median of `0`** (`25` total across 14.9 hours).
- **Inter-sentence breathing cadence (`n = 12,612` sentence boundaries):** Word-start to next-sentence-word-start median gap is **`760 ms`** (`P25 = 680 ms`, `P75 = 840 ms`, `P90 = 920 ms`). Subtracting ~260 ms for the final word's spoken duration yields **`~500 ms` of pure inter-sentence silence**, matching [visual-editing-audit.md](evidence/movierecaps-visual-audit.md)'s independent waveform measurement (`0.48–0.50 s`) to within 20 ms.
- **Sentence delivery rate:** Median **`14.3 sentences/min`** (`min 12.3`, `max 16.0`), or **`4.20 s` per sentence cycle** (`~3.7–4.2 s` active speech + `~0.5 s` pause).

### 3.3 Cross-Modal Visual-to-Script Coupling (`n = 10` Overlapping Audited Videos)
Cross-referencing our 10 visually audited scripts against [visual-editing-audit.md](evidence/movierecaps-visual-audit.md) reveals **why** Movie Recaps writes 16-word sentences instead of 8-word fragments:
- **Narration rate (`n = 10` median):** **`233.3 WPM`** (`3.89 words/sec`), mean sentence **`16.2 words`** (`4.18 s` speaking time).
- **Visual cutting rate:** Native-FPS verified median **`36.84 cuts/min`** (`1.50 s` median / `1.62 s` mean shot); coarse ffmpeg scene-detect baseline **`27.95 cuts/min`** (`1.77 s` median).
- **Exact visual-to-verbal ratio:**
  - Under native-FPS cutting (`36.84 cpm`): **`6.3 spoken words per shot`**, meaning **1 sentence bridges `~2.6–2.9` visual shots**!
  - Even under coarse scene-change detection (`27.95 cpm`): **`8.23 words/shot`**, or **`1.93` major visual cuts per sentence**.
- **Craft rule for scriptwriters:** Because the editor cuts every ~1.5 s (`movie-recaps-longform` §2.1) with zero zooms, freeze frames, or captions, **every 15–18 word narration sentence must encode 2–3 distinct visualizable micro-actions** (e.g. `[Character does X] [as Y happens], so [Character reacts with Z]`). Abstract interior monologue sentences starve the editor of footage and force illegal `>= 2.0 s` holds.

### 3.4 Performance-Lift Check: The Zero-Variance Retention Machine `[measured + inferred]`
Splitting the 50 recent videos into **Top 15 vs. Bottom 15 by upload-age-controlled velocity (`views/day`)** and by **raw views** reveals a striking **null result** on mechanical script variables:

| Metric | Top 15 Velocity (`med 10,697/d`) | Bottom 15 Velocity (`med 1,124/d`) | Top 15 Raw Views (`med 417K`) | Bottom 15 Raw Views (`med 225K`) |
|---|---|---|---|---|
| **Duration (median)** | `931 s` (15m 31s) | `926 s` (15m 26s) | `916 s` (15m 16s) | `923 s` (15m 23s) |
| **Story words (median)** | `3,541` | `3,563` | `3,542` | `3,450` |
| **Story WPM (median)** | **`231.5`** | **`231.5`** | `233.1` | `230.7` |
| **Mean sentence length** | `16.59w` | `16.14w` | `16.02w` | `16.42w` |
| **Named cast (median)** | `16.0` | `13.0` | `16.0` | `14.0` |
| **Reported speech / 1k** | `18.3` | `19.4` | `18.3` | `15.2` |
| **Extended / TV series share** | `4/15` | `3/15` | `4/15` | `3/15` |

**Strategic takeaway `[inferred]`:** Movie Recaps holds script mechanics to an almost zero-variance engineering tolerance across every upload. High-velocity breakouts (e.g., `16,811/d` to `31,567/d`) do NOT come from talking faster or writing shorter sentences; **film premise selection + title/thumbnail CTR** drive the click, while **script discipline (zero intro drag, clear geography, relentless causality, clean ending)** locks in watch-time retention once viewers enter.

---

## 4. Macro Story Architecture: Openings, Acts, Flashbacks, TV Seasons & Endings

### 4.1 The Screenplay-Slugline Opening Formula (`94%` of All Scripts) `[measured + observed]`
Unlike commentary YouTubers who open with a greeting, channel pitch, or teaser question, Movie Recaps drops straight into **Scene 1** at `0.34 s` using an explicit spoken equivalent of a screenplay slugline (`INT./EXT. PLACE - TIME`):

| Sentence-1 Opener Archetype | Count (`% of 50`) | Structural Pattern | Real Corpus Examples |
|---|---|---|---|
| **A. Geographic / Location Anchor** | **20 (40.0%)** | `In/At/On [Specific Place], [Role/Name] [present action].` | *"On a spacecraft, a machine opens a sleeping unit to awaken Ryland from a medically induced coma."* (`#03`) / *"In Berlin, sisters B and Phoebe live alone after losing everything during the last pandemic."* (`#05`) / *"At Preston Corporation, Linda is the best employee in the office."* (`#09`) |
| **B. Year / Era / World-Rule Anchor** | **18 (36.0%)** | `In [YYYY / Near Future / Dystopian World], [World catastrophe or law].` | *"In the near future, a viral outbreak transforms most of humanity into zombies and martial law is declared."* (`#01`) / *"In 1381 in England, the plague has killed half the population and the survivors have to live with their grief."* (`#02`) / *"In 2035, humanity has almost been eradicated by a devastating flu pandemic."* (`#04`) |
| **C. Time-of-Day Scene Anchor** | **9 (18.0%)** | `Late at night / Early in the morning / One sunny afternoon / When [sunset], [Inciting beat].` | *"Late at night, Grace gets a video call from her husband Edward."* (`#07`) / *"When the sun is about to set, Sheriff Boyd walks through a strange town ringing a bell..."* (`#10`) / *"Early in the morning, engineer Jason is fishing at the pier."* (`#30`) |
| **D. Direct Character / Premise** | 2 (4.0%) | `[Character/Group] [core condition or world premise].` | *"A teenager named Ally has a sickness known as lupus."* (`#23`) / *"Scientists always suspected there was a hidden ninth planet in the solar system..."* (`#47`) |
| **E. Subordinate Event Anchor** | 1 (2.0%) | `After [dramatic trigger], [Protagonist] [immediate aftermath].` | *"After almost getting killed by her rich in-laws, Grace sits on the steps of the Le Domas mansion as it burns down."* (`#33`, sequel recap) |

- **Zero greetings, zero channel promos, zero "Today we're recapping..." (`0/50`).**
- **Zero spoken movie titles (`0/10` cross-checked against known film names):** The intro title card (`Movie Title (YYYY)` fading in `0.5–4.0 s`) owns 100% of title identification.
- **No cold-open flash-forwards (`0/50`):** Unless the source film itself opens *in media res* (such as `#21` prisoner Beckett on death row telling his story to a priest, `#19` elderly couple bleeding tea before `"This started 2 months ago"`, or `#11` 1994 package bomb before the FBI hunt), Movie Recaps never invents an artificial teaser clip from Act 3 to paste at `0:00`.

### 4.2 The 0:00–1:30 "Hook Window" (~340 Words) `[observed]`
Reading the opening 90 seconds of `#01`, `#02`, `#03`, `#05`, `#11`, and `#47` shows an unmistakable 3-stage opening sprint that pairs directly with the watermark-free window (`0–75 s`) and peak cut density (`41 cuts/min` in `0–30 s`):
1. **`0:00–0:30` (~110–115 words, ~6–7 sentences) — World Frame + Protagonist + Immediate Anomaly:**
   - Sentence 1 establishes the **world rule / setting / era**.
   - Sentences 2–3 introduce the **protagonist by `[Role] [FirstName]`** (median first recurring character name spoken at **`2.48 s`**) and their core vulnerability or routine.
   - Sentences 4–7 drop the **first visceral hook or secondary thread** (`Dan fights zombies with his blade` + `siblings Brooke and Jack live alone`; `a package explodes, instantly killing an executive`; `Ryland wakes amnesiac on a spacecraft and finds a dead crewmate`).
2. **`0:30–1:00` (~110–118 words) — Escalating Rule / Intrusion:**
   - Tightens the screw by showing the **core premise rule in action** (`zombies crowd the bulletproof windows while Donny and Melanie force their way into the kids' house`; `tax knights abuse village girls`; `Ryland learns he is 113.8 light-years away and the sole survivor`; `toxic disinfection fumes permanently disable Phoebe's sister B, followed by a 15-year jump to domed Berlin`).
3. **`1:00–1:30` (~115–120 words) — Point-of-No-Return Trigger:**
   - The protagonist commits to the main plot conflict (`Robin snaps and fights the tax knight, sparking the revolt`; `the Unabomber task force launches its newspaper trap`; `Dima is electrocuted and wakes up on the alien-planet subway base as monsters attack the gate`).

### 4.2.1 Our own retention data: a late premise loses the audience `[measured, Ra analytics]`

This section comes from our own channel's YouTube Analytics, not from the competitor corpus. Source: [edge-of-tomorrow/POSTMORTEM.md](../../../../niches/movie-recaps/channels/ra-movie-recaps/projects/long/edge-of-tomorrow/POSTMORTEM.md) (pulled 2026-12-09, 2,201 views, 14:27 runtime). It is **one video (n = 1)**: re-check it against each new long-form post-mortem.

| Window | Viewers still watching | What the narration was doing |
|---|---|---|
| 0:00–0:11 | 99% → ~85% | Hook line stating the premise ("Every time this man dies, the day resets") |
| 0:11–0:29 | → 65% by 0:26 | Backstory block (meteor, the alien war, Verdun, Rita's legend) |
| 0:35–1:27 | −19 pts, the worst window | One dialogue scene in an office (General Brigham vs. Cage) |
| 1:35–2:53 | −8 pts | Arrest, base, squad, suit-up |
| 4:23 | ~25% left | **First time the premise happens** (first death and reset) |
| 4:00 → end | 25% → 20%, nearly flat | The loops, the training, the climax |

- **Relative retention** (YouTube's comparison with videos of similar length) was **0.26–0.31 for the first 1:30**, the bottom third. **After 4:00 it was 0.43–0.56**, above the median. The body worked; the opening didn't. `[measured]`
- **Stating the premise in the hook didn't hold viewers** when the script then went back into ~4 minutes of setup (30% of the runtime) before showing it. The competitor's beat map (§4.3) has the inciting incident locked in by 8–25% of the runtime, and the premise rule in action by 0:30–1:00 (§4.2). `[observed mapping: lines matched to drops by script time, ±10 s; why viewers left is unconfirmed until the cut is watched]`

**Rules that follow** `[inferred]`:

1. **The title's premise has to be visibly happening by ~1:00.** Promising it in a line at 0:05 doesn't count.
2. **Before the premise lands, no stretch of more than ~20 s of talk in one room.** Compress the film's setup scenes to one or two sentences each.
3. **Move backstory and world-building to where it pays off,** after the premise or at the act turn that needs it. Don't stack it at 0:10.
4. **If the film itself takes a long time to reach its premise, the recap shouldn't.** Compress the pre-premise act much harder than the rest.

### 4.3 Macro Beat Map (Standard 15-Minute Film Recap) `[observed]`

| Act / Phase | Runtime Share | Typical Word Budget (3,450w Film) | Narrative Function in Movie Recaps |
|---|---|---|---|
| **1. World & Protagonist Launch** | `0–8%` (`0:00–1:15`) | ~275w | Slugline opener, world law, protagonist + first anomaly (zero intro filler) |
| **2. Inciting Incident & Core Setup** | `8–25%` (`1:15–3:45`) | ~585w | Main conflict locks in; **74.2%** of all recurring characters are introduced by here |
| **3. Act 2A — Exploration & Rising Rules** | `25–50%` (`3:45–7:30`) | ~860w | Characters test the world/threat, form alliances, uncover clues; parallel threads cross-cut via `Meanwhile` / `In the meantime` |
| **4. Midpoint Turn & Escalation (Act 2B)** | `50–75%` (`7:30–11:15`) | ~860w | Major betrayal, secret identity reveal, or base breach; stakes shift from survival/curiosity to all-out crisis; cast is virtually closed (`93.4%` introduced by 50%) |
| **5. Climax & Final Confrontation** | `75–94%` (`11:15–14:05`) | ~655w | Continuous rapid-fire physical action, sacrifices, villain defeat; sentences stay steady at `16.3w` mean (`230 WPM`) — speed comes from action density, not fragment gimmicks |
| **6. Epilogue & Aftermath** | `94–99%` (`14:05–14:51`) | ~195w | Post-climax time jump (`70%`), fate of every surviving major character, optional eerie sting (`32%`) or true-story fact sheet (`6%`) |
| **7. End-Card CTA** | `Last 9.3 s` | 19w (fixed) | Spoken cleanly over the `9.40 s` solid-black end card (`49/50` videos) |

### 4.4 Flashbacks & Dual-Timeline Rules (`32/50` Videos) `[measured + observed]`
Movie Recaps handles non-linear films with crystal clarity using a **strict tense-separation + explicit-bracket protocol**:
- **Primary timeline:** **100% present tense** (`87.0%` median across all 50 scripts).
- **Flashbacks, memories, and embedded stories:** Shift cleanly into **past tense** (explaining why flashback-heavy `#03 Project Hail Mary` has 64.9% present tense and bard-tale `#44` has 44.9% present tense).
- **Mandatory entry & exit signposts (`[measured]`):**
  - Entry: `"A flashback shows..."` (`15x`), `"Another flashback shows/reveals..."` (`15x`), `"This started [X] months/years ago..."` (`4x`), `"Suddenly, he has a headache and some memories come back to him."` (`#03`).
  - Exit back to main story: **`"In the present, ..."`** (`55` occurrences across the corpus — the channel's universal timeline-return anchor!).
  - Example (`#03`): *"Another flashback reveals that the lab blew up because of a mistake while handling the Astrophage. **In the present,** Ryland wakes up and follows some stains on the floor..."*

### 4.5 Seamless TV-Season Episode Erasure (`11/11` Extended Scripts) `[measured]`
Across all **11 extended / TV-series scripts** (`21m–39m`, `4,738–8,795` words — e.g., `#05 City of Blood`, `#10 From`, `#18 Shadow and Bone`, `#22 The Rain`, `#35 The Last Frontier`, `#49 Constellation`):
- Occurrences of `"episode"` or `"season"`: **`0 / 11` videos (`0` across ~76,000 words)**!
- Movie Recaps **erases all television episode boundaries**, welding a 6–10 episode season into one seamless chronological narrative bridged purely by standard time/location transitions (`The next morning`, `A few days later`, `Meanwhile`, `Back at the dome`).
- Parallel storylines in ensemble TV shows (`median 31` named characters vs `13` in films) are interleaved cleanly using `Meanwhile,` and `[Location] + [Name]` anchors (`"Meanwhile, Phoebe has teamed up with Carl..."`, `"In Colony House, Victor's room..."`).

### 4.6 Ending Architecture & CTA Synchronization `[measured + observed]`
Every script resolves the story cleanly before triggering the end card:
1. **Post-climax epilogue time jump (`35/50 = 70.0%`):** Jumps forward (`Sometime later`, `Three months later`, `Many years in the future`, `In the morning`, `A few days later`) in the final 3–6 sentences to close every surviving character's thread.
2. **Closing flavor taxonomy (`n = 50`):**
   - **Clean Resolution / New-Normal Epilogue (~62%):** Survivors rebuild, reunite, or start a new life (`#03` Ryland stays to teach alien kids; `#04` Hig dances and kisses Cheema; `#06` Suzukis use a landline and bicycle; `#28` Sam returns Penny's teddy bear and drives away).
   - **Ominous Sting / Sequel Open Loop (`16/50 = 32.0%`):** Final sentence drops a chill visual twist matching the movie/season's closing shot (`#07` *"In the bathroom, Sam doesn't notice his image glitching in the mirror."*; `#10` *"In town, the diner's jukebox turns on as a bus arrives."*; `#14` *"Wade and Calvin leave on a boat together and are shocked to find another iceberg."*; `#16` *"After Se-jong leaves, one of the zombies moves."*; `#23` *"Now he's found a new room filled with hundreds of Allie clones."*; `#26` *"At that moment, the rat opens its eyes."*).
   - **True-Story Historical Epilogue (`3/50 = 6.0%`):** Shifts into past-tense factual summary (`#11`: *"This is based on a true story. The search for the Unabomber was the longest and most expensive in FBI history... Ted self-deleted in 2023."*).
3. **End-card CTA synchronization (`49/50 = 98.0%`):**
   - Verbatim line: `"Make sure to subscribe and turn on notifications so you can watch more videos like this. Thanks for watching."` (19 words; the lone `#38` manual caption track simply omitted transcribing the standardized outro audio).
   - Timing: Begins at median **`9.30 s`** before video end (`min 8.88 s`, `max 9.80 s`), synchronized directly over the **`9.40 s`** black end card — speaking for ~5 s and leaving ~4 s of ambient music fade-out.

---

## 5. Micro-Prose Mechanics: Syntax, Connectors, Dialogue & Cast Economy `[measured]`

### 5.1 Sentence Length Distribution (`n = 12,759` Sentences)
Movie Recaps avoids both choppy 5-word TikTok fragments and sprawling 35-word literary paragraphs. Its sentences sit in an extraordinarily tight **medium-length causal groove**:

| Metric | All 50 Scripts (`12,759` sents) | Manual-Caption Calibration (`#38`, `195` sents) | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|---|
| **Median words/sentence** | **16.0** | **17.0** | 16.0 | 16.0 | 16.0 | 16.0 |
| **Mean words/sentence** | **16.45** | **18.10** | 16.72 | 16.44 | 16.32 | 16.31 |
| **P10 – P90 band** | **10 – 24w** | — | 10–25w | 9–24w | 10–24w | 10–24w |

- **Bucket shares:** `1–5w` = **1.1%** | `6–10w` = **13.4%** | **`11–15w` = 32.7%** | **`16–20w` = 30.2%** | `21–25w` = **15.5%** | `26–30w` = **5.4%** | `31+w` = **1.8%**.
- **Key observation:** **62.9%** of all sentences fall in `11–20 words`, and **78.4%** fall in `11–25 words`. Notice the micro-rhythm oscillation in real consecutive sentence lengths (`#01`: `18, 15, 10, 13, 14, 13, 15, 14, 19, 11, 21, 24, 17, 15, 23, 11, 13, 21, 18, 7`) — alternating 11–15w punches with 18–24w cause-and-effect bridges keeps a 15-minute monotone voiceover hypnotic instead of robotic.

### 5.2 The 39.6% Sentence-Initial Transition Anchor System
Nearly **4 out of every 10 sentences (`39.61%`, 5,054 of 12,759)** open with an explicit time, space, or logical-pivot signpost so viewers can follow rapid 6.5:1 film compression without ever asking *"Wait, where/when are we?"*:

| Sentence-Initial Anchor Category | Count (`n=12,759`) | Share of All Sentences | Avg per Script | Signature Phrasings |
|---|---|---|---|---|
| **Subordinate Time (`When / While / As / After / Before / Once / Until`)** | 1,789 | **14.02%** | **35.8** | `When he returns...`, `After getting dressed...`, `While the adults...`, `As soon as...` |
| **Sequential / Pace (`Then / Soon / Eventually / Finally / Immediately`)** | 709 | **5.56%** | **14.2** | `Then he makes...`, `Soon the police arrive...`, `Eventually, he notices...` |
| **Spatial Jump (`In/At/On the... / Inside / Outside / Back at / Nearby`)** | 698 | **5.47%** | **14.0** | `At the house,...`, `In the garage,...`, `Outside,...`, `Back at the base,...` |
| **Sudden Interrupt (`Suddenly / At that moment / Just then`)** | 514 | **4.03%** | **10.3** | `Suddenly, a door bursts open...`, `At that moment, a huge monster...` |
| **Contrast / Reversal (`However / But / Unfortunately / Instead / Despite`)** | 464 | **3.64%** | **9.3** | `However, she refuses...`, `Unfortunately, the vehicle won't start...` |
| **Time Skip (`Later / Moments later / Sometime later / X days later`)** | 269 | **2.11%** | **5.4** | `Sometime later,...`, `Moments later,...`, `A few days later,...`, `Later at home,...` |
| **Parallel Cut (`Meanwhile / In the meantime`)** | 267 | **2.09%** | **5.3** | `Meanwhile, King Richard wakes up...`, `In the meantime, Gabriel is found...` |
| **Causal / Participle (`Since / Because / Realizing / Knowing / Seeing`)** | 121 | **0.95%** | **2.4** | `Since Nicole wrote find us,...`, `Thinking math is universal,...` |
| **Day Turn (`The next morning / The next day`)** | 115 | **0.90%** | **2.3** | `The next morning in the forest,...`, `The next day,...` |
| **Night / Single-Day Anchor (`That night / One morning / One day`)** | 108 | **0.85%** | **2.2** | `That night, Scout barks...`, `One morning, a plow truck...` |

### 5.3 The Twin Causal-Reversal Engine (`", but "` + `", so "`)
Whereas Yandou Shorts runs primarily on `"But"` reversals, Movie Recaps pairs **reversals (`but` / `however`)** with **immediate causal consequences (`so` / `because` / `, which` / participial tails)** inside single 16-word sentences — chaining the entire movie together like dominoes:

| Syntactic Clause Device | Total Hits (`209.3K w`) | Rate / 1,000 Words | Avg / Script | Canonical Blueprint |
|---|---|---|---|---|
| **`but`** (`", but "` alone = 1,678) | 1,852 | **8.85** | **37.0** | `[Action/attempt], but [obstacle/denial].` |
| **`so`** (`", so "` alone = 1,169) | 1,698 | **8.11** | **34.0** | `[Cause/realization], so [immediate reaction].` |
| **`when`** | 1,177 | **5.62** | **23.5** | `When [trigger], [immediate discovery/reaction].` |
| **`because`** (`since` = 180) | 621 | **2.97** | **12.4** | `[Action] because [compact character motive].` |
| **`tries to`** | 477 | **2.28** | **9.5** | `[Character] tries to [goal], but [blocked].` |
| **`has to / must / is forced to`** | 350 | **1.67** | **7.0** | `[Stakes] so [character] has to / is forced to [act].` |
| **`", which "` (consequence tail)** | 344 | **1.64** | **6.9** | `[Event], which causes / leaves / means [result].` |
| **Participial tail (`", revealing/causing/forcing..."`)** | 338 | **1.61** | **6.8** | `[Action], revealing that [twist] / forcing [escalation].` |
| **`before + -ing` / `after + -ing` / `while + -ing`** | 565 | **2.70** | **11.3** | `After grabbing his knife, he [X] before fleeing.` (compresses 2 scenes into 1 sentence!) |
| **`manages to` / `decides to`** | 323 | **1.55** | **6.5** | `[Character] manages to escape / decides to stay.` |
| **`", only to "` (ironic twist)** | 136 | **0.65** | **2.7** | `[Character] returns home, only to find it empty.` |
| **`in order to` (bloated filler)** | **1** | **0.00** | **0.0** | **Never use `in order to`** — write crisp `"to"`. |

**Signature 3-Beat Compression Sentence:**
> `[Time/Place Anchor], [Subject] [Action 1] before/while [Action 2], [but/so] [Result/Twist].`
> Example (`#01`): *"One morning, a plow truck approaches the house, so Jack quickly grabs his toy gun."* (16 words, 2 visual beats, instant cause-and-effect.)
> Example (`#02`): *"When the adults see Scout staring at Jack, they assume he's an epilepsy dog."* (14 words, compresses a 90-second dialogue scene into 3.6 seconds.)

### 5.4 100% Indirect Reported Speech (`17.1` Verbs / 1,000 Words)
Because 100% of original movie audio is muted, Movie Recaps converts every conversation into brisk indirect speech (**`71.6` reporting verbs per script**):
- **Top reporting / epistemic verbs (per 1,000 words | per script):**
  `tells` (2.64 | 11.1), `says` (1.80 | 7.5), `asks` (1.69 | 7.1), `explains` (1.18 | 4.9), `notices` (0.99 | 4.1), `thinks` (0.96 | 4.0), `decides` (0.72 | 3.0), `reveals` (0.65 | 2.7), `realizes` (0.62 | 2.6), `discovers` (0.55 | 2.3), `refuses` (0.52 | 2.2), `points out` (0.47 | 2.0), `agrees` (0.40 | 1.7), `admits` (0.35 | 1.5), `announces` (0.31 | 1.3), `reminds` (0.29 | 1.2), `promises` (0.29 | 1.2), `wonders` (0.28 | 1.2), `swears` (0.25 | 1.0), `mentions` (0.23 | 1.0), `informs` (0.20 | 0.8), `apologizes` (0.20 | 0.8), `insists` (0.19 | 0.8), `convinces` (0.18 | 0.8), `threatens` (0.18 | 0.7).
- **Direct quotation marks:** Appear in only **16 of 12,759 sentences (`0.12%`)**, almost exclusively short written notes, text messages, or 1–3 word emotional cries (`"We know where you are."`, `"I need you."`, `"Devil!"`, `"I love you"`).
- **Dialogue-compression rule:** Never recount back-and-forth banter line by line. Distill an entire 3-minute film conversation into **one `ask/claim -> explain/refuse -> agree/decide` sentence** carrying only plot-moving information.

### 5.5 Cast Economy & First-Appearance Name-Tag Sync `[measured]`
- **Recurring named cast size (`>= 2` mentions):** Median **`13.0` names** in standard films (range `3–23`); median **`31.0` names** in extended TV seasons (range `10–40`). Minor one-scene characters stay **unnamed by role** (`a guard`, `a cop`, `the tax collector`, `a reporter`, `a soldier`) to avoid cognitive overload and unnecessary on-screen name tags.
- **Front-loaded character introductions (`n = 380` top-8 recurring characters across 50 scripts):**
  - `0–10%` of runtime: **47.1%** (`179/380`)
  - `10–25%` of runtime: **27.1%** (`103/380`) -> **74.2% introduced in Act 1**
  - `25–50%` of runtime: **19.2%** (`73/380`) -> **93.4% introduced before Midpoint**
  - `50–75%` of runtime: **5.0%** (`19/380`)
  - `75–100%` of runtime: **1.6%** (`6/380`)
- **First recurring character named:** Median **`2.48 s`** (`P25 = 1.52 s`, `P75 = 12.88 s`, `n = 49` auto-timed scripts).
- **Appositive introduction formula:** Always anchor every newly named character with a **1–3 word role or relationship prefix** immediately before their **first name only** (`former mechanic Hig`, `siblings Brooke and Jack`, `his wife Melanie`, `police chief Bum Sok`, `her manager Donovan`, `medical courier Brian`, `systems analyst Warren`, `a maniac named Simon`). In the edit (`movie-recaps-longform` §3.2 & `brand/long-form.md` §4.2), the on-screen character name tag fades in on the exact millisecond that first name is spoken.

---

## 6. Monetization-Safe Lexicon & Tone Discipline `[measured + observed]`

Movie Recaps covers intense horror, zombie, thriller, crime, and dystopian films while keeping full YouTube monetization by separating **clinical action reporting** (allowed) from **strictly sanitized high-risk categories** (euphemized):

| Sensitive Topic | Movie Recaps Exact Rule `[measured across 209,299 words]` | Measured Corpus Evidence |
|---|---|---|
| **Suicide / Self-harm** | **Strictly replace** with **`self-delete / self-deleted / self-deleting`** (or **`meet his/her end`** for noble self-sacrifice). Never say `suicide`, `kill himself`, `shoot herself`, or TikTok slang `unalive`. | `self-delete*` = **26 hits across 16/50 videos** (`"Ted self-deleted in 2023."`, `"he grabs a gun and threatens to self-delete"`). `meet his/her end` = **5x**. `suicide` = **0**, `kill/shoot himself` = **0**, `unalive` = **0**. |
| **Sex & Sexual Behavior** | **Strictly replace** with **`getting naughty`**, **`sleep together`**, **`getting intimate`**, or **`intercourse`** (clinical dystopia only). Avoid graphic sexual terms completely. | `getting naughty` / `get busy with their hands` / `sleep together` = **22–26 hits across 12–15/50 videos** (`"end up getting naughty"`, `"yelling naughty things at the nurses"`). |
| **Sexual Assault / Abuse** | Never use `rape` or `molest`. Describe clinically as **`abused`**, **`take advantage of`**, or brief non-graphic factual phrasing. | `rape` / `molest` = **0 hits across 50 videos**. `abused` / `take advantage of` = **1–7x** (`"Letender is trying to take advantage of Anna"`). |
| **Illegal Drugs** | Prefer **`illegal substances`** for street drug trafficking/labs; clinical `alcohol`, `drunk`, `vodka`, and `overdose` (1x) are acceptable when plot-essential. | `illegal substances` = **3 hits** (`"selling illegal substances"`, `"illegal substance lab"`); `alcohol/drunk` = **54 hits across 26/50 videos**; `cocaine/heroin/meth` = **0**. |
| **Lethal Action & Violence** | **Do NOT use childish algospeak (`unalive`, `pew-pew`).** Use clean, clinical, non-sadistic action verbs (`kills`, `shoots`, `stabs`, `bleeds`, `decapitated`, `corpse`), paired with B&W visual censorship in the edit. | `shoot/gun` = **727** (14.5/script), `blood/bleed` = **231**, `kill*` = **495** (9.9/script), `dead/die*` = **437**, `stab/knife` = **202**, `shoots [X] in the head` = **12**, `brutally` = **1** (`violently` = **3** — avoids sensationalist gore adverbs!). |
| **Profanity & Slurs** | **Zero profanity.** Never use F-bombs, S-words, B-words, or slurs (even in reported speech). | **0** F/S/B/A-words across 209,299 words. The only 5 hits in the profanity scan were literal uses of `"hell"` (`"burn in hell"`, `"stuck in hell"`). |
| **Nudity** | Clinical `naked` / `undress` is permitted briefly when plot-relevant (`5x` across 5 videos). | `"emerges naked from a snowdrift"`, `"forced to undress"`. |

### Tone & Emotional Register `[measured]`
- **Calm, deadpan, matter-of-fact narrator:** Emotion is reported cleanly via **simple character-state adjectives** rather than narrator hype: `shocked` (66x, 1.3/script), `furious` (60x, 1.2/script), `desperately` (33x), `suspicious` (32x), `freaks out` (27x), `horrified` (26x), `confused` (21x), `terrified` (20x), `panics` (17x), `devastated` (10x), `relieved` (9x).
- **Minimal evaluative glue:** Only two mild framing adverbs appear routinely — **`unfortunately`** (70x, 1.4/script) and **`thankfully`** (39x, 0.8/script; `luckily` 12x). Zero melodramatic clickbait adjectives (`insane`, `crazy`, `mind-blowing`, `epic`, `brutally` = 1x).

---

## 7. Packaging Ecosystem: 5-Layer Division of Labor `[measured]`

Movie Recaps assigns a strict, non-overlapping job to each packaging layer (notice how dramatically this differs from Yandou Shorts' `Film Title (Year)` description rule):

| Layer | Exact Job | Measured Movie Recaps Spec (`n = 50`) |
|---|---|---|
| **1. Thumbnail** | Visual scroll-stop anomaly in `< 0.5 s` | Text-free photorealistic cinema still, cool base + 1 accent (`movie-recaps-longform` §5) |
| **2. Title** | 1-sentence premise/stakes logline | **14w / 78c** Title Case, zero film name, zero `(YYYY)`, zero `: ? !` (`movie-recaps-longform` titles reference) |
| **3. Description** | Compact spoiler-free premise hook (SEO/preview) | **100% (`50/50`) exact 1-sentence synopsis** (`23–35w`, median **28w** / **157c**), **0%** film name/year, **0%** hashtags, **0%** backend tags, **0%** chapters, followed by channel promo link |
| **4. Intro Title Card** | Official movie identification | `Movie Title (YYYY)` centered in bottom letterbox bar, `0.5–4.0 s` (`movie-recaps-longform` §3.1) |
| **5. Spoken Narration** | Immediate Story Scene 1 + full arc | Starts at `0.34 s` with slugline opener; never names movie verbally; title content-word overlap is only **17% median in first 60 s** (`60%` across full script — title summarizes macro hook, script builds chronologically into it) |

**Sample verified descriptions (`100%` single-sentence, `23–35` words):**
- `#01`: *"After a zombie virus takes over the country, a pair of siblings try to survive alone in their house while the brother keeps a terrible secret."* (26 words)
- `#04`: *"In a post-apocalyptic world, a pilot and his dog leave their airfield in search of other survivors, only to discover a town full of cannibals."* (25 words)
- `#08`: *"After a whole neighborhood is sent back in time to the prehistoric era, a family must find a way to go home while surviving killer dinosaurs."* (26 words)

---

## 8. Critical Gap Analysis: Competitor Pure Retelling vs. Ra Movie Recaps Rules

### 8.1 Proof That Movie Recaps Uses 0% Transformative Commentary `[measured]`
Auditing every potential meta-narrative marker across all **209,299 words / 12,759 sentences** proves Movie Recaps writes **pure plot abridgment**:
- **Narrator rhetorical questions:** **`0 / 12,759`** (all 3 `?` marks in the corpus are in-story character writing/shouts: `"where are we?"`, `"did we survive the crash?"`, `"Where are you?"`).
- **Narrator first-person (`I / my`):** **`0 / 50` scripts** (all 10 hits are quoted character phrases like `"I love you"`, `"I told you so"`).
- **Narrator second-person (`you / your`, excl. CTA):** **`0 / 50` scripts** (all 23 hits are reported character speech/messages).
- **Meta-audience framing (`we see / we learn / we cut to`):** **`0 / 50` scripts**.
- **Film/craft commentary (`plot hole`, `foreshadows`, `the movie`, `the director`):** **`0 / 50` scripts** (the 7 `"scene"` hits are 6 literal `"crime/crash scene"` nouns and 1 continuity note `"The scene from the beginning is happening now, too."`).

### 8.2 Mandatory Ra Movie Recaps Overrides (Precedence Hierarchy)
Per [CHANNEL.md](../../../../niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md), **precedence is strictly:**
`policies/copyright-core.md` + `niches/movie-recaps/COPYRIGHT_SAFETY.md` **>** `brand/long-form.md` + `COMMENTARY_VOICE.md` **>** `ra-longform-scriptwriter` skill.

Therefore, cloning Movie Recaps' 0%-commentary scripts directly would **FAIL** `COPYRIGHT_SAFETY.md` Hard Rule H7 and Gate 1 (`G1.1`, `G1.2`, `G1.3`, `G1.5` — exposing Ra Movie Recaps to YouTube Partner Program "Reused / Inauthentic content" demonetization and fair-use factor 1/4 weakness). The new skill must **adopt Movie Recaps' narrative prose engine while systematically layering Ra Movie Recaps' 5 mandatory overrides**:

| Dimension | Competitor (`@movierecapsofficial`) | Ra Movie Recaps Override (`ra-longform-scriptwriter`) | Governing Workspace Rule |
|---|---|---|---|
| **1. Transformative Thesis** | Absent (`0/50`) | State a clear **point of view / thematic or craft thesis** in the **intro** (embedded cleanly in sentences 2–4 without killing hook momentum), reinforce it at **act chapter cards**, and resolve/pay it off in the **ending**. | `COPYRIGHT_SAFETY.md` H7, G1.1 |
| **2. Commentary Density** | Absent (`0/50`) | Include at least **1 commentary/analysis beat every ~60 s of runtime** (~12–15 beats in a 15-min video): mostly crisp 1–2 sentence **craft/psychology/logic observations** in the calm narrator voice, PLUS **1 "Spotter" dry-humor beat every ~3–4 minutes** (3–5 per video, verified strictly on-screen, never sneering). | `COPYRIGHT_SAFETY.md` G1.2; `brand/long-form.md` §1; `COMMENTARY_VOICE.md` |
| **3. Non-Substitutive Compression** | Near-exhaustive beat-by-beat retelling | **Select and skip** filler subplots; spend word budget on scenes that prove the thesis and carry tension, rather than summarizing every secondary beat mechanically. Avoid generic AI fill-in-the-blank phrasing. | `COPYRIGHT_SAFETY.md` G1.3, G1.4, G1.5 |
| **4. Chapter-Card Act Bridges** | Zero chapters (`0/50`) | Insert **3–4 solid-black chapter cards** (`[CHAPTER CARD: II — Short Title]`, 2.0–3.0 s each) at major act turns. **No narration over the card** (Ra Movie Recaps brand, 2026-12-09): the card plays with its sting and the bed, and the thesis/commentary turn opens the chapter's first line right after it. Simultaneously raises G2.4 non-footage density. | `brand/long-form.md` §4.4, §6; `COPYRIGHT_SAFETY.md` G2.4 |
| **5. Pacing, Name Tags & Outro** | `232.5 WPM`, unnamed markup, Movie Recaps CTA | Target **210–230 WPM (3.5–3.83 wps)**; pause `~0.5 s` between sentences (`~0.3 s` air around Spotter beats, never `>= 1.0 s`); emit inline `[TAG: FirstName]` on first appearances and `[CENSOR: B&W]` flags on graphic violence; close with **Ra Movie Recaps' own 10–14w CTA** over our 10.0 s end card (`brand/long-form.md` §4.5). | `brand/long-form.md` §4.2, §4.5, §7; `COMMENTARY_VOICE.md` §6 |

### 8.3 How to Blend Commentary Without Breaking Movie Recaps' Hypnotic Flow `[inferred]`
The risk of tacking commentary onto a Movie Recaps script is making it feel like a clunky video essay that stalls momentum (the exact reason Edge of Tomorrow's joke-heavy v6 draft was retired per `COMMENTARY_VOICE.md` §Lines in use). Follow a **3-tier integration rule**:
1. **80–85% Pure Movie Recaps Narrative Engine:** Slugline scene-setting, present-tense 15–18w causal sentences, indirect reported speech, zero fluff.
2. **10–15% Calm Narrator Analytical Beats (every ~60–75 s, 1–2 sentences, 12–25 words):** Delivered in the *exact same calm voice and cadence* — highlighting character irony, structural setups, tactical/plot logic, or why a filmmaking choice works (e.g., pointing out a fatal flaw in a character's plan, why a visual detail foreshadows the twist, or how the script inverts a genre trope). Placed naturally at scene exits or as the first line after a chapter card, so story velocity never stalls.
3. **~3–5% "The Spotter" Dry-Humor Beats (1 every ~3–4 minutes, 2–3 short punchy sentences/fragments, ~10–18 words total):** Grounded strictly in a verified on-screen detail (wardrobe, prop, callback, continuity beat) with `~0.3 s` breathing room on each side (`COMMENTARY_VOICE.md`).

### 8.4 Reconciling `.agents/skills/video-editor/references/long-form-script.md`
When Claude creates `ra-longform-scriptwriter`, note a **direct conflict** in the shared generic skill [video-editor/references/long-form-script.md](../../video-editor/references/long-form-script.md):
- That generic reference assumes a **50/50 split between narration and kept original-audio highlight clips** and mandates `12–35 character` micro-clauses paired around `orig` clips.
- For **Ra Movie Recaps long-form**, [brand/long-form.md](../../../../niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md) §7 bans all original movie audio (`audio = mute` on 100% of clips; zero `orig` clips), and Movie Recaps' proven spoken architecture uses **15–18 word (~80–105 char) causal English sentences**.
- **Resolution:** `ra-longform-scriptwriter` must explicitly state that it **supersedes `video-editor/references/long-form-script.md`** for all Ra Movie Recaps long-form scripts (while still preserving `COPYRIGHT_SAFETY.md` Gate 1 and forward story chronology).

---

## 9. Anti-Patterns & Failure Modes `[measured + observed]`

| Failure Mode | What It Looks Like (Wrong) | Why It Fails | Correct `ra-longform-scriptwriter` Fix |
|---|---|---|---|
| **1. YouTuber throat-clearing intro** | *"Hey guys, welcome back! Today we're recapping the insane 2025 thriller Uncontained..."* | Kills 0–15 s retention; Movie Recaps starts Story Scene 1 at **`0.34 s`** (`0/50` greetings, `0/10` spoken titles). | Open immediately on the slugline (`In the near future, ...`) while the `Movie Title (YYYY)` card fades in at `0.5–4.0 s`. |
| **2. Pure plot retelling (0% commentary)** | 3,400 words of `"first X, then Y"` with zero thesis or analysis | Violates `COPYRIGHT_SAFETY.md` H7, G1.1, G1.2, G1.3, G1.5; triggers YPP Reused/Inauthentic demonetization. | Embed a clear thesis (intro, chapter cards, ending) + >=1 concise analysis beat every ~60 s + 3–5 Spotter beats. |
| **3. Over-joking / snarky commentary** | Constant sarcastic quips every 20 seconds mocking the movie | Destroys cinematic immersion and repeats the retired Edge of Tomorrow v6 failure (`COMMENTARY_VOICE.md`). | Keep 80–85% deadpan storytelling; space Spotter humor every 3–4 min; keep other Gate 1 beats calm and analytical. |
| **4. Keeping original film dialogue (`orig` clips) or verbatim quotes** | Pausing narration for 4-second dialogue clips or writing long `"..."` exchanges | Violates `brand/long-form.md` §7 (`0%` original audio) and creates Content ID score-leak risk (`G3.2`). | Convert 100% of dialogue to tight indirect reported speech (`tells`, `asks`, `explains`, `refuses`; `~17/1k`). |
| **5. Past-tense drift or unbracketed flashbacks** | Narrating the main plot in past tense (Yandou bleed) or jumping back in time without signposts | Breaks present-tense immediacy (`87%` median) and confuses viewers across 6.5:1 film compression. | Lock primary timeline to **present tense**; switch to **past tense** only inside `"A flashback shows..."` -> `"In the present, ..."`. |
| **6. Shorts fragment staccato or bloated 35-word run-ons** | *"He swung. It healed. No escape."* OR sprawling 40-word multi-clause essays | Too-short fragments chop the 210–230 WPM flow (`1.1%` <=5w); 35w+ run-ons exhaust breath and bury causality. | Keep 65%+ of narration sentences in **12–22 words** (target median **16w**), carrying 2–3 visual beats for 1.5 s cuts. |
| **7. Demonetization trigger words OR TikTok algospeak** | Writing `"commits suicide"`, `"raped"`, F-bombs — OR childish `"unalives"`, `"grape"`, `"pew-pew"` | Raw self-harm/SA/profanity triggers yellow-dollar demonetization; TikTok slang ruins deadpan cinema credibility (`unalive` = 0/50). | Use Movie Recaps' exact clinical/euphemism split: `kills/shoots/stabs` for action; `self-delete`, `getting naughty`, `illegal substances`, `abused/take advantage of` for restricted topics. |
| **8. Cast overload & unanchored names** | Introducing 25 minor names or dropping `"Marcus enters"` with no role context | Forces excessive on-screen name tags and loses audience tracking. | Limit standard films to **8–16 recurring names**, front-load ~75% in Act 1, introduce via `[Role] [FirstName]`, leave extras unnamed. |
| **9. Announcing TV episode breaks** | *"In Episode 3, the survivors discover..."* | Breaks continuous movie immersion (`0/11` extended Movie Recaps scripts mention episodes). | Erase episode divisions; bridge with time/location anchors (`The next morning`, `Meanwhile`, `A few days later`). |
| **10. Unfilmable abstract prose** | 3 consecutive sentences of internal philosophy with zero physical action | Leaves the editor with nothing to cut every 1.5 s (`~6.3 words/shot`), causing illegal `>= 2 s` holds. | Anchor every narration sentence to concrete visible actions, expressions, props, or location changes. |
| **11. Late premise (setup drag)** | A hook line promises the premise, then backstory plus minutes of setup dialogue before it happens (Edge of Tomorrow: first reset at 4:23) | Our own measured drop: 65% left by 0:26, 50% by 0:43, ~25% by the premise (§4.2.1). | Show the title's premise happening by ~1:00; no >20 s one-room talk before it; move backstory to where it pays off. |

---

## 10. Blueprint for Claude: Specification for `.agents/skills/ra-longform-scriptwriter/SKILL.md`

### 10.1 Skill Identity, Path & Boundaries
- **Target path:** `.agents/skills/ra-longform-scriptwriter/SKILL.md`
- **Frontmatter:**
  - `name: ra-longform-scriptwriter`
  - `description: Write, outline, rewrite, or audit 16:9 long-form movie and TV-season recap narration scripts for Ra Movie Recaps, combining Movie Recaps' (@movierecapsofficial) fast present-tense screenplay-prose engine with mandatory Gate 1 transformative commentary, Spotter beats, chapter-card transitions, and monetization-safe language. Use for all Ra Movie Recaps long-form scripts; supersedes video-editor/references/long-form-script.md. Never invoke for vertical Shorts (use movie-recaps-shorts scripts reference).`
- **Companion skills:** Titles -> `movie-recaps-longform` titles reference; editing & thumbnails -> `movie-recaps-longform`; timeline/render execution -> `video-editor`.
- **Workspace update needed when Claude installs the skill:** Register `ra-longform-scriptwriter` in [niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md](../../../../niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md) under `Skills for this channel` and `## Long-form`.

### 10.2 Recommended 6-Stage Scriptwriting Workflow
1. **Stage 1 — Gate 0 & Thesis Lock (Before Outlining):**
   - Confirm `BRIEF.md` has Gate 0 (`G0.1` release window, `G0.2` studio tier, `G0.3` trailer-shot list to avoid clustering around).
   - Lock **one clear transformative thesis** (1–2 sentences: what makes this film's premise, character flaw, world rule, or filmmaking tick — or where its logic quietly breaks).
   - Pick format budget: **Standard Film (`12–17 min`, `2,600–3,700 words` at `215–225 WPM`)** or **Extended / TV Season (`22–35 min`, `4,800–7,800 words`)**.
2. **Stage 2 — Cast Sheet & 4-Act / Chapter Outline (`EDIT_PLAN.md`):**
   - Lock **8–16 recurring characters** (`FirstName` + `1–3 word role/relation` + act of first appearance; leave one-scene characters unnamed).
   - Divide the story into **4 acts separated by 3–4 chapter cards** (`[CHAPTER CARD: I/II/III/IV — 2–4 Word Title]`), specifying which filler subplots are **deliberately skipped** (`G1.3`), where the **thesis returns** at each act turn (`G1.1`), and mapping at least **1 commentary/analysis beat per ~60 s** (`G1.2`) plus **3–5 verified on-screen Spotter beats** (`COMMENTARY_VOICE.md`).
   - Record the **exact opening slugline**, **opening thesis hook**, **epilogue beat**, and **trailer-avoidance notes** (`G1.7`).
3. **Stage 3 — Draft the Continuous Present-Tense Narrative Engine:**
   - Open at `0:00` (`<= 0.5 s`) on a **Screenplay-Slugline Opener** (`In [Year/Place], ...` or `Late at night, ...`) — zero greeting, zero spoken movie title.
   - Establish world rule + protagonist (`[Role] [TAG: FirstName]`) + first anomaly + concise thesis frame inside the first **60–75 s (~220–275 words)**.
   - Write in **present tense** for the main timeline; shift to **past tense** strictly inside bracketed flashbacks (`A flashback shows...` -> `In the present, ...`) or true-story epilogues.
   - Maintain **14–19 word median sentences** (65%+ in `12–22w`), opening ~35–40% of sentences with clean time/space/contrast anchors (`When`, `After`, `Meanwhile`, `Later`, `Suddenly`, `At the house`, `However`), chaining beats via `", but "`, `", so "`, `", which "`, `before/after + -ing`, and participial consequence tails.
   - Convert **100% of dialogue into indirect reported speech** (`tells`, `asks`, `explains`, `reveals`, `refuses`, `admits`, `agrees`; zero `orig` clips; quotes only for short written notes/signs).
   - Ensure every narration sentence packs **2–3 concrete filmable actions** to feed `1.5 s` hard cuts (~6 words/shot).
   - For TV seasons, **erase all episode/season headers** and narrate as one unified feature.
4. **Stage 4 — Weave Gate 1 Commentary & Spotter Beats Seamlessly:**
   - Integrate **1–2 sentence calm analytical beats** roughly every **~200–230 words (~60 s)** — commenting on motivation, tactical flaws, thematic irony, or directing craft without breaking narrative flow.
   - Place **3–5 Spotter beats** (every ~700–900 words / 3–4 min) grounded strictly in real, verified on-screen details (`COMMENTARY_VOICE.md`), styled as crisp 2–3 sentence deadpan turns with `[PAUSE 0.3s]` air on both sides.
   - Pay off the thesis in the **post-climax epilogue** before transitioning into Ra Movie Recaps' custom end-card CTA.
5. **Stage 5 — Monetization Hygiene, Cue Markup & Companion Description:**
   - Run the **Monetization Lexicon Pass**: replace any self-harm with `self-delete*` (or `meet his/her end` for voluntary sacrifice), sex with `getting naughty` / `sleep together`, sexual assault with `abused` / `take advantage of`, street drugs with `illegal substances`, and strip all profanity and TikTok algospeak (`unalive`, `grape`, etc.).
   - Verify inline editor cues: `[CHAPTER CARD: ...]`, `[TAG: FirstName]` (first appearance only), `[COMMENTARY]` / `[SPOTTER]`, `[CENSOR: B&W]` (on graphic violence beats), and `[END CARD: 10.0s]` + Ra CTA (~10–14 words finishing ~4 s before end).
   - Draft the **companion 1-sentence YouTube description** (`23–35 words`, `135–185 chars`, spoiler-free premise hook, zero hashtags, zero piracy keywords per `G1.8`).
6. **Stage 6 — Read-Through Revision & Mandatory Gate 1 + 12-Point Audit (`SCRIPT_NOTES.md` / `EDIT_PLAN.md`):**
   - Run full `COPYRIGHT_SAFETY.md` **Gate 1 checklist (`G1.1–G1.8`)** logging exact line numbers/timestamps for every commentary beat. Any `FAIL` blocks delivery.
   - Score the script on the **12-Point Rubric** below (ship only **`>= 10/12`** with **zero Gate 1 FAILs**).

### 10.3 Recommended Output & Inline Markup Format
```text
SCRIPT METADATA
- Film / Series: <Official Title> (<YYYY>) | Format: Standard Film / TV Season
- Target Runtime: <MM:SS> | Word Count: <N> words (@ ~220 WPM)
- Transformative Thesis: <1-2 sentences>
- Recurring Cast (<N> names): <FirstName (Role), ...>
- Commentary Beats: <N> total (<N> analytical + <N> Spotter; 1 per ~<X>s)

[INTRO TITLE CARD: Official Title (YYYY) @ 0.5-4.0s | WATERMARK OFF 0-75s]
<Slugline sentence 1 + immediate world/protagonist launch + embedded thesis frame...>
... former mechanic [TAG: Hig] lives with his dog ...

[CHAPTER CARD: I — Short Title (2.5s, no narration over it)]
[COMMENTARY] <1-2 sentence thesis/craft turn bridging into Act 2...>
...
[SPOTTER] [PAUSE 0.3s] <Verified on-screen dry-humor + craft insight, 2-3 punchy sentences.> [PAUSE 0.3s]
...
[CENSOR: B&W] <Graphic violence beat written in clinical verbs...>
...

[END CARD: 10.0s solid black]
<Ra Movie Recaps custom 10-14 word CTA finishing ~4s before end.>

COMPANION DESCRIPTION (1-Sentence Movie Recaps Standard)
<23-35 word single-sentence spoiler-free premise hook. Zero hashtags. Zero piracy words.>

## Copyright Gate 1 (PASS / FAIL / N/A per G1.1-G1.8 + commentary line/time index)
```

### 10.4 The 12-Point `ra-longform-scriptwriter` Quality Rubric (Ship Only >= 10/12 + Zero Gate 1 FAILs)
1. **Zero-drag slugline opening:** Opens immediately (`<= 0.5 s`) on location/era/time anchor + concrete situation; zero greeting, zero spoken movie title, first character named within first ~15 s; **the title's premise is visibly happening by ~1:00**, with no backstory block or >20 s one-room talk before it (§4.2.1).
2. **Word budget & WPM discipline:** Hits target word count for runtime (`~215–225 WPM` -> `~3,100–3,500w` for 15m film); no dead-air pauses `>= 1.0 s`.
3. **Present-tense integrity:** Primary timeline stays strictly present tense; past tense appears only inside cleanly bracketed flashbacks (`A flashback shows...` -> `In the present, ...`) or true-story epilogues.
4. **Causal sentence architecture:** 65%+ of narration sentences are `12–22 words` (median `~16w`), chaining concrete beats via `", but "`, `", so "`, `", which "`, `before/after + -ing`, and zero `"in order to"` bloat.
5. **Transition signposting:** 35–45% of sentences open with clear temporal/spatial/contrast anchors (`When`, `After`, `Meanwhile`, `Later`, `Suddenly`, `At [Place]`, `However`) so 6.5:1 compression never disorients viewers.
6. **100% indirect dialogue compression:** Zero `orig` audio clips, near-zero direct quotes (short written notes only), dialogue distilled via active reporting verbs (`tells`, `asks`, `explains`, `reveals`, `refuses`).
7. **Visual-cut density:** Every narration sentence encodes 2–3 filmable physical actions/expressions to support `~1.5 s` hard cuts (`~6 words/shot`); zero multi-sentence abstract stalls.
8. **Cast economy & tag cues:** Standard film uses `8–16` recurring names (~75% introduced in Act 1 via `[Role] [TAG: FirstName]`); minor extras stay unnamed.
9. **Monetization-safe lexicon:** Clean clinical action verbs (zero TikTok algospeak), zero profanity, strict euphemisms (`self-delete*`, `getting naughty`, `illegal substances`, `abused/take advantage of`), and `[CENSOR: B&W]` markers on gore.
10. **Transformative thesis & Gate 1 commentary density (`HARD GATE`):** Clear thesis in intro, at 3–4 `[CHAPTER CARD]` act turns, and in the ending; >=1 commentary/analysis beat every ~60 s; 3–5 verified on-screen Spotter beats (never joke-bloated); selective scene-skipping (`G1.1–G1.5`).
11. **Clean epilogue & Ra end-card CTA:** Resolves surviving character threads (epilogue time jump or closing sting), followed by Ra Movie Recaps' original CTA (never Movie Recaps' verbatim line).
12. **Packaging & non-redundancy alignment:** Companion description is 1 clean sentence (`23–35w`, zero hashtags, zero piracy keywords per `G1.8`), and opening 60 s complements rather than parrots `movie-recaps-longform` titles reference and `movie-recaps-longform`.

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

*(Remaining ranks `#21`–`#50` span 277,688 down to 209,490 views, including `#47 xUUUTqK42pM` at 31,567 views/day, `#40 PIxIb4bjHD4` at 20,862 views/day, `#49 DI44arkecVY` at 16,634 views/day [39m 03s, 8,795w], and `#38 FEtvwVWaGgI` [manual caption calibration video]. Full 50-video transcripts are stored in [movierecapsofficial-recent-top-50.txt](../../../../niches/movie-recaps/research/scripts/movierecapsofficial-recent-top-50.txt).)*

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
