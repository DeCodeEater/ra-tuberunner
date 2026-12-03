# Title System Research & Skill Blueprint: Yandou Stories (烟斗侃故事)

> Part of the `movie-recaps-shorts` playbook. Precedence: copyright rules (the 5-second rule applies to Shorts) > the channel's brand file (Ra: `brand/short-form.md`) > this file.

> **How to read this file:** Gemini wrote it (2026-12-03) as a blueprint for a separate Yandou Shorts title skill. This file now *is* that content, as the titles reference of the `movie-recaps-shorts` playbook. Wherever it proposes `ra-shorts-title-style`, read "this playbook's titles reference".

**Channel:** https://www.youtube.com/@Yandou-stories
**Audience:** Claude Code agents creating a dedicated Yandou Shorts title skill (e.g. `.agents/skills/ra-shorts-title-style/SKILL.md`) and updating `.agents/skills/movie-recaps-shorts/references/scripts.md` §11.
**Scope:** Full title reverse-engineering (structure, length, archetypes, casing, punctuation, hashtags, POV, tense, IP naming, chronological evolution, performance lifts, and title-description-hook-thumbnail division of labor). Visual editing and thumbnail forensics are covered separately in [visual-editing.md](visual-editing.md); script narration craft is in [scripts.md](scripts.md).

---

## 1. Corpus, Methodology & Caveats

### Data Sources
- **Full Shorts catalog:** All **135 Shorts** uploaded between **2026-04-13** and **2026-12-02** (90,146,020 total views; 3,052 to 13,463,046 views per Short; median 87,000), sourced from `.cache/videos/yandou-stories_shorts_catalog.json` (fetched 2026-12-02) and reconciled with exact view counts/dates from per-video metadata caches.
- **Title-to-script corpus:** **50 most-viewed Shorts** paired with full transcripts, durations, and upload dates in `niches/movie-recaps/research/scripts/yandou-stories-top-50.txt` and `.cache/videos/<id>.json`.
- **Title-to-thumbnail corpus:** **10 audited Shorts** (top 5 most watched + 5 most recent) cross-referenced with [visual-editing.md](visual-editing.md) and `niches/movie-recaps/research/videos/yandou-stories/manifest.json`.
- **Deep metadata/description/tag probe:** Live `yt-dlp` metadata inspection (descriptions, backend tags, upload dates, likes, views) on **10 era-boundary videos** (`r001`, `r002`, `r003`, `r004`, `r008`, `r015`, `r016`, `r035`, `r100`, `r135`).
- **Long-form tab check (`/videos`):** All **5 long-form uploads** scanned separately (252 to 1,500 views; 15m–19m) to confirm Yandou is a Shorts-first channel.
- **Raw reproducible analysis files:** `C:\Users\idris\.gemini\antigravity\brain\c4a82ee3-cac2-4726-94d7-f5138f7fd348\scratch\` (`yandou_title_forensics.json`, `era_probe.json`, `top50_title_script_pairs.txt`, `full_yandou_title_analysis.py`, `deep_dive_patterns.py`, `extra_checks.py`, `verify_numbers.py`).

### Methodological Controls & Confidence Labels
- **Confidence labels:** `[measured]` = exact counts/metrics computed from scripts; `[observed]` = verified by reading all 135 titles, 50 scripts, and 10 descriptions; `[inferred]` = causal or strategic interpretation.
- **Controlling for upload age:** Ranks `r001`–`r004` were uploaded 0–8 days before measurement (`2026-11-24` to `2026-12-02`; for example, `r001` jumped from 302 views to 160,428 views in 14 hours). All performance-lift comparisons therefore control on **Modern Mature (`r005`–`r080`, n=76, uploaded 2026-08-14 to 2026-11-22)** and **Era 4 Mature (`r005`–`r015`, n=11, uploaded 2026-10-21 to 2026-11-22)**.
- **Controlling for channel growth:** Channel subscriber authority grew dramatically from April to November 2026. Era-over-era view gains reflect both accumulated channel authority and title craft `[inferred]`. Feature lifts in Section 6 are computed strictly **within `MODERN_MATURE_76`** to strip out early-channel confounding.

---

## 2. Executive Summary: The Yandou Title Philosophy

Yandou treats a Shorts title as a **6-word movie-poster tagline**, never a plot summary `[measured + observed]`.

In contrast to long-form recap channels like Movie Recaps (`@movierecapsofficial`), which compress an entire film into a 14-word (`~78`-char) descriptive logline, Yandou's mature Shorts titles average **6 to 7 words (`31`–`35` core characters)**, omit all plot mechanics, name zero movies (`0/135`), avoid pop-culture IP proper nouns on all 18 viral 1M+ hits (`0/18`), and since **2026-10-21** use **zero hashtags anywhere** (title, description, or backend tags).

### Side-by-Side Comparison: Yandou Shorts vs. Movie Recaps Long-Form `[measured]`

| Property | Yandou Shorts (Modern 80: `r01–r80`) | Yandou Shorts (Era 4 Mature: `r05–r15`) | Yandou Shorts (All-Time Viral 1M+, n=18) | Movie Recaps Long-Form (1,215 videos) |
|---|---|---|---|---|
| **Role of title** | Movie-poster tagline / power frame | Clean tagline (zero hashtags) | High-tension trope / mismatch / rule | One-sentence full-plot logline |
| **Core words (min / med / p90 / max)** | 3 / **6.5** / 9.0 / 11 | 3 / **6.0** / 6.0 / 9 | 5 / **6.5** / 9.6 / 11 | 4 / **14.0** / 17.0 / 22 |
| **Core chars (min / med / p90 / max)** | 17 / **34.0** / 45.1 / 54 | 20 / **31.0** / 39.0 / 46 | 26 / **34.0** / 48.9 / 56 | 27 / **78.0** / 94.0 / 100 |
| **Beat count (1 / 2 / 3+)** | **69.7%** / 27.6% / 2.6% *(mature 76)* | **90.9%** / 9.1% / 0% | **66.7%** / 27.8% / 5.6% | ~100% single flowing clause |
| **Title Case share** | **95.0%** (76/80) | **72.7%** (testing Sentence / ALL CAPS) | **100.0%** (18/18) | **99.8%** (100% Top/Recent) |
| **Hashtags in title** | 81.2% *(100% Era 3 -> 0% Era 4)* | **0.0%** (0/11) | 83.3% *(legacy)* / 3 Era 4 hits at 0% | **0.0%** |
| **Film title in YouTube title** | **0.0%** (0/80) | **0.0%** (0/11) | **0.0%** (0/18) | 0.3% (4/1,215) |
| **Pop-culture IP name in title** | 8.8% (7/80) | 9.1% (1/11) | **0.0%** (0/18) | ~0% (role-only) |
| **Question marks (`?`)** | 2.5% (2/80) | **0.0%** | **0.0%** (0/18) | 0.0% |
| **Exclamation marks (`!`)** | **0.0%** | **0.0%** | **0.0%** (0/18) | ~0.2% |
| **Colons (`:`)** | **0.0%** | **0.0%** | **0.0%** (0/18) | 0.0% |
| **Commas (`,`)** | 3.8% (3/80) | 0.0% *(1 in `r02`)* | 11.1% (2/18) | 23.7% (28% Recent) |
| **Median views** | 201,700 | **643,000** | 3,959,624 | 417,000 |

**Critical skill-boundary rule for Claude:** Agents must NEVER let `movie-recaps-longform` titles reference bleed into Yandou Shorts (no 14-word plot summaries, no `Unaware That...` / `Only to Discover...` / `In Future,...` clauses). Conversely, Yandou's 6-word taglines are optimized for the Shorts vertical feed and should not replace Movie Recaps loglines on 16:9 long-form videos.

---

## 3. Channel Evolution Across 4 Distinct Eras (Apr–Dec 2026) `[measured]`

Yandou's title craft did not start polished. Across 135 Shorts, the channel evolved through four sharply bounded phases. Views are heavily concentrated: **18 viral 1M+ Shorts (13.3% of uploads) generate 70.58M views (78.3% of the channel's 90.15M total)**, and **Eras 3–4 (59.3% of uploads) generate 78.4% of all views**.

| Era | Upload Ranks | Date Window | n | Median Views | Mean Views | 500K+ Rate | 1M+ Rate | Med Words / Chars (Core) | Title Case | Title Hashtags | Trailing Period |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Era 1: Early Literal Plot** | `r106–r135` | Apr 13 – ~Jun 2026 | 30 | 27,500 | 66,411 | 3.3% (1) | **0.0%** (0) | 9.5w / 51.5c (p90: 73c) | 33.3% (10/30) | **100%** (bloated `#drama #fyp`) | 60.0% |
| **Era 2: Experimental Transition** | `r081–r105` | ~Jun – Aug 12, 2026 | 25 | 30,000 | 697,536 | 12.0% (3) | **8.0%** (2) | 8.0w / 43.0c (p90: 57c) | 36.0% (9/25) | **100%** (`#shorts #4k` std) | 72.0% |
| **Era 3: Standardized Trailer-Copy** | `r016–r080` | Aug 14 – Oct 19, 2026 | 65 | **183,870** | 872,975 | 29.2% (19) | **20.0%** (13) | 7.0w / 35.0c (p90: 45c) | **100.0%** (65/65) | **100%** (`#movie...` + `#action`) | **96.9%** (63/65) |
| **Era 4: Clean Zero-Hashtag (All)** | `r001–r015` | Oct 21 – Dec 2, 2026 | 15 | **581,374** | 931,458 | 53.3% (8) | **20.0%** (3) | 6.0w / 31.0c (p90: 48c) | 73.3% (11/15) | **0.0%** (0/15) | **40.0%** (6/15) |
| **Era 4 Mature (Excl. <10d)** | `r005–r015` | Oct 21 – Nov 22, 2026 | 11 | **643,000** | **1,211,183** | **72.7%** (8) | **27.3%** (3) | **6.0w / 31.0c** (p90: 39c) | 72.7% (8/11) | **0.0%** (0/11) | 27.3% (3/11) |

### Key Era Shifts Claude Must Encode

1. **Era 1 -> Era 3 Length Compression (`51.5c` -> `35.0c` -> `31.0c`):**
   - Era 1 read like translated Douyin/Chinese recap plot summaries in Sentence case: *"The repairman drilled a hole in his spine and nailed in a socket."* (23K), *"Dad fed his son to the Beast King, not knowing his butt was packed with bombs."* (6.6K), *"Rich lady shaved the girl bald, yet still couldn't stop her son from falling for her."* (39K). **0 of 30 hit 1M.** The lone standout (`r131 Human. Amphibian. Airborne. She's all three.`, 974K) foreshadowed staccato tagline copy.
   - Era 2 tested questions (`What kind of monkey...?` 9.8K; `What if a stranger...?` 5.6K), ellipses, and staccato triads—striking gold on `r100 Instant Freeze. Instant Regeneration. No Escape.` (**13.46M**, #1 all-time) and `r096 Only 11 Days Left… And Earth's Fate Rests on 5 Students.` (**1.58M**).
   - Starting **2026-08-14 (`r080`)**, Yandou locked into a daily upload rhythm and **100% strict Title Case trailer copy** (65 consecutive uploads, `r080–r016`), cutting median length to 7 words / 35 chars and multiplying median views by **6.7x** (27.5K -> 184K, with 13 hits >= 1M).

2. **The 2026-10-21 Zero-Hashtag Pivot (`r015` onward) `[measured]`:**
   - Through `r016` (`2026-10-19`), 120 of 120 uploads carried trailing hashtags (evolving from `#drama #fyp #foryou #shortvideo` -> `#movie #film #movieclips #shorts #4k` [66x] -> `#movie #film #movieclips #action #shorts #4k` [24x]).
   - Starting **`2026-10-21` (`r015`: `The Sword Chose Him. The World Wants Him Dead.`, 3.03M views)**, Yandou **completely eliminated hashtags everywhere**:
     - **0/15** titles in Era 4 have hashtags.
     - **0/6** probed Era 4 descriptions have hashtags (`r001`, `r002`, `r003`, `r004`, `r008`, `r015`).
     - **0/10** probed videos across all eras use YouTube backend `tags` (`Tags: []`).
   - Dropping hashtags caused **zero distribution penalty**—mature Era 4 achieved a **72.7% 500K+ hit rate**, **643K median views**, and the channel's #2 all-time Short (`r008 Don't Touch the Cursed Treasure`, **5.45M views**). Visually, removing the ~38-char `#movie #film #movieclips #shorts #4k` tail keeps the mobile Shorts overlay to a clean single line `[inferred]`.

3. **Why Trailing Periods Dropped From 96.9% to 40.0% in Era 4 `[measured + inferred]`:**
   - In Era 3, **63 of 65 (96.9%)** core titles ended with a period because the period functioned as a visual separator before `#movie #film...` (`The Dragon Has Awakened.#movie...`).
   - Once hashtags disappeared in Era 4 (`r001–r015`), a crisp structural split immediately emerged:
     - **Single-beat Title Case / ALL CAPS titles (`n=10`):** **9 of 10 DROP the trailing period** (e.g., `Don't Touch the Cursed Treasure`, `The Ocean Is His Weapon`, `He Wasn't a Nobody After All`, `One Man vs. Wolverine & Sabretooth`). Only `r001` (`The God Who Got His Eye Stolen.`) retained it.
     - **Multi-beat (2-sentence) or Sentence-case titles (`n=5`):** **5 of 5 (100%) KEEP the trailing period** for rhythmic symmetry (`The Sword Chose Him. The World Wants Him Dead.`, `God picked him to save us. He refused.`, `Never trust strangers in the wasteland.`).

4. **Long-Form `/videos` Tab (Out-of-Lane Experiments) `[measured]`:**
   - Yandou has only **5 long-form videos** (`15m47s`–`19m14s`, 252 to 1,500 views). Their titles drift toward longer plot-summary phrasing (9–17 words, 46–95 chars, mixed casing, inconsistent `#movie #film` tags; one even left `#shorts` on a 16-minute video). Exclude them from the Shorts title skill.

---

## 4. The 4-Layer Non-Redundant Packaging System `[measured + observed]`

A major finding of this audit is that Yandou **never duplicates the opening narration hook in the title**. Instead, four layers divide the job cleanly:

| Layer | Job in the Shorts Feed | Yandou Specification `[measured + observed]` |
|---|---|---|
| **1. Visual Thumbnail / Opening Frame** | Stops the scroll visually (shocked face or glowing spectacle) | Raw in-video 1:1 frame (median 35% into video), warm palette, zero added graphic text ([visual-editing.md](visual-editing.md)) |
| **2. Title** | Supplies the **macro frame, power asymmetry, forbidden rule, or trope** in ~0.5s of reading | **5–8 words (`26`–`45` chars)**, Title Case, zero movie name, zero hashtags, zero ending spoilers |
| **3. Spoken Opening Hook (0–5s) + Captions** | Drops straight **mid-action** into a specific visceral moment | Concrete micro-action (`"The king plunged his hand into the rebel's chest..."`), fast 210 wpm delivery |
| **4. Video Description** | Handles **100% of SEO, film identification, and plot summary** | Exact 2-part template: Line 1 = `<Exact Film Title> (<Year>)`; Line 2 = 2–4 sentence plain synopsis; zero hashtags, zero backend tags |

### Proof of Non-Redundancy: Title-to-Script Lexical Overlap (Top 50 Paired Transcripts) `[measured]`
- **Median content-word overlap between core title and opening hook (first 3 sentences):** **15.5%** (mean 20.0%).
- **Titles sharing ZERO content words with the opening hook:** **24 of 50 (48.0%)**.
- **Titles sharing >=60% content words with the opening hook:** **only 2 of 50 (4.0%)** (`Instant Freeze. Instant Regeneration. No Escape.` and `Never Touch the Golden Bow in the Desert.`, both of which compress the opening rule rather than repeating the sentence).
- **Median content-word overlap with the entire transcript:** **50.0%** (mean 51.4%)—meaning half of Yandou's title vocabulary consists of **meta-framing trope words** (`Wrong`, `Nobody`, `Betrayed`, `vs.`, `No Escape`, `No Retreat`, `Wanted Him Dead`, `Had Other Plans`) that never appear verbatim in the narration.

### Title-to-Hook Examples (How Yandou Abstracts a Scene Into a Tagline) `[observed]`

| Video (Views) | Title (Macro Frame) | Actual Opening Hook (Micro Action) | What the Title Does |
|---|---|---|---|
| `zMpEnMNVpWY` (13.46M) | `Instant Freeze. Instant Regeneration. No Escape.` | *"Turns out that ice blade is insanely powerful. Anything it touches freezes instantly."* | Distills 2 monster abilities from the first 40s + lethal verdict |
| `Rb0eNLLTfHk` (5.45M) | `Don't Touch the Cursed Treasure` | *"This boy found a human-shaped lump of gold in a puddle, so he immediately grabbed a stick..."* | Turns Beat 1's mistake into a direct 2nd-person warning |
| `QZp6hNHhMUs` (4.94M) | `They Messed With the Wrong Robot.` | *"Chitti's mission was to find the human disguised as a robot. He grabbed a machete..."* | Ignores opening disguise plot; sells the FAFO army-vs-robot payoff |
| `lXpsm9pUdS0` (4.60M) | `For an Elf, 20 Years Is Nothing. But for a Dwarf...` | *"This is an ancient ritual designed by the dwarves' creator god. It's a brutal test of endurance."* | Lifts the **55% emotional reveal line** verbatim and clips it with `...` |
| `GeOqagyAb7c` (4.07M) | `One Man vs. a King's Army.` | *"The king plunged his hand into the rebel's chest, then brutally ripped out the man's soul."* | Abstracts a brutal sci-fi confrontation into pure 1-vs-army odds |
| `dsxkZQ5YeSI` (2.30M) | `The Hero Just Met His Real Father.` | *"This was the most desperate moment Homelander had ever experienced."* | Hides IP names (`Homelander`, `Soldier Boy`) behind universal archetypes |
| `PdLdxgfCR6s` (3.03M) | `The Sword Chose Him. The World Wants Him Dead.` | *"The wizard Merlin spent his entire life using the wizard king's staff to forge a holy sword..."* | Compresses the whole act into `[Gift]. [Manhunt].` |

### Verified Description Format (Probed Across Eras 2–4) `[measured]`
Every probed post-Era-1 video (`r100`, `r035`, `r016`, `r015`, `r008`, `r004`, `r003`, `r002`, `r001` — 9/9) follows the identical 2-block structure:
```text
<Exact Official Movie/Show Title> (<Release Year>)
<2 to 4 plain sentences summarizing the segment or premise. No hashtags, no CTAs, no emojis.>
```
Example (`r008`, 5.45M views):
```text
The Chronicles of Narnia: The Voyage of the Dawn Treader (2010)
Two brothers find cursed gold, and the younger's greed triggers a dark spell. Unable to break it, he is finally saved and restored by a mighty lion's roar.
```

### Title-to-Thumbnail Pairing (10 Audited Shorts) `[observed]`
Cross-referencing the 10 videos in `niches/movie-recaps/research/videos/yandou-stories/` with [visual-editing.md](visual-editing.md):
- **Shocked close-up face (`6/10`) + Warning / Twist / Matchup title:** `Rb0eNLLTfHk` (shocked face + `Don't Touch the Cursed Treasure`), `lmNMlPZL30U` (panicked face + `He Thought It Was Over, Then the Ground Split Open`), `xHmVO7kNM3E` (intense face + `One Man vs. Wolverine & Sabretooth`). The thumbnail provides human emotion; the title provides the reason.
- **Glowing spectacle / army / deity (`4/10`) + Scale / FAFO / Mythic title:** `QZp6hNHhMUs` (robot army + `They Messed With the Wrong Robot.`), `rGx1H6Fm_6g` (golden backlit deity + `Never Touch the Golden Bow in the Desert.`), `dA4uCvZeSP4` (lone figure before wall of fire + `God picked him to save us. He refused.`). The thumbnail validates visual budget; the title supplies narrative tension.

---

## 5. Complete Archetype Taxonomy & Performance Benchmarks `[measured]`

Every one of the 135 Shorts was manually classified into Yandou's 9 native archetypes (audited 100% by eye). Below are the exact distributions and performance metrics across **All 135** and the era/age-controlled **Modern Mature 76 (`r005`–`r080`)**:

| Archetype | All 135 (n / % / Med Views) | Modern Mature 76 (n / %) | Modern Mature Med Views | Modern Mature Mean Views | Modern Mature 1M+ Rate | Med Words / Chars | Status for Skill |
|---|---|---|---|---|---|---|---|
| **1. Imperative / Prohibition Warning** | 8 / 5.9% / 506K | 5 / 6.6% | **2,922,943** | **2,797,195** | **60.0%** (3/5) | 7.0w / 39.0c | **Tier 1 (Highest Hit Rate)** |
| **2. Wrong Target / FAFO** | 4 / 3.0% / 2.30M | 4 / 5.3% | **2,303,730** | **2,439,175** | **50.0%** (2/4) | 6.0w / 33.0c | **Tier 1 (Highest Hit Rate)** |
| **3. Asymmetric Matchup (`vs.`)** | 17 / 12.6% / 171K | 16 / 21.1% | 177,467 | **1,220,712** | **25.0%** (4/16) | 6.0w / 31.5c | **Tier 1 (Core Workhorse)** |
| **4. Two-Beat Contrast / Escalation** | 32 / 23.7% / 54K | 18 / 23.7% | 228,220 | 757,369 | **16.7%** (3/18) | 8.0w / 41.0c | **Tier 1 (Core Workhorse)** |
| **5. Ominous Single Hook / Mythic Event** | 36 / 26.7% / 133K | 27 / 35.5% | 147,000 | 470,387 | **14.8%** (4/27) | 6.0w / 31.0c | **Tier 1 (Volume Workhorse)** |
| **6. Three-Beat Staccato Chain** | 5 / 3.7% / 43K | 2 / 2.6% | 31,500 | 31,500 | 0% *(13.5M in Era 2; 974K Era 1)* | 6.0w / 44.0c | **Tier 2 (High-Ceiling Specialist)** |
| **7. Countdown / Lethal Condition** | 5 / 3.7% / 32K | 3 / 3.9% | 9,000 | 28,900 | 0% *(1.58M in Era 2)* | 8.0w / 38.0c | **Tier 2 (Niche Specialist)** |
| **8. Question / Wordplay Hook** | 5 / 3.7% / 9.8K | 1 / 1.3% | 309,558 | 309,558 | **0.0%** (0/5 all-time) | 7.0w / 43.0c | **Retire / Avoid** |
| **9. Literal Plot Sentence** | 23 / 17.0% / 27K | 0 / 0.0% | n/a | n/a | **0.0%** (0/23 all-time) | 11.0w / 54.0c | **Banned (Era 1 Relic)** |

### Detailed Craft Breakdown of Each Active Archetype

#### Archetype 1: Imperative / Prohibition Warning (60% Modern Mature 1M+ Rate)
- **Formulas:**
  - `Don't [Touch / Move / ...] the [Cursed / Forbidden Noun]`
  - `Never [Touch / Trust] [Specific Object or Group] in [Setting]`
  - `You Can't [Kill / Stop / Escape] a [Monster] Like That`
- **Why it wins:** Speaks directly to the viewer (`2nd person / imperative` is the #1 POV by median views at 724K and 42.9% 1M+ rate), creating instant dramatic irony because the viewer knows the character on screen is about to break the rule `[inferred]`.
- **Corpus winners vs. weak attempts:**
  - Winners: `Don't Touch the Cursed Treasure` (5.45M), `Never Touch the Golden Bow in the Desert.` (4.60M), `You Can't Kill a Dragon Like That.` (2.92M), `Never trust strangers in the wasteland.` (724K).
  - Weak attempts: `Don't Feed The Bug.` (6K — trivial stakes), `Don't Move or They'll See You.` (19K — generic horror cliché), `Don't cheer for something you can't control` (29K — abstract moralizing, no concrete noun).
- **Rule:** Must anchor the prohibition to a **tangible, dangerous object, creature, or hostile place** (`Cursed Treasure`, `Golden Bow in the Desert`, `Dragon`, `wasteland`).

#### Archetype 2: Wrong Target / FAFO (50% Modern Mature 1M+ Rate)
- **Formula:** `[Aggressor(s)] [Messed With / Picked a Fight With / Betrayed / Woke] the Wrong [Hidden-Power Target]`
- **Why it wins:** Promises instant **underdog vengeance / power-reveal gratification** in 5–8 words without spoiling *how* the retaliation happens `[inferred]`.
- **Corpus examples (all 4 in catalog):**
  - `They Messed With the Wrong Robot.` (4.94M, 6w/33c)
  - `Cops Picked a Fight With the Wrong Guy.` (4.27M, 8w/39c)
  - `The King Betrayed the Wrong Hero.` (335K, 6w/33c)
  - `They Woke the Wrong Dragon.` (206K, 5w/27c)
- **Rule:** Notice the strongest contrast pairs an **arrogant authority or mob** (`They`, `Cops`, `The King`) against a **deceptively ordinary or sleeping noun** (`Robot`, `Guy`, `Hero`, `Dragon`). Never overuse consecutively (all 4 were spaced across separate weeks).

#### Archetype 3: Asymmetric Matchup (`vs.`) (25% Modern Mature 1M+ Rate; 4 Hits >= 3.9M)
- **Formulas:**
  - `One [Humble Underdog] vs. [Cosmic / Overwhelming Scale]`
  - `[Small Number] [Defenders] vs. [Huge Number]. [2-Word Defiance Tag].`
  - `[Weak Class] vs. [God-Tier Entity]`
- **What separates the 4M+ hits from the 45K–170K middle `[observed]`:**
  - **4M+ hits (all 6 words, 26–32 chars, extreme 1-vs-infinity gap):**
    - `300 Men vs. 300,000. No Retreat.` (4.20M)
    - `One Man vs. a King's Army.` (4.07M)
    - `One Man vs. an Entire Planet.` (4.00M)
    - `One Kid vs. the Entire Pantheon.` (3.92M)
  - **Strong mid-high (600K–934K, clean stark contrast):** `Mortals vs. a God.` (934K), `One Man vs. Wolverine & Sabretooth` (643K), `One Regular Guy vs. A Superhero` (608K).
  - **Weaker mid (45K–184K):** Parity matchups (`The Strongest Warrior vs. the True King.` 184K), group-vs-1 (`U.S. Soldiers vs. an Unstoppable Machine.` 171K), powered-left side (`One Demigod vs. a Tyrant's Army.` 169K — less underdog gap than `One Kid`), cluttered compound right side (`A Blind Man vs. a King and Three Lions.` 45K), cliché (`Princess vs. Dragon.` 87K), or sports-debate tag (`Who You Got?` 162K).
- **Rules:**
  - Always spell **`vs.` lowercase with a period** (16/16 in Modern 80; 16/17 all-time).
  - Maximize the **power ratio**: strip the hero down (`One Man`, `One Kid`, `One Regular Guy`, `Mortals`) and inflate the threat (`a King's Army`, `an Entire Planet`, `the Entire Pantheon`, `a God`).
  - Keep it **4–6 words (`18`–`34` chars)**; never stack compound `and` lists on the right side.

#### Archetype 4: Two-Beat Contrast / Escalation (23.7% Modern Mature Share; 4 Sub-Blueprints)
- **Sub-blueprint 4A — Gift/Destiny vs. Manhunt (`[Higher Force] [Act]. [Hostile Force] Wanted Him [Dead/Gone].`):**
  - `The Sword Chose Him. The World Wants Him Dead.` (3.03M — note the past->present tense shift for immediacy)
  - `The Gods Had a Son. Monsters Wanted Him Dead.` (2.63M)
  - `He Gave Them Everything. They Wanted Him Gone.` (538K)
  - `Satan Tried to Claim Him. He Had Another Plan.` (197K)
  - `God picked him to save us. He refused.` (69K, recent)
- **Sub-blueprint 4B — Perspective / Reveal Cliffhanger (`For an [X], [Fact]. But for a [Y]...`):**
  - `For an Elf, 20 Years Is Nothing. But for a Dwarf...` (4.60M — pulls the emotional reveal from 55% into the script and cuts off before the punchline with `...`).
- **Sub-blueprint 4C — Origin-to-Turn Pivot (`[Past State/Action]. Then [Sudden Escalation].`):**
  - `He Was a Nobody. Then He Pulled Excalibur.` (840K)
  - `He Thought It Was Over, Then the Ground Split Open` (416K in 3 days)
  - `We Shot an Alien. Then Earth Started Dying.` (388K)
  - *Avoid:* Revealing a mundane/IP punchline (`He Was a Nobody. Now He's Ant-Man.` 38K) or low-threat escalation (`Then He Had a Wolf.` 22K).
- **Sub-blueprint 4D — Parallel Antithesis Couplet (Mirrored Fragments):**
  - `One Deal. One Deadly Mistake.` (453K), `He Didn't Want Gold. He Wanted Blood.` (306K), `Forbidden Love. Deadly Consequence.` (259K), `Raised by a Robot. Hunted by a Monster.` (171K).
- **Length rule for Archetype 4:** Two-beat titles naturally run **7–11 words (`35`–`51` chars)**—the **only** archetype where 46–54 chars consistently succeeds—provided Beat 1 and Beat 2 are each <=5 words and starkly opposed.

#### Archetype 5: Ominous Single Hook / Mythic Event (35.5% Modern Mature Volume Workhorse)
Breaks into **5 reusable micro-templates**:
- **5A — Scale / Severity Comparison (`A [Threat] [Bigger/Worse] Than [Anchor] [Is Coming]`):**
  - `A Ship Bigger Than the Moon Is Coming.` (2.20M), `A Betrayal Worse Than the Curse.` (1.20M), `A Million-Man Army Is Coming for Noah.` (137K).
- **5B — Hidden Identity / Betrayal Reveal (`The [Role] Just [Truth]` / `He Wasn't a Nobody After All` / `The [X] Were Never...`):**
  - `The Hero Just Met His Real Father.` (2.30M), `He Wasn't a Nobody After All` (1.20M), `The Gods Were Never on Our Side.` (758K), `He went from god to nobody.` (226K), `She Wasn't Supposed to Be Here` (147K).
- **5C — Ultra-Short Power / Awakening Declaration (3–5 words):**
  - `HE BECAME INVINCIBLE` (822K), `The Ocean Is His Weapon` (581K), `He Became Something Terrifying.` (505K), `The Dragon Has Awakened.` (297K).
  - *Caution:* 3–4 word declarations reliably pull 100K–800K, but **0 of 9** titles <=4 words ever reached 1M+ because they lack a specific conflict hook.
- **5D — Forbidden Discovery / Weird Arrival (`He [Opened/Woke Up to/Hid] [Impossible Thing]`):**
  - `He Woke Up to a Broken World.` (772K), `He Opened a Door That Shouldn't Exist.` (380K), `The Desert Hid an Alien Weapon.` (297K).
- **5E — Compressed High-Concept Quirk (5–7 words):**
  - `A Rat Raised Four Ninjas.` (293K), `The God Who Got His Eye Stolen.` (160K in <24h), `The Worst Team Ever Assembled.` (129K).

#### Archetype 6: Three-Beat Staccato Fragment Chain (High-Ceiling Specialist)
- **Formula:** `[Attribute/Event 1]. [Attribute/Event 2]. [Lethal Verdict / Closer].`
- **Examples:**
  - `Instant Freeze. Instant Regeneration. No Escape.` (**13.46M**, #1 all-time, 6w/48c)
  - `Human. Amphibian. Airborne. She's all three.` (**974K**, Era 1 breakout, 6w/44c)
  - Underperformers: `Lost city. Sinking island. Insane escape.` (43K — generic travelogue adjectives), `He Walked in Naked. Everyone Laughed. Huge Mistake.` (36K — jokey), `One Train. One Revolution. No Way Off.` (27K — abstract).
- **Rule:** Use **only** when the monster or character has **2–3 distinct, concrete, visually demonstrable superpowers/rules** that build to an inescapable 2–3 word closer (`No Escape.`, `She's all three.`). Never use generic setting nouns.

#### Archetype 7: Countdown / Lethal Condition (Niche Specialist)
- **Examples:** `Only 11 Days Left… And Earth's Fate Rests on 5 Students.` (1.58M — strong global-stakes countdown + underdog ratio), `Only 4 Mechs Left to Save Us All.` (72K). Weak attempts: `One Wrong Move and You're Monkey Food.` (9K), `One Wrong Slice Opened the Gates of the Dead.` (5.7K).
- **Rule:** Works only when pairing an **explicit ticking deadline or tiny remaining count** with **planetary/existential stakes** (`Earth's Fate`, `Save Us All`).

---

## 6. Controlled Feature-Lift Analysis (`MODERN_MATURE_76`, `r005`–`r080`) `[measured]`

All comparisons below are restricted to mature Era 3–4 uploads (`n=76`, uploaded 2026-08-14 to 2026-11-22) to isolate title variables from early-channel growth and <10-day upload age.

### 6.1 Length Sweet Spot (Core Title, Excluding Hashtags)

| Word Bucket | n (% of 76) | Median Views | 1M+ Hits (Rate) | Char Bucket | n (% of 76) | Median Views | 1M+ Hits (Rate) |
|---|---|---|---|---|---|---|---|
| 3–4 words | 9 (11.8%) | 297,000 | **0 (0.0%)** | 17–25 chars | 8 (10.5%) | 295,229 | **0 (0.0%)** |
| **5–6 words** | **31 (40.8%)** | **293,458** | **8 (25.8%)** | **26–35 chars** | **36 (47.4%)** | **303,155** | **10 (27.8%)** |
| 7–8 words | 26 (34.2%) | 177,643 | 5 (19.2%) | 36–45 chars | 26 (34.2%) | 149,500 | 4 (15.4%) |
| 9–11 words | 10 (13.2%) | 121,062 | 3 (30.0%)* | 46–54 chars | 6 (7.9%) | 413,333 | 2 (33.3%)* |

*\*Note: Every 1M+ hit in the 9–11 word / 46–54 char band is a **2-beat contrast title** (`The Sword Chose Him. The World Wants Him Dead.`, `The Gods Had a Son. Monsters Wanted Him Dead.`, `For an Elf, 20 Years Is Nothing. But for a Dwarf...`). Zero single-clause titles >=9 words reached 1M+. Across all 135 uploads, **0 of 18 viral hits exceed 56 core chars** (hard cap).*

### 6.2 Beat Count, Tense & POV

| Dimension | Category | n (% of 76) | Median Views | 1M+ Hits (Rate) | Share of Viral 18 (Med Views) |
|---|---|---|---|---|---|
| **Beats** | **1 beat** | **53 (69.7%)** | **288,576** | 12 (22.6%) | **12/18 (66.7%)** |
| | 2 beats | 21 (27.6%) | 259,315 | 4 (19.0%) | 5/18 (27.8%) |
| | 3+ beats | 2 (2.6%) | 31,500 | 0 (0.0%) | 1/18 (5.6% — 13.5M Era 2) |
| **Tense** | Past | 36 (47.4%) | 201,700 | 5 (13.9%) | 6/18 (2.47M med) |
| | Verbless fragment (`vs.`, triads) | 23 (30.3%) | 183,870 | 5 (21.7%) | 6/18 (**4.04M med**) |
| | **Present / Imperative** | 15 (19.7%) | **297,000** | **5 (33.3%)** | 5/18 (**4.60M med**) |
| | Mixed Past -> Present | 2 (2.6%) | 1,535,596 | 1 (50.0%) | 1/18 (3.03M) |
| **POV** | **2nd-person / Imperative** | 7 (9.2%) | **724,000** | **3 (42.9%)** | — |
| | **Impersonal noun-only** | 35 (46.1%) | **259,315** | 8 (22.9%) | — |
| | 3rd-person pronoun (`He`/`She`/`They`) | 31 (40.8%) | 147,000 | 5 (16.1%) | — |
| | 1st-person (`We`/`Our`) | 3 (3.9%) | 387,552 | 0 (0.0%) | — |

### 6.3 Binary Feature Lifts (`MODERN_MATURE_76`)

| Feature | YES: n / Median / 1M+ | NO: n / Median | Practical Takeaway for Skill |
|---|---|---|---|
| **Core chars <= 35** | 44 / **296,876** / **10** | 32 / 171,240 | Primary length target for 1-beat titles |
| **Core words <= 6** | 40 / **295,105** / **8** | 36 / 177,644 | Tight compression wins (+66% median lift) |
| **No pop-culture IP proper name** | 69 / **288,576** / **16** | 7 / 162,000 (0 1M+) | **0 of 18 all-time viral hits contain an IP name** |
| **Zero hashtags (Era 4 mature)** | 11 / **643,000** / 3 | 65 / 183,870 | Hashtags are unnecessary; default to zero hashtags |
| **Contains `Dead`/`Deadly`/`Dying`/`Kill`** | 7 / **453,331** / 3 | 69 / 183,870 | Lethal stakes consistently lift CTR |
| **Contains `Nobody`** | 4 / **453,544** / 1 | 72 / 232,795 | Underdog-to-legend identity trope resonates strongly |
| **Contains `God`/`Gods`** | 3 / **933,531** / 1 | 73 / 197,125 | Mythic/divine scale fits core audience lane |

### 6.4 IP Proper-Name Nuance & Genre Confound Check `[measured + observed]`
- **Pop-culture IP names (`9/135` all-time, `7/76` modern mature):** Zero reached 1M+. Household mythic/combat icons still performed solidly when framed as an underdog spectacle (`He Was a Nobody. Then He Pulled Excalibur.` 840K; `One Man vs. Wolverine & Sabretooth` 643K; `He wanted to outdo Hulk… now look at him.` 354K), whereas naming superhero brands that either spoil the reveal or narrow curiosity underperformed (`He Was a Nobody. Now He's Ant-Man.` 38K; `Iron Man Arrived—Then It Got Worse.` 18K; `The giant stretched Mr. Fantastic like a noodle.` 16K). **Rule:** Default to **universal archetypes** (`The Hero`, `A Superhero`, `One Kid`, `The Dragon`); allow a household IP icon only when the matchup itself is the hook (`Wolverine & Sabretooth`) or the artifact is universally mythic (`Excalibur`).
- **Tone/genre confound (not protagonist gender):** Female-pronoun titles averaged lower in Modern 80 solely because 4 of them used **romance/domestic melodrama framing** (`She Gave Him Everything. He Called Her a COW.` 12K; `She Built a World Just to See Him Again.` 23K; `She Was the Prize. He Was a Barbarian.` 24K; `She Tried Everything. He Kept Coming.` 9.8K). Speculative/action female-lead titles performed normally (`Human. Amphibian. Airborne. She's all three.` 974K; `A Titan Mom vs. Godzilla.` 162K; `She Wasn't Supposed to Be Here` 147K; `She Brought Fire.` 117K). **Rule:** Always frame the title around **power, threat, mystery, or spectacle**—never domestic melodrama.

---

## 7. Formatting, Capitalization, Punctuation & Vocabulary Rules `[measured]`

### 7.1 Capitalization
- **Default: Clean Title Case** — **100.0% (65/65)** of Era 3 and **100.0% (18/18)** of all-time 1M+ viral hits use Title Case. Capitalize major words; keep short articles/prepositions/conjunctions (`a`, `an`, `the`, `in`, `on`, `of`, `to`, `for`, `with`, `from`, `vs.`) lowercase (capitalize the first word of every sentence/beat).
- **Controlled Era 4 variants (optional, use sparingly):**
  - *Sentence case:* Tested on 3/15 Era 4 titles (`Never trust strangers in the wasteland.` 724K; `God picked him to save us. He refused.` 69K; `Nobody knows what he's building.` 67K). Works for deadpan/chilling understatements; always ends with a period.
  - *Full-title ALL CAPS:* Tested once (`r009 HE BECAME INVINCIBLE`, 822K, 3 words). Reserve only for rare 2–4 word pure power declarations.
- **Single-word ALL CAPS emphasis:** **Banned.** Appeared only once in 135 videos (`He Called Her a COW.`, 12K) and clashed with the channel's deadpan trailer voice.

### 7.2 Punctuation Matrix

| Punctuation | Era 3 (`n=65`) | Era 4 (`n=15`) | Viral 18 | Exact Rule for Skill |
|---|---|---|---|---|
| **Trailing period (`.`)** | 96.9% *(tag divider)* | 40.0% *(1/10 1-beat TC; 5/5 2-beat/SC)* | 83.3% *(legacy)* | **Omit** on 1-beat Title Case (hashtag-free); **keep** on 2-beat/3-beat and Sentence case |
| **Internal period (`.`)** | 29.2% | 20.0% | 33.3% | Primary beat divider for 2-beat & 3-beat titles |
| **`vs.` (lowercase + period)** | 14/14 (100%) | 2/2 (100%) | 4/4 (100%) | Always `vs.` (never `VS`, `Vs`, or `vs` without period) |
| **Contractions (`Don't`, `Wasn't`, `Can't`)** | 16.9% | 33.3% | 27.8% (5/18) | **Encouraged** — preserves punchy spoken cadence |
| **Comma (`,`)** | 3.1% (2) | 6.7% (1) | 11.1% (2) | Rare (max 1); only for short lead-in clauses (`For an Elf, ...`) |
| **Ellipsis (`...`)** | 1.5% (1) | 0.0% | 11.1% (2) | Rare; only for mid-reveal cutoffs (`But for a Dwarf...`) |
| **Question mark (`?`)** | 3.1% (2) | 0.0% | **0.0%** | **Avoid** (0/18 viral; 5 question titles averaged 9.8K median) |
| **Exclamation mark (`!`)** | **0.0%** | **0.0%** | **0.0%** | **Never** |
| **Colon (`:`) / Brackets `[]` / Parens `()` / Quotes `""`** | **0.0%** | **0.0%** | **0.0%** | **Never** |
| **Em/en dash (`—`, `–`)** | 1.5% (1) | 0.0% | **0.0%** | **Avoid** (use a clean period between beats instead) |
| **Hashtags (`#...`)** | 100% | **0.0%** | — | **Zero in titles and descriptions** (Era 4 standard since 2026-10-21) |

### 7.3 High-Frequency Power Vocabulary (Modern 80 Core Titles) `[measured]`
- **Scale & matchup anchors:** `vs.` (16), `One` (15), `Man` (6), `Army` (5), `World` (4, med 429K), `Entire` (2, both 3.9M–4.0M), `God`/`Gods` (6 combined)
- **Mythic & monster nouns:** `Dragon` (5, med 206K), `King` (4), `Monster`/`Monsters` (3), `Hero` (2), `Robot` (2), `Alien` (2), `Weapon` (2), `Sword` (1, 3.03M), `Treasure` (1, 5.45M), `Pantheon` (1, 3.92M)
- **Stakes, negation & reversal words:** `Wrong` (6, med 270K), `Dead`/`Deadly` (7, med 453K), `Wanted` (4, med 421K), `Nobody` (4, med 453K), `Never` (3, med 758K), `Wasn't`/`Don't`/`Can't`/`Didn't` (contractions), `Woke` (3), `Betrayed`/`Betrayal` (2), `Coming` (2)

---

## 8. Anti-Patterns & Failure Analysis `[measured + observed]`

| Failure Mode | Real Underperforming Yandou Examples | Why It Fails | Modern Yandou Rewrite |
|---|---|---|---|
| **1. Literal Era-1 plot sentence** | *The repairman drilled a hole in his spine and nailed in a socket.* (23K) / *Dad fed his son to the Beast King, not knowing his butt was packed with bombs.* (6.6K) | Reads like a clunky translated scene caption (11–16 words); leaves no curiosity gap | `Never Trust a Back-Alley Surgeon` / `He Walked Straight Into the Beast's Mouth` |
| **2. Direct question hook** | *What kind of monkey can burrow underground?* (9.8K) / *What if a stranger asked you to save the world?* (5.6K) | Signals trivia/quiz tone instead of cinema stakes (0/5 hit 1M; 9.8K median) | `Bullets Don't Work on This Beast` / `A Stranger Handed Him Earth's Fate` |
| **3. Bloated title hashtags** | `... #movie #film #drama #shorts #4k #fyp #foryou #shortvideo #movieclips` (6.7K) | Visual clutter in Shorts UI; abandoned completely on 2026-10-21 | Zero hashtags in title or description |
| **4. Domestic / romance melodrama** | *She Gave Him Everything. He Called Her a COW.* (12K) / *She Built a World Just to See Him Again.* (23K) | Mismatched with Yandou's spectacle/action/mythology audience; `COW` spam breaks deadpan tone | Reframe around the supernatural power or threat, not relationship grievance |
| **5. Premature IP punchline** | *He Was a Nobody. Now He's Ant-Man.* (38K) / *Iron Man Arrived—Then It Got Worse.* (18K) | Spoils the transformation or narrows appeal to franchise fans (0/18 viral hits use IP names) | `He Was a Nobody. Then He Shrunk the World.` / `Their Strongest Hero Couldn't Stop It` |
| **6. Ultra-short vagueness (<=4 words)** | *She Brought Fire.* (117K) / *She Has Divine Protection.* (51K) / *Princess vs. Dragon.* (87K) | Too generic to trigger a 1M+ curiosity spike (0/9 titles <=4 words hit 1M+) | Add one concrete stakes/asymmetry noun: `One Princess vs. an Ancient Dragon` |
| **7. Cheesy / jokey phrasing** | *One Wrong Move and You're Monkey Food.* (9K) / *He Walked in Naked. Everyone Laughed. Huge Mistake.* (36K) | Comedy/slapstick undermines cinematic dread | Keep deadpan mythic register (`No Escape.`, `They Messed With the Wrong...`) |
| **8. Repeating Sentence 1 of the script** | Copying the spoken opening hook into the title | Wastes a hook layer (top 50 share only 15.5% content words with opening hook) | Abstract the macro conflict/rule; let Sentence 1 handle micro-action |

---

## 9. Reconciling Existing Skill (`movie-recaps-shorts/references/scripts.md` §11)

When Claude creates the new dedicated Yandou title skill, **four discrepancies** in `.agents/skills/movie-recaps-shorts/references/scripts.md` §11 (lines 182–197) should be updated (and §11 can delegate to the new title skill):

1. **Outdated hashtag rule:** §11 currently states *"The competitor appends `#movie #film #movieclips #shorts #4k`"* and hardcodes a `HASHTAGS` block in §13. **Update:** Since `2026-10-21` (`r015–r001`), Yandou dropped hashtags from titles and descriptions completely; default to **zero hashtags** (keep legacy hashtags only as an explicit opt-in if the user requests them).
2. **Inverted beat-count claim:** §11 says *"usually two beats."* **Correction:** In Modern Mature (`r005–r080`), **69.7% are 1-beat** and **27.6% are 2-beat** (Viral 18: **66.7% 1-beat**, **27.8% 2-beat**, **5.6% 3-beat**).
3. **Missing length, period, and IP rules:** §11 omits the **5–8 word / 26–45 char sweet spot** (hard cap 55c), the **Era 4 period rule** (no trailing period on 1-beat Title Case; keep period on 2-beat/Sentence-case), and the **zero-IP-name default**.
4. **Missing companion description spec:** §11 omits the exact `Film Title (Year)\n2–4 sentence synopsis` description format that makes film-free titles work for search and viewer satisfaction.

---

## 10. Blueprint for Claude: Specification for the New Yandou Title Skill

### Recommended Skill Identity & Boundaries
- **Suggested path & name:** `.agents/skills/ra-shorts-title-style/SKILL.md` (`name: ra-shorts-title-style`), paralleling `.agents/skills/movie-recaps-longform/references/titles.md`.
- **Trigger description:** Use when writing, rewriting, brainstorming, or scoring **YouTube Shorts** movie-recap titles (and companion descriptions) in the style of Yandou Stories (`@Yandou-stories`). Never invoke for 16:9 long-form Movie Recaps titles (use `movie-recaps-longform` titles reference instead).

### Recommended Skill Workflow (5 Steps)
1. **Extract 5 Segment Ingredients** (from the script, `BRIEF.md`, or scene summary):
   - *Underdog / Protagonist archetype* (role, never character name unless iconic combat matchup)
   - *Overwhelming threat / scale* (army, god, planet, monster, cursed object)
   - *Core rule or forbidden mistake* (what must not be touched/woken/crossed)
   - *Mid-video twist or betrayal* (the 40–65% reveal, clipped before the spoiler)
   - *Opening hook sentence & thumbnail visual* (explicitly recorded so the title does NOT repeat them)
2. **Draft 5 Distinct Candidates (One Per Tier-1 Archetype):**
   - Candidate 1 — **Imperative / Prohibition** (`Don't...` / `Never...` / `You Can't...`)
   - Candidate 2 — **Wrong Target / FAFO** (`[They] [Verb] the Wrong [X]`)
   - Candidate 3 — **Asymmetric Matchup** (`One [Underdog] vs. [Overwhelming Scale]`)
   - Candidate 4 — **Two-Beat Contrast** (`[Gift/Setup]. [Manhunt/Reversal].` or `For X, [A]. But for Y...`)
   - Candidate 5 — **Ominous Single Hook** (scale comparison, hidden identity, or forbidden discovery — or **3-Beat Staccato** if the subject has 2–3 distinct powers)
3. **Apply Era-4 Formatting Polish:**
   - Clean Title Case by default (optional rare Sentence-case deadpan variant or 3-word ALL CAPS variant only when specifically fitting).
   - **Zero hashtags** in title and description.
   - **Trailing period rule:** Omit period on 1-beat Title Case; include periods on 2-beat/3-beat and Sentence-case titles. Always lowercase `vs.` with period.
4. **Generate Companion Description:**
   - Line 1: `<Exact Official Film/Show Title> (<Year>)`
   - Line 2: 2–4 plain sentences summarizing the premise/segment (zero hashtags, zero emojis, zero CTAs).
5. **Score All 5 Candidates on the 10-Point Yandou Rubric (Ship Only >= 8/10):**
   1. **Word count 5–8** (or 7–11 strictly for 2-beat contrast; never <=3 vague words or >=12 words).
   2. **Character count 26–45** (hard ceiling **55 chars**; 46–55 only for 2-beat splits).
   3. **Clean formatting & Era-4 punctuation** (Title Case, zero hashtags, correct trailing-period rule, lowercase `vs.`).
   4. **Zero banned punctuation** (no `?`, `!`, `:`, `()`, `[]`, `""`, `—`, no single-word ALL CAPS spam).
   5. **Zero film title & zero `[Recap]`/`Part 1`/`(Year)` tags** in the title.
   6. **Universal archetype framing** (no obscure character names; avoid pop-culture IP names unless iconic combat/mythic matchup).
   7. **Clear dramatic tension engine** (power asymmetry, forbidden warning, FAFO promise, stark 2-beat reversal, or mythic scale—never a literal plot recap sentence).
   8. **Non-redundant with opening hook & thumbnail** (<40% content-word overlap with Sentence 1; complements the visual frame rather than describing it).
   9. **Zero ending spoiler** (frames the conflict, rule, or setup without giving away the resolution).
   10. **Deadpan cinematic tone** (mythic/action/thriller gravity; zero melodrama, slapstick, emojis, or clickbait hype).

### Recommended Skill Output Format
```text
RECOMMENDED TOP PICK
- Title: <winning title> (<Nw> / <Nc>, <Archetype>, Score: <X>/10)
- Why it wins: <1 sentence on tension mechanic + complementarity with hook/thumbnail>

5 ARCHETYPE CANDIDATES
1. [Imperative / Prohibition]  <title> (<Nw>/<Nc>, <X>/10)
2. [Wrong Target / FAFO]       <title> (<Nw>/<Nc>, <X>/10)
3. [Asymmetric Matchup (vs.)]  <title> (<Nw>/<Nc>, <X>/10)
4. [Two-Beat Contrast]         <title> (<Nw>/<Nc>, <X>/10)
5. [Ominous Hook / Staccato]   <title> (<Nw>/<Nc>, <X>/10)

COMPANION DESCRIPTION (Era 4 Zero-Hashtag Standard)
<Official Film Title> (<Year>)
<2-4 sentence plain-English synopsis.>
```

---

## Appendix A: Verified Reference Datasets `[measured]`

### A.1 All 18 Viral (1M+) Shorts Titles (Ranked by Views)
| # | Views | Rank | Date | W/C | Beats | Archetype | Tags | Core Title |
|---|---|---|---|---|---|---|---|---|
| 01 | 13,463,046 | `r100` | 2026-06-28 | 6w/48c | 3 | `three_beat_staccato` | 5 | Instant Freeze. Instant Regeneration. No Escape. |
| 02 | 5,450,454 | `r008` | 2026-10-29 | 5w/31c | 1 | `imperative_prohibition` | 0 | Don't Touch the Cursed Treasure |
| 03 | 4,942,965 | `r035` | 2026-09-30 | 6w/33c | 1 | `wrong_target` | 5 | They Messed With the Wrong Robot. |
| 04 | 4,600,000 | `r036` | 2026-09-29 | 11w/51c | 2 | `two_beat_contrast` | 5 | For an Elf, 20 Years Is Nothing. But for a Dwarf... |
| 05 | 4,600,000 | `r049` | 2026-09-16 | 8w/41c | 1 | `imperative_prohibition` | 5 | Never Touch the Golden Bow in the Desert. |
| 06 | 4,272,231 | `r033` | 2026-10-02 | 8w/39c | 1 | `wrong_target` | 6 | Cops Picked a Fight With the Wrong Guy. |
| 07 | 4,200,000 | `r032` | 2026-10-03 | 6w/32c | 2 | `asymmetric_vs` | 6 | 300 Men vs. 300,000. No Retreat. |
| 08 | 4,067,679 | `r062` | 2026-09-02 | 6w/26c | 1 | `asymmetric_vs` | 5 | One Man vs. a King's Army. |
| 09 | 4,004,036 | `r054` | 2026-09-10 | 6w/29c | 1 | `asymmetric_vs` | 6 | One Man vs. an Entire Planet. |
| 10 | 3,915,213 | `r044` | 2026-09-21 | 6w/32c | 1 | `asymmetric_vs` | 5 | One Kid vs. the Entire Pantheon. |
| 11 | 3,033,193 | `r015` | 2026-10-21 | 9w/46c | 2 | `two_beat_contrast` | 0 | The Sword Chose Him. The World Wants Him Dead. |
| 12 | 2,922,943 | `r039` | 2026-09-26 | 7w/34c | 1 | `imperative_prohibition` | 5 | You Can't Kill a Dragon Like That. |
| 13 | 2,634,960 | `r040` | 2026-09-25 | 9w/45c | 2 | `two_beat_contrast` | 5 | The Gods Had a Son. Monsters Wanted Him Dead. |
| 14 | 2,300,000 | `r050` | 2026-09-15 | 7w/34c | 1 | `ominous_single_hook` | 6 | The Hero Just Met His Real Father. |
| 15 | 2,200,289 | `r058` | 2026-09-06 | 8w/38c | 1 | `ominous_single_hook` | 5 | A Ship Bigger Than the Moon Is Coming. |
| 16 | 1,575,738 | `r096` | 2026-07-11 | 11w/56c | 2 | `countdown_condition` | 5 | Only 11 Days Left… And Earth's Fate Rests on 5 Students. |
| 17 | 1,200,000 | `r013` | 2026-10-24 | 6w/28c | 1 | `ominous_single_hook` | 0 | He Wasn't a Nobody After All |
| 18 | 1,200,000 | `r074` | 2026-08-20 | 6w/32c | 1 | `ominous_single_hook` | 5 | A Betrayal Worse Than the Curse. |

### A.2 All 15 Era-4 Zero-Hashtag Titles (`2026-10-21` to `2026-12-02`, Newest First)
| Rank | Date | Views | W/C | Beats | Casing | End `.` | Title |
|---|---|---|---|---|---|---|---|
| `r001` | 2026-12-02 | 160,428* | 7w/31c | 1 | Title Case | Yes | The God Who Got His Eye Stolen. |
| `r002` | 2026-11-29 | 416,317* | 10w/50c | 1 | Title Case | No | He Thought It Was Over, Then the Ground Split Open |
| `r003` | 2026-11-26 | 3,052* | 10w/54c | 2 | Title Case | Yes | The King Wanted Him Dead. The Phoenix Had Other Plans. |
| `r004` | 2026-11-24 | 69,064* | 8w/38c | 2 | Sentence case | Yes | God picked him to save us. He refused. |
| `r005` | 2026-11-22 | 643,000 | 6w/34c | 1 | Title Case | No | One Man vs. Wolverine & Sabretooth |
| `r006` | ~Nov 2026 | 147,000 | 6w/30c | 1 | Title Case | No | She Wasn't Supposed to Be Here |
| `r007` | ~Nov 2026 | 67,000 | 5w/32c | 1 | Sentence case | Yes | Nobody knows what he's building. |
| `r008` | 2026-10-29 | 5,450,454 | 5w/31c | 1 | Title Case | No | Don't Touch the Cursed Treasure |
| `r009` | 2026-10-28 | 822,000 | 3w/20c | 1 | ALL CAPS | No | HE BECAME INVINCIBLE |
| `r010` | 2026-10-27 | 581,374 | 5w/23c | 1 | Title Case | No | The Ocean Is His Weapon |
| `r011` | 2026-10-26 | 724,000 | 6w/39c | 1 | Sentence case | Yes | Never trust strangers in the wasteland. |
| `r012` | 2026-10-25 | 608,000 | 6w/31c | 1 | Title Case | No | One Regular Guy vs. A Superhero |
| `r013` | 2026-10-24 | 1,200,000 | 6w/28c | 1 | Title Case | No | He Wasn't a Nobody After All |
| `r014` | ~Oct 22–23 | 47,000 | 5w/24c | 1 | Title Case | No | Bullets Don't Work on It |
| `r015` | 2026-10-21 | 3,033,193 | 9w/46c | 2 | Title Case | Yes | The Sword Chose Him. The World Wants Him Dead. |

*\*`<10` days old at measurement (`2026-12-02`); excluded from mature lift tables.*
