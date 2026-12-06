# Media Notes: Gods of Egypt (2016), Short

- **Run by:** Gemini
- **Date:** 2026-12-06
- **Inputs:**
  - Film (`.mkv`): `D:\Movies\Movies\Gods.of.Egypt.2016.1080p.10bit.BluRay.8CH.x265.HEVC-PSA.mkv` (1920x800, 23.976 fps, 7622.7 s)
  - Subtitles (`.srt`): `Gods.of.Egypt.2016.720p.BluRay.x264-DRONES-HI.srt` (0 s offset vs `.mkv`)
  - Trailer A: `https://www.youtube.com/watch?v=cMVxECWC-vk` (`137.46 s`, cropped from 1280x720 to active `1280:532:0:94`)
  - Trailer B: `https://www.youtube.com/watch?v=tuVg_6UaQsU` (`92.02 s`, cropped from 1280x720 to active `1280:532:0:94`)
- **Method:**
  1. Downloaded both official trailers into `niches/movie-recaps/research/2026-12-06-goe-trailers/` and transcoded 480p `crf 30` `24 fps` proxies (`trailer_A_proxy.mp4`, `trailer_B_proxy.mp4`).
  2. Watched and listened to each proxy in its own isolated subagent to produce a full shot-by-shot log and verbatim dialogue/voiceover transcript (`[observed]`).
  3. Matched cropped trailer frames against the `.mkv` `620–1100 s` window at `4 fps` and refined every coup candidate at `10 fps` (`[measured]`, RGB + luminance-gradient normalized correlation, including horizontal-flip checks), plus a `2277`-keyframe scan across the full `.mkv` (`[measured]`) for Section 4.
  4. Visually verified every coup-range match side-by-side on contact sheets (`verify_A1_coup.jpg`, `verify_A2_coup.jpg`, `verify_B_coup.jpg`, `verify_edge_cases.jpg`, `verify_duel_splits.jpg`) and cross-checked dialogue timings against the `.srt`.

---

## G0.3 Trailer inventory

Target Short segment: **627–1093 s** (10:27–18:13, coronation coup).

### 1. Trailer shot list (film range 627–1093 s)

Sorted by **Film time (s)** ascending. All timestamps are `[measured]` to 0.1–0.5 s against the `.mkv` (0 s offset); visual descriptions and audio/dialogue judgments are `[observed]`. Note that several shots appear in both trailers or are reordered vs the film.

| Trailer | Trailer time (s) `[measured]` | Film time (s) `[measured]` | What it shows `[observed]` | Audio reused? `[observed]` |
|---|---|---|---|---|
| A | 13.7–14.3 | 696.3–696.8 | Osiris in gold crown inside pavilion turning/reacting as horn sounds | No (trailer narrator voiceover + music) |
| A | 13.2–13.7 | 700.8–701.2 | Horus in dark/gold feathered armor glaring right in pavilion | No (trailer narrator voiceover + music) |
| A | 11.9–13.2 | 720.1–721.3 | Over-the-shoulder behind Osiris & Horus as Set's red-armored army marches through stadium gates (fades in 11.5–11.9) | No (trailer narrator voiceover + music) |
| A | 43.0–43.7 | 732.5–733.1 | Red-armored soldiers with round shields and spears facing crowd / Bek & Zaya | No (Zaya voiceover `"...and enslaved its people."` at 41.1–43.3) |
| B | 13.4–14.4 | 733.2–734.0 | Bek holding Zaya amid crowd as red-armored soldier with spear stands in foreground (continues immediately after A 43.0–43.7) | No (trailer score / SFX transition) |
| A | 14.3–14.7 | 882.2–882.6 | Wide shot on dais: Horus and Set squaring off with spear and shield | No (trailer narrator voiceover + impact SFX) |
| A | 14.7–18.4 | 899.7–903.4 | Horus strikes Set's round shield, shield shatters in sparks, Set knocks Horus sliding onto his knee | No (trailer narrator voiceover + metallic/impact SFX) |
| B | 60.9–62.2 | 899.7–901.0 | Horus swings spear/staff into Set's shield in a burst of sparks (same opening half as A 14.7–18.4) | No (trailer music / impact SFX) |
| A | 19.9–21.0 | 941.4–942.5 | Low-angle rear shot: Horus transforms into golden winged falcon-god form (placed after Set's transformation in A) | No (trailer music + wing-spread SFX) |
| A | 18.6–19.8 | 944.9–946.0 | Wide shot in throne pavilion: Set transforms into molten-black/gold jackal-god form | No (trailer narrator voiceover `"Before the war..."` + bass drop) |
| A | 31.2–32.1 | 950.2–951.1 | Thoth crouching in horror behind a golden chest/bench in pavilion | **Yes (J-cut film dialogue from earlier in coup):** Set's line `"It's my turn now."` (film 763.8–765.5 s) starts at 31.3 s over Thoth and finishes on the next shot |
| A | 21.1–22.5 | 958.2–959.5 *(probable slight re-timing)* | Wide tracking shot of winged falcon-god Horus flying across stadium toward central shrine (`21.5 s` matches `958.5 s` exact; trailer holds flight slightly past film cut at `959.6 s`) | No (trailer narrator voiceover `"...that divided us for eternity."`) |
| A | 22.6–23.6 | 962.5–963.7 | Jackal-Set charges across sandy arena and collides mid-air with falcon-Horus (`22.6–22.8` exact at `962.5–962.7`; `22.9–23.6` faster-cut clash) | No (trailer narrator voiceover + clash SFX) |
| A | 23.6–25.0 | 965.0–966.4 | God-form Horus and Set grappling/slamming across pavilion | No (trailer impact SFX + score) |
| A | 99.9–101.2 | 969.3–971.1 | Wide tracking shot in stadium: jackal-Set roars left as winged Horus swoops past above soldiers | No (trailer music + roar SFX) |
| A | 101.3–102.0 | 973.1–973.8 | Medium shot inside columned pavilion: jackal-Set leaps forward toward camera | No (trailer music + impact SFX) |
| A | 104.6–105.1 | 974.6–975.1 | High-angle stadium shot: armored god-form figure slides/tumbles across arena floor (follows unrelated fireball shot 103.9–104.5) | No (trailer music + whoosh SFX) |
| A | 96.7–97.2 | 980.9–981.4 | Medium shot in panicked stadium crowd: Bek holding Zaya | No (trailer music + Title `"BEGINS"` follows) |
| B | 6.2–6.8 | 980.9–981.5 | Medium shot in panicked stadium crowd: Bek holding Zaya (same film shot as A 96.7–97.2) | No (Ra voiceover `"But now there is chaos."` at 4.8–6.8 s) |
| B | 6.9–8.3 | 982.8–984.2 | Wide shot of panicked crowd fleeing past columns/falling statue in stadium | No (trailer music + crowd/crash SFX) |
| A | 94.9–95.6 | 983.3–983.9 | Wide shot of panicked crowd ducking/fleeing in stadium (overlaps B 6.9–8.3) | **Yes (voiceover):** Set's film line `"Bow before me, or die."` (film 808.4–810.9 s) starts at 93.8 s over a later Set shot and ends `"...or die."` over this shot (94.9–95.6 s) |
| A | 25.1–28.4 | 1008.5–1012.1 | Fiery god-clash shockwave in throne pavilion followed by human-form Horus sliding backward up dais steps | No (trailer explosion/rumble SFX + score) |
| A | 28.5–29.9 | 1022.3–1023.7 | High-angle close-up of bruised human Horus gasping on white dais steps among spilled fruit/goblets | **Probable:** soft strained Horus gasp/`"Enough, Set."` at 28.8–29.9 s; does **not** play Set's film line (`1021.3–1024.6 s`) |
| A | 29.9–31.1 | 1023.7–1025.8 | Low-angle medium shot of Set striding up dais steps toward fallen Horus | No (trailer score / footsteps) |
| A | 33.0–33.6 | 1034.9–1035.5 | High-angle over-the-shoulder close-up: Set gouging/tearing out Horus's eyes on white floor | **Probable:** Horus screaming in agony (32.9–34.0 s; film scream at 1036.2–1038.4 s) |
| A | 32.2–32.9 | 1040.0–1040.7 | Low-angle Horus POV close-up: Set looming over him beneath canopy (placed before the eye-tearing shot in A) | **Yes (J-cut film dialogue from 763.8–765.5 s):** finishes Set's line `"It's my turn now."` (31.3–32.5 s) |
| A | 42.1–42.9 | 1078.7–1079.5 | Wide shot of packed stadium crowd under suspended canopy during Set's victory/aftermath | No (Zaya voiceover `"...and enslaved its people."` at 41.1–43.3 s) |
| B | 4.6–6.1 | 1078.6–1080.0 | Wide shot of packed stadium crowd under suspended canopy (fades in 4.6–5.0 s; same shot as A 42.1–42.9) | No (Ra voiceover `"But now there is chaos."` at 4.8–6.8 s) |

*Note on unplaced coup-looking shots:* Every coup-candidate shot inside `627–1093 s` in both trailers matched the `.mkv` directly; no alternate takes or unplaced VFX variants were found from `627–1093 s`. (Two early-palace shots that looked similar visually — `A 9.8–11.7 s` coronation dais and `B 8.8–10.5 s` Horus in white robe — belong to `545.0–546.9 s` and `~6886.8 s` outside the Short's range; see Section 4.)

---

### 2. Hot zones (inside 627–1093 s)

Film ranges hit by **two or more trailer shots** or appearing in **both Trailer A and Trailer B**:

1. **`732.5–734.0 s`** *(Soldiers advancing on crowd / Bek holding Zaya)* — **Cross-trailer overlap.** Trailer A uses `732.5–733.1 s` (`43.0–43.7 s`) and Trailer B uses the immediate next frames `733.2–734.0 s` (`13.4–14.4 s`).
2. **`899.7–903.4 s`** *(Horus spear strike shatters Set's shield, knocked back)* — **Cross-trailer overlap + 3.7 s run.** Trailer A plays `899.7–903.4 s` (`14.7–18.4 s`) continuously; Trailer B repeats `899.7–901.0 s` (`60.9–62.2 s`).
3. **`941.4–951.1 s`** *(Horus/Set transformations + Thoth crouching)* — **Dense Trailer A cluster (3 shots in ~10 s of film):** `941.4–942.5` (`A 19.9–21.0`), `944.9–946.0` (`A 18.6–19.8`), and `950.2–951.1` (`A 31.2–32.1`).
4. **`958.2–975.1 s`** *(God-form arena flight, mid-air clash, swoop, leap, floor slide)* — **Dense Trailer A cluster (6 shots across 17 s of film):** `958.2–959.5` (`A 21.1–22.5`), `962.5–963.7` (`A 22.6–23.6`), `965.0–966.4` (`A 23.6–25.0`), `969.3–971.1` (`A 99.9–101.2`), `973.1–973.8` (`A 101.3–102.0`), and `974.6–975.1` (`A 104.6–105.1`).
5. **`980.9–984.2 s`** *(Bek & Zaya in crowd + panicked stadium crowd fleeing)* — **Cross-trailer overlap on both beats.** Both Trailer A (`96.7–97.2 s`) and Trailer B (`6.2–6.8 s`) use `980.9–981.5 s`; both Trailer A (`94.9–95.6 s`) and Trailer B (`6.9–8.3 s`) overlap on `982.8–984.2 s`.
6. **`1008.5–1012.1 s`** *(Throne pavilion fiery shockwave + Horus sliding up dais steps)* — **3.6 s continuous Trailer A stretch** (`A 25.1–28.4 s`).
7. **`1022.3–1025.8 s` and `1034.9–1040.7 s`** *(Fallen Horus, Set approaching, Set gouging Horus's eyes, Set looming POV)* — **Dense Trailer A climax cluster (4 shots):** `1022.3–1023.7` (`A 28.5–29.9`), `1023.7–1025.8` (`A 29.9–31.1`), `1034.9–1035.5` (`A 33.0–33.6`), and `1040.0–1040.7` (`A 32.2–32.9`).
8. **`1078.6–1080.0 s`** *(Packed stadium crowd under canopy)* — **Cross-trailer overlap.** Used in both Trailer A (`42.1–42.9 s` -> `1078.7–1079.5 s`) and Trailer B (`4.6–6.1 s` -> `1078.6–1080.0 s`).

---

### 3. Trailer dialogue in our planned film lines

- **`"I love you, too, brother."` (774.6–776.2 s):** **NO.** Not heard anywhere in Trailer A or Trailer B `[observed]`.
- **`"Bow before me or die."` (808.4–810.9 s):** **YES — heard in Trailer A at `93.8–95.6 s`** `[measured]`. Spoken by Set as a voiceover across two shots: Set raising a blazing fiery spear against storm clouds (`93.8–94.9 s`, film `~6637.4 s`) and continuing (`"...or die."`) over the panicked coronation crowd (`94.9–95.6 s`, film `983.3–983.9 s`) `[observed]`. Not heard in Trailer B `[observed]`.
- **`"You're not fit to be King."` (~1022.9–1024.6 s; SRT `1021.32–1024.56 s`):** **NO.** Not heard anywhere in Trailer A or Trailer B `[observed]`. (Trailer A uses the underlying visual shots at `28.5–31.1 s`, but replaces Set's dialogue with score/SFX and a soft Horus gasp `[observed]`.)
- *Additional coup-dialogue flag:* Set's earlier line **`"It's my turn now."`** (film `763.8–765.5 s`) **is** heard in **Trailer A at `31.3–32.5 s`** `[measured]`, J-cut over Thoth (`950.2–951.1 s`) and Set looming (`1040.0–1040.7 s`) `[observed]`.

---

### 4. Shots elsewhere in the film (rough .mkv times)

Keyframe-matched (`[measured]`, `score >= 0.70`, `check_duel_and_full.py`) plus `10 fps` check on `A 9.8–11.7 s`. Rough `.mkv` times are nearest keyframe (`~1–3 s` accuracy).

| Trailer | Trailer time (s) `[measured]` | Rough film time (s) `[measured]` | What it shows `[observed]` |
|---|---|---|---|
| B | 0.0–4.6 | ~140 | Aerial sweep over cliffs toward golden Egyptian capital |
| A | 9.8–11.7 | 545.0–546.9 | High-angle behind winged golden throne on coronation dais (pre-coup Osiris speech) |
| A | 53.0–59.2 | ~1227–1232 | Bek and Zaya talking on sunlit terrace with cobra railings |
| A | 59.2–67.8 | ~1659 | Bek vault heist: floor cutting, leaping fiery trap, grabbing Horus's blue Eye |
| B | 51.5–52.9 | ~1754 | Horus kissing Hathor while holding back a guard |
| A | 46.5–48.3 | ~1896 | Guardian/idol holding Horus's glowing blue Eye |
| A | 67.8–71.2 | ~2167 | Osiris's tomb: Bek meets blindfolded shirtless Horus |
| A / B | A 85.7–87.5 / B 19.2–28.5 | ~2244 | Set parting red balcony curtains and rallying red soldiers/scarab chariots in plaza (B); Hathor/dark vortex (A) |
| A | 49.9–51.7 | ~2325 | Set igniting into jackal-god form in dark temple |
| B | 14.5–17.3 | ~2749 | Horus on Ra's solar barge / Ra seated on throne |
| A | 83.2–85.0 | ~3108 | Fiery cavern monster / Sphinx |
| A | 77.5–78.5 | ~3163 | One-eyed Horus outdoors spinning golden staff |
| A | 107.4–119.8 | ~3674–3717 | Horus and Bek at desert labyrinth; two giant sandworms erupting |
| A | 125.9–127.6 | ~3787 | Giant serpent jaws lunging past pillar |
| A / B | A 120.9–122.4 / B 69.0–75.3 | ~3837–3841 | Horus dodging fire / Bek running from white serpent fire |
| B | 30.7–34.3 | ~4339–4345 | Thoth clones in library |
| A | 38.7–42.1 | ~5093 | Sandstorm / enslaved builders hauling stone blocks |
| A / B | A 75.1–76.6, 79.8–82.0 / B 34.3–37.0 | ~5845–5857 | Bek and Zaya against orange-red sky; Horus in tomb; Hathor |
| A | 51.7–53.0 | ~5883 | Winged god diving at night with fiery spear |
| B | 63.6–64.9 | ~5904 | Colossal dark Apophis cloud looming over city |
| A | 98.2–99.9 | ~6581 | Aerial battle on obelisk / armored Horus speaking |
| A | 93.3–94.9 | ~6637 | Set holding blazing fiery spear against storm clouds |
| B | 59.9–60.9 | ~6704 | Bloodied Bek seated against rubble (`"What could I be the god of?"`) |
| B | 8.8–10.5 | ~6887 | Horus in white linen robe before painted Egyptian mural (late-film/epilogue) |
