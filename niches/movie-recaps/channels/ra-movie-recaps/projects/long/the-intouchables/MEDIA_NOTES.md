# Media Notes: *The Intouchables* (2011)

**Verified by:** Gemini, 2026-12-09
**Source (`s1`):** `D:\Movies\Movies\The Intouchables 2011 1080p 10bit BluRay x265 HEVC Hindi.mkv` (`1920x1040`, `24 fps`, `6722.0 s` / `1:52:02`, `yuv420p10le`) `[measured]`
**Main aligned subtitles:** `media/transcript.srt` (`1,503` cues, exact sync to source) `[measured]`

---

## 1. Source Technical & Cleanliness Verification (H6 / G2.7)

- **Frame geometry:** Native `1920x1040` (letterbox bars already cropped). `viewport.fit = "cover"` on a `1920x1080` canvas crops ~20 px from each side `[measured]`.
- **Burned-in subtitles / watermarks:** **None** across all 22 chronological contact sheets (`s01`–`s22`, 15 s spacing) and 7 targeted micro-strips `[observed]`.
- **Excluded logo, title-card, and credit ranges (H6 / G2.7):**
  - `0.0–25.0 s` (`00:00–00:25`): Black lead-in and animated red Gaumont studio logo (`10–20 s`, faded out by `25 s`) `[observed]`.
  - `315.0–435.0 s` (`05:15–07:15`): Opening credits overlaid on the flash-forward night Maserati drive (`GAUMONT présente`, `CANAL+ / TF1`, `Omar SY`, `Ludovico Einaudi`, etc.) `[observed]`. Avoid these shots in the main edit (and we move the car chase to story order at `6030–6075 s` anyway, which has no credit overlays).
  - `448.0–462.0 s` (`07:28–07:42`): Black screen with white `"INTOUCHABLES"` title card (`~450–453 s`) and `"Inspiré d'une histoire vraie."` (`~454–458 s`), fading to black by `462 s` `[observed/measured]`.
  - `6455.0–6503.0 s` (`107:35–108:23`): Real-life archival footage of Philippe Pozzo di Borgo and Abdel Sellou with burned-in French epilogue text cards (`6459–6471 s`, `6495 s`) `[observed]`.
  - `6507.0–6722.0 s` (`108:27–112:02`): Cast/crew end-credit cards (`FRANÇOIS CLUZET / OMAR SY` at `6507–6511 s`, `ERIC TOLEDANO & OLIVIER NAKACHE` at `6515 s`, etc.) followed by scrolling white-on-black credits (`6535–6722 s`) `[observed]`.
- **Safe narrative window:** **`26.0–6454.0 s`** (excluding `315.0–462.0 s` opening credit overlays and title cards; archival epilogue `6455.0–6503.0 s` may be used selectively if needed for Beat 17, but zero frames from `0–25 s` or `6507–6722 s`) `[measured/observed]`.

---

## 2. G0.3 Trailer Inventory (owner: Gemini)

Three official trailers were downloaded (`<=480p` into `media/trailers/`) and matched against a 1 fps film visual index (`film_1fps_32x18.npy`) plus visual verification on `*_shots.jpg` contact sheets:

1. **TMDB / eOnefilms Trailer (`dvdJ--DV0Uo`):** `https://www.youtube.com/watch?v=dvdJ--DV0Uo` — `eOnefilms`, `136.3 s`, `103` segmented shots `[measured]`.
2. **US Weinstein Official Trailer #1 (`34WIbmXkewU`):** `https://www.youtube.com/watch?v=34WIbmXkewU` — `Rotten Tomatoes Trailers` (The Weinstein Company, 2012), `138.2 s`, `101` segmented shots `[measured]`.
   - **Overlap note:** `dvdJ--DV0Uo` and `34WIbmXkewU` are **the same English-territory cut**. `dvdJ--DV0Uo` opens with the Alliance Films logo (`00:00–00:06`), whereas `34WIbmXkewU` opens with the MPAA green-band card (`00:00–00:05`). Every film shot from `00:06` to `02:02` is identical (shifted by ~1 s) `[observed]`.
3. **French Gaumont Trailer w/ English Subtitles (`0RqDiYnFxTk`):** `https://www.youtube.com/watch?v=0RqDiYnFxTk` — `My French Stories` (Gaumont), `111.5 s`, `81` segmented shots `[measured]`. Distinct cut with additional scenes (birthday dance, opera laugh, snow/wheelchair montage).

### 2.1 High-Risk Trailer-Heavy Scenes (for G1.7 / G2.6)

Keep clips from these scenes `<= 2.0 s` (already required by H1) and **never place two trailer shots back-to-back**:

- **Driss's interview & waiting room** (`08:30–12:20` / `510–740 s`): heavily sampled in all three trailers.
- **Mansion tour & bathtub / job offer** (`19:10–22:35` / `1150–1355 s`).
- **Care training (shower/hair & wheelchair lift)** (`23:25–24:00` / `1405–1440 s`) and **burn test** (`28:11–28:25` / `1691–1705 s`).
- **Mail / escort flyer & Driss's grin** (`29:14–29:28` / `1754–1768 s`).
- **Van vs. Maserati** (`34:57–35:56` / `2097–2156 s`) and **relative's warning** (`~35:39–35:56` / `2139–2156 s`).
- **Night Maserati chase & tunnel** (`00:50–02:17` / `50–137 s`, and story-order replay `100:30–101:38` / `6030–6098 s`).
- **Paragliding sequence** (`82:40–84:10` / `4960–5050 s`, especially canopy over Alps and tandem close-ups).
- **Seaside shave** (`103:30–105:11` / `6210–6311 s`, especially the Hitler-moustache gag) and **dawn wheelchair walk** (`60:22–61:15` / `3622–3675 s`, `62:14` / `3734 s`).
- **Birthday dance & opera** (French trailer `0RqDiYnFxTk` only: `71:08–72:56` / `4268–4376 s`, `62:27–62:47` / `3747–3767 s`).

### 2.2 Shot-by-Shot Trailer Table

*(Logos, MPAA green band, award laurels, and black/text title cards are noted as non-film cards; all film timestamps are approximate to +/- 2 s `[measured]` / `[observed]`.)*

| Trailer | Trailer time | Film source time (approx.) | Shot |
|---|---|---|---|
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:00–00:06` | — (card) | Alliance Films logo (`dvdJ`) / MPAA green-band (`34W`) |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:06–00:10` | `09:22–09:36` (`562–576 s`) | Earlier caregiver applicants in study ("...in advanced... and a degree") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:10–00:11` | `08:32` (`512 s`) | Older applicant ("from the Bayre Institute") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:11–00:18` | `10:07–10:25` (`607–625 s`) | Driss barges into interview ("I've had enough!"), Magalie & Philippe |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:18–00:21` | `12:07–12:15` (`727–735 s`) | Philippe & Driss in study ("Do you think I'm waiting...") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:21–00:22` | — (card) | The Weinstein Company logo |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:22–00:23` | `19:12–19:27` (`1152–1167 s`) | Driss walking up to mansion gate & courtyard |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:23–00:28` | `20:58–22:15` (`1258–1335 s`) | Yvonne showing Driss his private room & bathtub |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:28–00:30` | `22:31` (`1351 s`) | Driss flopping onto his bed in boots |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:30–00:31` | `60:22` (`3622 s`) | Driss waking Philippe ("Wake up") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:31–00:38` | `34:57–35:56` (`2097–2156 s`) | Relative's warning at café ("Who's that guy? ... He's strong with arms and legs") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:38–00:39` | `62:14` (`3734 s`) | Driss jogging beside Philippe's fast wheelchair ("You're way too slow!") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:39–00:40` | `48:45` (`2925 s`) | Driss in car / street reaction |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:40–00:42` | `35:39–35:43` (`2139–2143 s`) | Philippe at café ("These street guys have no pity. That's what I want.") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:43–00:46` | `23:28–23:37` (`1408–1417 s`) | Marcelle & Driss lifting Philippe into chair |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:47–00:54` | `28:11–28:24` (`1691–1704 s`) | Burn test: Driss in red polo pouring hot tea over Philippe's legs |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:54–00:59` | `29:14–29:26` (`1754–1766 s`) | Sorting mail ("Can't we create a hooker file?"), Driss grinning |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `00:59–01:03` | `61:11–61:14` (`3671–3674 s`) | Driss pushing Philippe in snow ("...around the world twice") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:03–01:06` | `44:48–44:52` (`2688–2692 s`) | Night café talk |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:06–01:09` | — (card) | `"BASED ON A TRUE STORY"` text card |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:09–01:18` | `01:14–02:17` (`74–137 s`) / `101:27` (`6087 s`) | Night Maserati chase & police pursuit ("You want to split?") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:18–01:23` | `100:30` (`6030 s`) & `81:40` (`4900 s`) | Tunnel drive & Alpine road ("For a breath of fresh air") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:23–01:26` | — (card) | César Award / Best Actor Omar Sy laurel card |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:26–01:37` | `82:43–83:54` (`4963–5034 s`) | Paragliding launch, tandem canopy in Alps, Driss panicking |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:37–01:44` | `103:38–105:11` (`6218–6311 s`) | Seaside shave & Hitler-moustache gag ("That's hideous") |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:44–01:48` | `61:03–61:10` (`3663–3670 s`) | Snowy park walk & pushing wheelchair |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:48–01:55` | `41:00` (`2460 s`), `59:03–59:25`, `30:12` | Emotional beats: panic attack, Driss, Philippe |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `01:55–02:02` | `71:56` (`4316 s`), `62:26–62:30` (`3746–3750 s`) | Magalie at party, Philippe smiling, Seine/bridge, Driss & Philippe laughing |
| `dvdJ--DV0Uo` / `34WIbmXkewU` | `02:02–02:16` | — (card) | Title & release end cards |
| `0RqDiYnFxTk` (FR) | `00:00–00:02` | — (card) | Gaumont red logo |
| `0RqDiYnFxTk` (FR) | `00:02–00:19` | `19:15–22:30` (`1155–1350 s`) | Mansion arrival, grand staircase, tour, job offer ("one month") |
| `0RqDiYnFxTk` (FR) | `00:19–00:26` | `28:12–28:24` (`1692–1704 s`) | Burn test with silver teapot ("You feel nothing?") |
| `0RqDiYnFxTk` (FR) | `00:26–00:39` | `24:38–25:16` (`1478–1516 s`) | Shower foot-cream gag & compression stockings |
| `0RqDiYnFxTk` (FR) | `00:40–00:44` | `23:38–23:39` (`1418–1419 s`) | Lifting Philippe into chair |
| `0RqDiYnFxTk` (FR) | `00:44–00:50` | `29:14–29:26` (`1754–1766 s`) | Escort flyer / mail sorting |
| `0RqDiYnFxTk` (FR) | `00:51–00:54` | `34:57–35:08` (`2097–2108 s`) | Relative's warning at café |
| `0RqDiYnFxTk` (FR) | `00:54–00:57` | — (card) | `"INSPIRÉ D'UNE HISTOIRE VRAIE"` card |
| `0RqDiYnFxTk` (FR) | `00:57–01:01` | `43:50` (`2630 s`), `78:03–78:09` (`4683–4689 s`) | Philippe in hat / car |
| `0RqDiYnFxTk` (FR) | `01:01–01:13` | `00:50–02:04` (`50–124 s`) | Night Maserati chase, tunnel, police escort |
| `0RqDiYnFxTk` (FR) | `01:16–01:21` | `60:47–61:10` (`3647–3670 s`) | Snowy park walk & wheelchair |
| `0RqDiYnFxTk` (FR) | `01:21–01:25` | `83:40–84:07` (`5020–5047 s`) | Paragliding over Alps |
| `0RqDiYnFxTk` (FR) | `01:25–01:31` | `72:15–72:50` (`4335–4370 s`) | Birthday party Earth, Wind & Fire dance |
| `0RqDiYnFxTk` (FR) | `01:30–01:31` | `62:47` (`3767 s`) | Ear massage / opera reaction |
| `0RqDiYnFxTk` (FR) | `01:32–01:34` | `71:08–72:56` (`4268–4376 s`) | Birthday party laugh & dance |
| `0RqDiYnFxTk` (FR) | `01:36–01:39` | `62:27–62:32` (`3747–3752 s`) | Driss & Philippe laughing / Seine walk |
| `0RqDiYnFxTk` (FR) | `01:40–01:46` | `06:28` (`388 s`), `61:14` (`3674 s`), `56:41` (`3401 s`) | Credits bridge / snow walk / final title card `"INTOUCHABLES"` |

---

## 3. Tier 1 Thumbnail Frame Candidates (measured)

All 8 candidates were extracted at native `1920x1040` lossless PNG into `media/thumbnails/` and measured for Rec.709 mean luma (target `95–135`), P95/P05 contrast ratio, base palette, accent hue, and `160 px` readability (`media/thumbnails/thumb_candidates_sheet.jpg`).

| File (`media/thumbnails/`) | Film time | Archetype | Mean luma | Contrast | Base median | Accent hex (% px) | 160 px check & verdict |
|---|---|---|---|---|---|---|---|
| **`thumb_para_4977_launch.png`** | `4977.0 s` (`82:57`) | **B (Aerial)** | **128.4** | 2.8:1 | `#547F95` | `#C56020` (**3.31%**) | **LEAD PICK #1.** Luma already inside `95–135`; vivid orange-blue canopy pops instantly at 160 px over dark ridge & snowy Alps; zero faces to camera; corners clear. Lift micro-contrast in Tier 1 polish. |
| `thumb_para_5052_ridge.png` | `5052.0 s` (`84:12`) | B (Aerial) | 141.1 | 4.5:1 | `#83A199` | `#D2753D` (0.98%) | **Runner-up A.** Crimson-orange canopy upper-left over green/slate ridge; slightly above 135 luma (pull down 10% exposure). |
| `thumb_para_5055_high.png` | `5055.0 s` (`84:15`) | B (Aerial) | 146.0 | 4.9:1 | `#87A5A4` | `#E17F5E` (0.80%) | Wide Alpine horizon, strong contrast, two canopies. |
| `thumb_para_5031_alps.png` | `5031.0 s` (`83:51`) | B (Aerial) | 172.4 | 1.5:1 | `#95BEBD` | `#A9443D` (0.26%) | Very bright snow/sky; canopies are small at 160 px unless cropped/zoomed slightly. |
| `thumb_para_5019_sky.png` | `5019.0 s` (`83:39`) | B (Aerial) | 145.8 | 1.6:1 | `#4F91A2` | `#A17726` (0.55%) | Clean single canopy against blue sky & clouds. |
| `thumb_para_4995_valley.png` | `4995.0 s` (`83:15`) | B (Aerial) | 148.5 | 2.5:1 | `#5A90A0` | `#D79A8C` (0.10%) | Three canopies over misty valley; canopies read smaller at 160 px. |
| **`thumb_sea_6175_dawn.png`** | `6175.0 s` (`102:55`) | **A (Back-turned)** | 141.8 | **18.3:1** | `#A0BAB5` | `#795A42` (0.00%) | **CONCEPT 2 BACKUP.** Driss standing beside Philippe's wheelchair, backs turned facing dawn ocean; natural 18.3:1 contrast, clean silhouette. |
| `thumb_mansion_1210.png` | `1210.0 s` (`20:10`) | A (World) | 58.0 | 11.6:1 | `#3B270F` | `#886131` (4.74%) | Too dark/warm-brown without heavy exposure & cool-grade shift. |

**Recommendation for `brand/long-form.md` §8:** Use **`thumb_para_4977_launch.png`** (`4977.0 s` / `82:57`) for Concept 1 (Tier 1 enhanced still): crop `1920x1040` -> `1920x1080` (`16:9` full-bleed), lift P95/P05 micro-contrast on the snowy peaks and ridge, keep the cool slate-blue base (`#547F95`), and slightly boost the orange-red canopy (`#C56020`) so it hits mobile feed CTR cleanly.

---

## 4. Movie Recaps Burn-Test Variants (per `GEMINI_THUMBNAIL.md`)

**Paired final title:** *Paralyzed French Millionaire Hires a Thief to Take Care of Him*
**Reference only (never copied/traced):** `niches/movie-recaps/research/2026-12-09-intouchables-movierecaps/ZD8J5FBbYIE_thumb.jpg` (`1280x720`, `16.2M` views)

### 4.1 Description of Movie Recaps' Thumbnail (`ZD8J5FBbYIE_thumb.jpg`) `[observed]` / `[measured]`
- **Who & moment:** Driss (standing left-center in a red polo shirt and jeans) pours hot tea from a silver teapot onto the bare shin of Philippe (lying propped on pillows on the right third in a dark navy polo, **eyes closed**) `[observed]`. Matches the early burn-test pour around `~1692.0 s` (`28:12`) in `s1` `[observed]`.
- **Framing & setting:** Tighter crop of the cluttered bedroom (bookshelves, framed photo, lamp, bottles/tray behind the bed) `[observed]`. Nobody looks at the camera `[observed]`.
- **Palette & metrics:** Warm beige/olive interior (`#8D8863` base), red polo + added red leg-scald stain (`#8B1E23`, `10.60%` px), mean luma `107.6`, P95/P05 contrast `6.5:1`, **zero overlaid text or graphics** `[measured]` / `[observed]`.

### 4.2 Equivalent Moment in `s1` `[measured]` / `[observed]`
- Full burn-test window in `s1` spans **`1691.5–1712.8 s`** (`28:11.5–28:32.8`), inspected at `0.25 s` resolution (`media/sheets/strip_burn_fine.jpg`) `[measured]`:
  - `1699.55 s` (`ref_awake.png`): Driss holds the teapot high and pours a clear stream onto Philippe's bare shin with faint rising steam while **Philippe's eyes are open looking calmly at Driss** `[observed]`.
  - `1711.75 s` (`ref_yvonne.png`): **Yvonne** (red-haired housekeeper in a crisp white coat) rushes in beside the bed in alarm while Driss tilts the teapot toward Philippe's leg and Philippe watches calmly `[observed]`.

### 4.3 Our Three `1920x1080` Variants (`media/thumbnails/`)

| Variant (`1920x1080` PNG) | Film time & provenance | Deliberate differences vs. Movie Recaps (`>= 3`) | What it adds beyond the title | Mean luma | Contrast | Base / Accent (% px) | 160 px check & verdict |
|---|---|---|---|---|---|---|---|
| **`thumb_mr_v1.png`** | `1711.75 s` (`28:31.75`), **Tier 1** enhanced `s1` pixels (no AI) | 1. Different second & 3-person moment (Yvonne rushing in alarmed + Philippe awake). 2. Tighter `16:9` crop shifting subjects. 3. Cool desaturated slate-teal room grade (`#777B76`) + soft background depth blur. 4. `17.2:1` contrast, no fake red leg stain. | Adds **shocked witness reaction** (Yvonne's panic vs. Philippe's calm). | `99.3` | **`17.2:1`** | `#777B76` / `#8E0100` (`6.62%`) | Clear at 160 px; Driss's forehead is slightly cropped at top edge (native `1711.75 s` framing). |
| **`thumb_mr_v2.png`** | `1699.55 s` (`28:19.55`), **Tier 2** AI re-staged from `s1` `ref_awake.png` + tone polish | 1. Different moment (`1699.55 s` high pour, Philippe **wide-eyed & calm**). 2. Clear **rising white steam** from teapot & leg so heat reads instantly. 3. Uncluttered slate-teal Parisian bedroom (`#49524B`) + tall French window daylight. 4. `13.3:1` contrast, zero bedroom clutter. | Adds **visceral heat ("steaming") + fearless indifference** (Philippe watches calmly while boiling tea hits his leg). | **`98.6`** | **`13.3:1`** | `#49524B` / `#A3634A` (`7.46%`) | **Cleanest 2-person read at 160 px.** Zero clutter, strong window rim light, natural hands/faces, nobody looking at camera. |
| **`thumb_mr_v3.png`** | `1711.75 s` (`28:31.75`), **Tier 2** AI re-staged from `s1` `ref_yvonne.png` + tone polish | 1. **3-person witness dynamic** (Yvonne in white coat rushing in mid-stride). 2. **Rising white steam** + full-head framing of Driss. 3. Uncluttered cool-slate Parisian room (`#565849`) with overcast doorway backlighting. 4. `12.7:1` contrast, no clutter or fake burn stain. | Adds **social clash & moral panic** (everyone else panics for Philippe; Driss & Philippe stay completely unfazed). | **`97.3`** | **`12.7:1`** | `#565849` / `#A66849` (`7.20%`) | **LEAD PICK.** Strongest storytelling & contrast between Yvonne's panic and Philippe's calm; reads instantly at 160 px. |

**Recommendation:** Use **`thumb_mr_v3.png`** as the lead thumbnail (and test **`thumb_mr_v2.png`** against it in YouTube's Thumbnail Test & Compare). Side-by-side visual verification saved in `media/thumbnails/thumb_mr_compare.jpg`.
