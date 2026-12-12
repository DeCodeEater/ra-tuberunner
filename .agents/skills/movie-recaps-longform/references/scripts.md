# Long-Form Scripts: Movie Recaps (`@movierecapsofficial`)

> Part of the `movie-recaps-longform` playbook. Precedence: copyright rules > the channel's brand file (Ra: `brand/long-form.md`) > this file.
>
> Gemini wrote the research (2026-12-03); Claude cleaned it on 2026-12-09. The "target" columns are the niche defaults: Movie Recaps' engine plus the Gate 1 commentary every channel in the niche needs. Voice details come from the channel's brand file.

**Competitor analyzed:** Movie Recaps (https://www.youtube.com/@movierecapsofficial/videos)
**Scope:** Complete reverse-engineering of Movie Recaps' recent long-form script system (runtime/word budgets, WPM and pause cadence, visual-edit coupling, opening/hook architecture, act compression, flashback and TV-season rules, sentence syntax, transition engines, indirect dialogue compression, character-introduction economy, monetization-safe euphemisms, ending/CTA sync, description format, and the mandatory Gate 1 commentary overrides required for Ra Movie Recaps).

---

## 1. Corpus, Methodology & Caveats

Moved to [evidence/movierecaps-scripts-data.md](evidence/movierecaps-scripts-data.md) (data sources, controls, confidence labels).

## 2. Executive Summary: The Movie Recaps Script Philosophy

Movie Recaps treats a long-form script as **invisible, zero-friction screenplay prose delivered at a metronomic 232.5 WPM** `[measured + observed]`.

There is no host persona, no intro hook speech, no verbal announcement of the movie's title, no original film dialogue, no rhetorical questions, and zero commentary (`0/50` scripts). Every sentence starts immediately at **`0.34 s`** with a screenplay-style location/time anchor (`In 1381 in England, ...`, `On a spacecraft, ...`, `Late at night, ...`), narrates the plot strictly in **present tense** (`87.0%` median) via **15–18 word cause-and-effect clauses** (`", but "`, `", so "`, `before/after + -ing`), converts 100% of film dialogue into ultra-compressed **indirect reported speech** (`71.6` reporting verbs/script), and closes with an **epilogue beat** followed by an identical **19-word CTA** timed precisely over the `9.40 s` black end card.

### Side-by-Side System Matrix: Movie Recaps vs. Yandou Shorts vs. Ra Movie Recaps Target `[measured]`

| Property | Movie Recaps: Standard Film (`<20m`, n=39) | Movie Recaps: Extended / TV Series (`>=20m`, n=11) | Yandou Stories Shorts (Top 50, `movie-recaps-shorts` scripts reference) | Ra Movie Recaps Long-Form Target |
|---|---|---|---|---|
| **Core role of script** | Full-film chronological narration | Full-season seamless movie narration | One act / single set-piece viral hook | Full-film clean narration **+ Gate 1 thesis & commentary** |
| **Duration (min / med / max)** | 11m 11s / **15m 01s** / 19m 39s | 21m 19s / **29m 03s** / 39m 03s | 61s / **139s** / 180s | **12m–17m** (films); **22m–35m** (TV seasons) |
| **Story word count (med / range)** | **3,450w** (2,561–4,482w) | **6,690w** (4,738–8,795w) | **~490w** (194–645w) | **2,600–3,700w** (films at 210–230 WPM) |
| **Spoken pace (WPM)** | **232.9** (P10–P90: 226–238) | **231.5** (224–238) | **~210** (167–236) | **210–230 WPM** (3.5–3.83 words/sec) |
| **First word onset** | **0.34 s** median (0.00–0.44 s) | **0.34 s** | ~0.0–0.5 s mid-action | **<= 0.5 s** (over the fade from black) |
| **Sentence length (med / mean)** | **16.0w / 16.5w** (63% in 11–20w) | **16.0w / 16.4w** | ~13w avg (punchy SVO) | **14–19w** narration and commentary |
| **Primary verb tense** | **Present** (87.8% med; past in flashbacks) | **Present** (84.6% med) | **Past** (~80% of scripts) | **Present** (primary timeline); **Past** (flashbacks/epilogues) |
| **Point of view** | **100% 3rd-person omniscient** | **100% 3rd-person omniscient** | 96% 3rd-person; 4% 1st-person | **3rd-person narrator** |
| **Original film audio** | **0%** (fully muted; 100% indirect speech) | **0%** | 1–4 short `orig` lines (1–2 s) | **0%** (per `brand/long-form.md` §7) |
| **Opening formula** | **92.3% Screenplay slugline** (`36/39`) | **100% Screenplay slugline** (`11/11`) | Mid-action extreme / `"This man..."` | **Slugline opener + integrated 1–2 sentence thesis hook** |
| **Movie title spoken** | **0%** (on-screen title card only) | **0%** | **0%** (description only) | **0%** (Ra: no film name anywhere in the video) |
| **Named cast (med recurring)** | **13 names** (74% intro'd in Act 1) | **31 names** (up to 40) | Minimal (often role-only) | **8–16 names** (first-appearance `[TAG: Name]` cues) |
| **Commentary / thesis beats** | **0%** (`0/50` videos) | **0%** | Low (1 required by Ra Gate 1) | **Mandatory Gate 1:** thesis (intro/acts/end) + >=1 beat/60 s |
| **Chapter cards / structure** | **0%** (`0/50` chapters/episodes) | **0%** (erases episode breaks) | None | **3–4 chapter cards** at act turns (`brand/long-form.md` §4.4) |
| **Outro CTA** | **98%** verbatim 19w line at `9.30 s` left | **100%** verbatim 19w line | Open loop / sting (no CTA) | **Ra custom CTA** (~10–14w) over 10.0 s black end card |

**Boundary:** this reference is strictly for **16:9 long-form continuous-narration recaps**. Never blend in the `movie-recaps-shorts` scripts reference (past tense, staccato 13w fragments, 1–4 original film audio clips, mid-action cold opens, cliffhanger cutoffs).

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

## 5–7. Prose Mechanics, Lexicon & Packaging

Moved to [scripts-prose.md](scripts-prose.md): §5 sentence length, transition anchors, the ", but" / ", so" engine, indirect speech, cast economy; §6 monetization-safe lexicon and tone; §7 the 5-layer packaging system. Read it before drafting; the rubric (§10.4) checks it.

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
`policies/copyright-core.md` + `niches/movie-recaps/COPYRIGHT_SAFETY.md` **>** `brand/long-form.md` **>** this playbook.

Therefore, cloning Movie Recaps' 0%-commentary scripts directly would **FAIL** `COPYRIGHT_SAFETY.md` Hard Rule H7 and Gate 1 (`G1.1`, `G1.2`, `G1.3`, `G1.5` — exposing Ra Movie Recaps to YouTube Partner Program "Reused / Inauthentic content" demonetization and fair-use factor 1/4 weakness). A script must **adopt Movie Recaps' narrative prose engine while layering these 5 overrides**:

| Dimension | Competitor (`@movierecapsofficial`) | Override | Governing Workspace Rule |
|---|---|---|---|
| **1. Transformative Thesis** | Absent (`0/50`) | State a clear **point of view / thematic or craft thesis** in the **intro** (embedded cleanly in sentences 2–4 without killing hook momentum), reinforce it at **act chapter cards**, and resolve/pay it off in the **ending**. | `COPYRIGHT_SAFETY.md` H7, G1.1 |
| **2. Commentary Density** | Absent (`0/50`) | Include at least **1 commentary/analysis beat every ~60 s of runtime** (~12–15 beats in a 15-min video): crisp 1–2 sentence **craft/psychology/logic observations** in the calm narrator voice, no jokes. | `COPYRIGHT_SAFETY.md` G1.2; `brand/long-form.md` §1 |
| **3. Non-Substitutive Compression** | Near-exhaustive beat-by-beat retelling | **Select and skip** filler subplots; spend word budget on scenes that prove the thesis and carry tension, rather than summarizing every secondary beat mechanically. Avoid generic AI fill-in-the-blank phrasing. | `COPYRIGHT_SAFETY.md` G1.3, G1.4, G1.5 |
| **4. Chapter-Card Act Bridges** | Zero chapters (`0/50`) | Insert **3–4 chapter cards** (`[CHAPTER CARD: II — Short Title]`; look and length in the brand file) at major act turns. **No narration over the card** (Ra Movie Recaps brand, 2026-12-09): the card plays with its sting and the bed, and the thesis/commentary turn opens the chapter's first line right after it. | `brand/long-form.md` §4.4 |
| **5. Pacing, Name Tags & Outro** | `232.5 WPM`, unnamed markup, Movie Recaps CTA | Target **210–230 WPM (3.5–3.83 wps)**; pause `~0.5 s` between sentences (never `>= 1.0 s`); emit inline `[TAG: FirstName]` on first appearances and `[CENSOR: B&W]` flags on graphic violence; close with **Ra Movie Recaps' own 10–14w CTA** over our 10.0 s end card (`brand/long-form.md` §4.5). | `brand/long-form.md` §4.2, §4.5, §7 |

### 8.3 How to Blend Commentary Without Breaking Movie Recaps' Hypnotic Flow `[inferred]`
The risk of tacking commentary onto a Movie Recaps script is making it feel like a clunky video essay that stalls momentum (the reason Edge of Tomorrow's joke-heavy v6 draft was dropped: the user said the jokes made the commentary lose its importance). Follow a **2-tier integration rule**:
1. **85–90% Pure Movie Recaps Narrative Engine:** Slugline scene-setting, present-tense 15–18w causal sentences, indirect reported speech, zero fluff.
2. **10–15% Calm Narrator Analytical Beats (every ~60–75 s, 1–2 sentences, 12–25 words):** Delivered in the *exact same calm voice and cadence* — highlighting character irony, structural setups, tactical/plot logic, or why a filmmaking choice works (e.g., pointing out a fatal flaw in a character's plan, why a visual detail foreshadows the twist, or how the script inverts a genre trope). Placed naturally at scene exits or as the first line after a chapter card, so story velocity never stalls.

---

## 9. Anti-Patterns & Failure Modes `[measured + observed]`

| Failure Mode | What It Looks Like (Wrong) | Why It Fails | Fix |
|---|---|---|---|
| **1. YouTuber throat-clearing intro** | *"Hey guys, welcome back! Today we're recapping the insane 2025 thriller Uncontained..."* | Kills 0–15 s retention; Movie Recaps starts Story Scene 1 at **`0.34 s`** (`0/50` greetings, `0/10` spoken titles). | Open immediately on the slugline (`In the near future, ...`) over the fade from black. |
| **2. Pure plot retelling (0% commentary)** | 3,400 words of `"first X, then Y"` with zero thesis or analysis | Violates `COPYRIGHT_SAFETY.md` H7, G1.1, G1.2, G1.3, G1.5; triggers YPP Reused/Inauthentic demonetization. | Embed a clear thesis (intro, chapter cards, ending) + >=1 concise analysis beat every ~60 s. |
| **3. Over-joking / snarky commentary** | Constant sarcastic quips every 20 seconds mocking the movie | Destroys cinematic immersion and repeats the mistake of the dropped Edge of Tomorrow v6 draft. | Keep 85–90% deadpan storytelling; keep every Gate 1 beat calm and analytical, never a joke. |
| **4. Keeping original film dialogue (`orig` clips) or verbatim quotes** | Pausing narration for 4-second dialogue clips or writing long `"..."` exchanges | Violates `brand/long-form.md` §7 (`0%` original audio) and creates Content ID score-leak risk. | Convert 100% of dialogue to tight indirect reported speech (`tells`, `asks`, `explains`, `refuses`; `~17/1k`). |
| **5. Past-tense drift or unbracketed flashbacks** | Narrating the main plot in past tense (Yandou bleed) or jumping back in time without signposts | Breaks present-tense immediacy (`87%` median) and confuses viewers across 6.5:1 film compression. | Lock primary timeline to **present tense**; switch to **past tense** only inside `"A flashback shows..."` -> `"In the present, ..."`. |
| **6. Shorts fragment staccato or bloated 35-word run-ons** | *"He swung. It healed. No escape."* OR sprawling 40-word multi-clause essays | Too-short fragments chop the 210–230 WPM flow (`1.1%` <=5w); 35w+ run-ons exhaust breath and bury causality. | Keep 65%+ of narration sentences in **12–22 words** (target median **16w**), carrying 2–3 visual beats for 1.5 s cuts. |
| **7. Demonetization trigger words OR TikTok algospeak** | Writing `"commits suicide"`, `"raped"`, F-bombs — OR childish `"unalives"`, `"grape"`, `"pew-pew"` | Raw self-harm/SA/profanity triggers yellow-dollar demonetization; TikTok slang ruins deadpan cinema credibility (`unalive` = 0/50). | Use Movie Recaps' exact clinical/euphemism split: `kills/shoots/stabs` for action; `self-delete`, `getting naughty`, `illegal substances`, `abused/take advantage of` for restricted topics. |
| **8. Cast overload & unanchored names** | Introducing 25 minor names or dropping `"Marcus enters"` with no role context | Forces excessive on-screen name tags and loses audience tracking. | Limit standard films to **8–16 recurring names**, front-load ~75% in Act 1, introduce via `[Role] [FirstName]`, leave extras unnamed. |
| **9. Announcing TV episode breaks** | *"In Episode 3, the survivors discover..."* | Breaks continuous movie immersion (`0/11` extended Movie Recaps scripts mention episodes). | Erase episode divisions; bridge with time/location anchors (`The next morning`, `Meanwhile`, `A few days later`). |
| **10. Unfilmable abstract prose** | 3 consecutive sentences of internal philosophy with zero physical action | Leaves the editor with nothing to cut every 1.5 s (`~6.3 words/shot`), causing illegal `>= 2 s` holds. | Anchor every narration sentence to concrete visible actions, expressions, props, or location changes. |
| **11. Late premise (setup drag)** | A hook line promises the premise, then backstory plus minutes of setup dialogue before it happens (Edge of Tomorrow: first reset at 4:23) | Our own measured drop: 65% left by 0:26, 50% by 0:43, ~25% by the premise (§4.2.1). | Show the title's premise happening by ~1:00; no >20 s one-room talk before it; move backstory to where it pays off. |

---

## 10. Script Workflow

For long-form recap scripts in this niche. Never for Shorts (use the `movie-recaps-shorts` scripts reference). Titles: the titles reference. Editing: the channel's order of work.

### 10.2 Recommended 6-Stage Scriptwriting Workflow
1. **Stage 1 — Gate 0 & Thesis Lock (Before Outlining):**
   - Confirm `BRIEF.md` has Gate 0 (`G0.1` release window, `G0.2` studio tier, `G0.3` trailer-shot list to avoid clustering around).
   - Lock **one clear transformative thesis** (1–2 sentences: what makes this film's premise, character flaw, world rule, or filmmaking tick — or where its logic quietly breaks).
   - Pick format budget: **Standard Film (`12–17 min`, `2,600–3,700 words` at `215–225 WPM`)** or **Extended / TV Season (`22–35 min`, `4,800–7,800 words`)**.
2. **Stage 2 — Cast Sheet & 4-Act / Chapter Outline (`SCRIPT.md`):**
   - Lock **8–16 recurring characters** (`FirstName` + `1–3 word role/relation` + act of first appearance; leave one-scene characters unnamed).
   - Divide the story into **4 acts separated by 3–4 chapter cards** (`[CHAPTER CARD: I/II/III/IV — 2–4 Word Title]`), specifying which filler subplots are **deliberately skipped** (`G1.3`), where the **thesis returns** at each act turn (`G1.1`), and mapping at least **1 commentary/analysis beat per ~60 s** (`G1.2`).
   - Record the **exact opening slugline**, **opening thesis hook**, **epilogue beat**, and **trailer-avoidance notes** (`G1.7`).
3. **Stage 3 — Draft the Continuous Present-Tense Narrative Engine:**
   - Open at `0:00` (`<= 0.5 s`) on a **Screenplay-Slugline Opener** (`In [Year/Place], ...` or `Late at night, ...`) — zero greeting, zero spoken movie title.
   - Establish world rule + protagonist (`[Role] [TAG: FirstName]`) + first anomaly + concise thesis frame inside the first **60–75 s (~220–275 words)**.
   - Write in **present tense** for the main timeline; shift to **past tense** strictly inside bracketed flashbacks (`A flashback shows...` -> `In the present, ...`) or true-story epilogues.
   - Maintain **14–19 word median sentences** (65%+ in `12–22w`), opening ~35–40% of sentences with clean time/space/contrast anchors (`When`, `After`, `Meanwhile`, `Later`, `Suddenly`, `At the house`, `However`), chaining beats via `", but "`, `", so "`, `", which "`, `before/after + -ing`, and participial consequence tails.
   - Convert **100% of dialogue into indirect reported speech** (`tells`, `asks`, `explains`, `reveals`, `refuses`, `admits`, `agrees`; zero `orig` clips; quotes only for short written notes/signs).
   - Ensure every narration sentence packs **2–3 concrete filmable actions** to feed `1.5 s` hard cuts (~6 words/shot).
   - For TV seasons, **erase all episode/season headers** and narrate as one unified feature.
4. **Stage 4 — Weave in the Gate 1 Commentary:**
   - Integrate **1–2 sentence calm analytical beats** roughly every **~200–230 words (~60 s)** — commenting on motivation, tactical flaws, thematic irony, or directing craft without breaking narrative flow.
   - Pay off the thesis in the **post-climax epilogue** before transitioning into Ra Movie Recaps' custom end-card CTA.
5. **Stage 5 — Monetization Hygiene, Cue Markup & Companion Description:**
   - Run the **Monetization Lexicon Pass**: replace any self-harm with `self-delete*` (or `meet his/her end` for voluntary sacrifice), sex with `getting naughty` / `sleep together`, sexual assault with `abused` / `take advantage of`, street drugs with `illegal substances`, and strip all profanity and TikTok algospeak (`unalive`, `grape`, etc.).
   - Verify inline editor cues: `[CHAPTER CARD: ...]`, `[TAG: FirstName]` (first appearance only), `[COMMENTARY]`, `[CENSOR: B&W]` (on graphic violence beats), and `[END CARD: 10.0s]` + Ra CTA (~10–14 words finishing ~4 s before end).
   - Draft the **companion 1-sentence YouTube description** (`23–35 words`, `135–185 chars`, spoiler-free premise hook, zero hashtags, zero piracy keywords per `G1.8`).
6. **Stage 6 — Read-Through Revision & Mandatory Gate 1 + 12-Point Audit (`SCRIPT.md`):**
   - Run full `COPYRIGHT_SAFETY.md` **Gate 1 checklist (`G1.1–G1.8`)** logging exact line numbers/timestamps for every commentary beat. Any `FAIL` blocks delivery.
   - Score the script on the **12-Point Rubric** below (ship only **`>= 10/12`** with **zero Gate 1 FAILs**).

### 10.3 Recommended Output & Inline Markup Format
```text
SCRIPT METADATA
- Film / Series: <Official Title> (<YYYY>) | Format: Standard Film / TV Season
- Target Runtime: <MM:SS> | Word Count: <N> words (@ ~220 WPM)
- Transformative Thesis: <1-2 sentences>
- Recurring Cast (<N> names): <FirstName (Role), ...>
- Commentary Beats: <N> total (1 per ~<X>s)

[FADE FROM BLACK | NO TITLE CARD | WATERMARK OFF until ~75s]
<Slugline sentence 1 + immediate world/protagonist launch + embedded thesis frame...>
... former mechanic [TAG: Hig] lives with his dog ...

[CHAPTER CARD: I — Short Title (2.5s, no narration over it)]
[COMMENTARY] <1-2 sentence thesis/craft turn bridging into Act 2...>
...
[CENSOR: B&W] <Graphic violence beat written in clinical verbs...>
...

[END CARD: 10.0s solid black]
<Ra Movie Recaps custom 10-14 word CTA finishing ~4s before end.>

COMPANION DESCRIPTION (1-Sentence Movie Recaps Standard)
<23-35 word single-sentence spoiler-free premise hook. Zero hashtags. Zero piracy words.>

## Copyright Gate 1 (PASS / FAIL / N/A per G1.1-G1.8 + commentary line/time index)
```

### 10.4 The 12-Point Script Quality Rubric (Ship Only >= 10/12 + Zero Gate 1 FAILs)
1. **Zero-drag slugline opening:** Opens immediately (`<= 0.5 s`) on location/era/time anchor + concrete situation; zero greeting, zero spoken movie title, first character named within first ~15 s; **the title's premise is visibly happening by ~1:00**, with no backstory block or >20 s one-room talk before it (§4.2.1).
2. **Word budget & WPM discipline:** Hits target word count for runtime (`~215–225 WPM` -> `~3,100–3,500w` for 15m film); no dead-air pauses `>= 1.0 s`.
3. **Present-tense integrity:** Primary timeline stays strictly present tense; past tense appears only inside cleanly bracketed flashbacks (`A flashback shows...` -> `In the present, ...`) or true-story epilogues.
4. **Causal sentence architecture:** 65%+ of narration sentences are `12–22 words` (median `~16w`), chaining concrete beats via `", but "`, `", so "`, `", which "`, `before/after + -ing`, and zero `"in order to"` bloat.
5. **Transition signposting:** 35–45% of sentences open with clear temporal/spatial/contrast anchors (`When`, `After`, `Meanwhile`, `Later`, `Suddenly`, `At [Place]`, `However`) so 6.5:1 compression never disorients viewers.
6. **100% indirect dialogue compression:** Zero `orig` audio clips, near-zero direct quotes (short written notes only), dialogue distilled via active reporting verbs (`tells`, `asks`, `explains`, `reveals`, `refuses`).
7. **Visual-cut density:** Every narration sentence encodes 2–3 filmable physical actions/expressions to support `~1.5 s` hard cuts (`~6 words/shot`); zero multi-sentence abstract stalls.
8. **Cast economy & tag cues:** Standard film uses `8–16` recurring names (~75% introduced in Act 1 via `[Role] [TAG: FirstName]`); minor extras stay unnamed.
9. **Monetization-safe lexicon:** Clean clinical action verbs (zero TikTok algospeak), zero profanity, strict euphemisms (`self-delete*`, `getting naughty`, `illegal substances`, `abused/take advantage of`), and `[CENSOR: B&W]` markers on gore.
10. **Transformative thesis & Gate 1 commentary density (`HARD GATE`):** Clear thesis in intro, at 3–4 `[CHAPTER CARD]` act turns, and in the ending; >=1 commentary/analysis beat every ~60 s; selective scene-skipping (`G1.1–G1.5`).
11. **Clean epilogue & Ra end-card CTA:** Resolves surviving character threads (epilogue time jump or closing sting), followed by Ra Movie Recaps' original CTA (never Movie Recaps' verbatim line).
12. **Packaging & non-redundancy alignment:** Companion description is 1 clean sentence (`23–35w`, zero hashtags, zero piracy keywords per `G1.8`), and opening 60 s complements rather than parrots `movie-recaps-longform` titles reference and `movie-recaps-longform`.

---

## Appendix A: Verified Reference Datasets `[measured]`

Moved to [evidence/movierecaps-scripts-data.md](evidence/movierecaps-scripts-data.md) (A.1 top 20 uploads, A.2 extended/TV scripts, A.3 visual-to-script correlation, A.4 master phrase bank).
