# Replacement Shot Candidates: *The Thing* (2011), Short (`v003`–`v007`)

- **Prepared by:** Gemini, 2026-12-08, for Claude and the user (per [GEMINI_REPLACEMENTS.md](GEMINI_REPLACEMENTS.md)).
- **Channel / Project:** Ra Movie Recaps, Shorts — *"Never Trust Anyone With Perfect Teeth"* (`1080x1080`, `30 fps`).
- **Source:** `D:\Movies\Movies\The.Thing.2011.720p.Bluray.mkv.mkv` (`1280x536`, `23.976 fps`; `536x536` square crop with `crop_x` in `0–744`, where `372` is centre).
- **Preceding / following shots (unchanged):** `v002` (`2557.80–2558.73`, Olav screaming) -> **`v003`–`v007`** -> `v008` (`2174.50–2175.57`, forceps lifting titanium plate from beside Henrik's arm).

## Rule Verification Summary `[measured]`

All 20 candidates (`A`–`D` for each of the 5 cuts) passed automated verification (`niches/movie-recaps/research/2026-12-08-the-thing-replacements/build_deliverables.py`):

1. **Playable window & zero internal cuts:** every candidate window is at least `cut_len + 0.30 s`, verified cut-free across its full `[in, out]` range with `ffmpeg scdet=threshold=2.0` (`detect_cuts(hard=10.0, soft=4.0)`).
2. **Brightness:** cropped `536x536` mid-frame mean luma (`YAVG`, `0–255`) is `59–150` across all 20 candidates (minimum `59.0`; zero candidates under `50`, zero overlap with `DARK` in `build_timeline.py`).
3. **No reuse (`>= 3.25 s` margin):** every candidate interval is `>= 3.25 s` away from all 94 excluded ranges in `GEMINI_REPLACEMENTS.md` (including the 5 replaced shots; none are reused).
4. **No near-duplicates:** all 20 candidates are distinct film shots separated from each other by `>= 3.25 s` across their full `[in, out]` intervals. Any combination of `A`–`D` picks passes `build_timeline.py` with `0` fails.
5. **Spoiler-free:** all 20 candidates come strictly from Act 1 (`755–2293 s`), before any character assimilation reveal or the 4-man suspect lineup.

---

## `v003` (`1.53 s`, frames `158–204`): *"Turns out he wasn't a man at all,"*

- **Contact sheet:** [v003_sheet.jpg](media/replacements/v003/v003_sheet.jpg)
- **Current shot (baseline):** `2075.50–2077.03 s`, `crop_x=392`, `Y=89` `[measured]` — Henrik's face sealed under the milky sac `[observed]`.

| Option | Source in–out (s) | Crop x | Mean luma | Who/what is on screen | Why it fits the line | Notes (cuts nearby, motion, spoiler check) |
|---|---|---|---|---|---|---|
| **A** | `2132.48–2135.78` (`3.30 s`) | `310` | `107.8` `[measured]` (start `106.4`, end `108.5`) | Extreme close-up of Henrik's pale, bloodied copied face and open blue eye emerging from the peeled white sac `[observed]`. | Direct, unmistakable human-face payoff right after Olav's scream (`v002`): shows the "man" isn't human inside `[observed]`. | Cuts at `2132.380` and `2136.009` `[measured]`; slow subtle push/hold; Act 1 autopsy, no spoilers. Still: [v003_A.jpg](media/replacements/v003/v003_A.jpg). |
| **B** | `860.92–863.10` (`2.18 s`) | `372` | `86.6` `[measured]` (start `79.8`, end `94.0`) | Medium close-up of Kate in parka and beanie against bright snow, eyes wide and mouth parted in shock staring down `[observed]`. | Connects a relatable human reaction face directly to the reveal line `[observed]`. | Cuts at `860.820` and `863.200` `[measured]`; eyes flick up slightly mid-shot; Act 1 dig site, no spoilers. Still: [v003_B.jpg](media/replacements/v003/v003_B.jpg). |
| **C** | `2029.75–2032.56` (`2.81 s`) | `520` | `69.5` `[measured]` (start `66.4`, end `70.1`) | Close-up of Kate in the autopsy room staring down-left in quiet horror as the carcass is opened `[observed]`. | Places Kate's shocked reaction directly inside the autopsy scene before `v008` `[observed]`. | Cuts at `2029.653` and `2032.656` `[measured]`; steady close-up; Act 1 autopsy, no spoilers. Still: [v003_C.jpg](media/replacements/v003/v003_C.jpg). |
| **D** | `866.40–869.18` (`2.78 s`) | `240` | `73.1` `[measured]` (start `74.2`, end `73.1`) | Medium close-up of a bearded crewman in a fur-lined hood (`unclear` character name) staring down in disbelief at the dig site `[observed]`. | Strong male reaction face if alternating gender/framing after `v002` `[observed]`. | Shot starts at `864.84` (`866.40` keeps `>= 3.25 s` gap from `v003 B`), cut at `869.280` `[measured]`; steady; Act 1 dig site, no spoilers. Still: [v003_D.jpg](media/replacements/v003/v003_D.jpg). |

---

## `v004` (`1.50 s`, frames `204–249`): *"but a creature frozen in the ice"*

- **Contact sheet:** [v004_sheet.jpg](media/replacements/v004/v004_sheet.jpg)
- **Current shot (baseline):** `2001.40–2002.90 s`, `crop_x=462`, `Y=75` `[measured]` — creature's hooked claw and red cavity `[observed]`.

| Option | Source in–out (s) | Crop x | Mean luma | Who/what is on screen | Why it fits the line | Notes (cuts nearby, motion, spoiler check) |
|---|---|---|---|---|---|---|
| **A** | `1163.68–1167.00` (`3.32 s`) | `372` | `75.1` `[measured]` (start `69.3`, end `77.0`) | Translucent glowing blue ice block with the dark creature silhouette suspended inside; team members appear behind the top edge near the end `[observed]`. | Literal, phone-readable image of the creature frozen inside the ice block `[observed]`. | Cut at `1163.58`, continues to `1174.84` (`1167.00` trimmed for clean 3.32 s window) `[measured]`; slow tilt up; Act 1 shed, no spoilers. Still: [v004_A.jpg](media/replacements/v004/v004_A.jpg). |
| **B** | `1096.44–1103.84` (`7.40 s`) | `280` | `59.0` `[measured]` (start `56.7`, end `59.4`) | Crewman (`unclear` name) and bearded Norwegian in brown parka leaning closely over the glowing blue ice block, peering down into it `[observed]`. | Puts human faces directly over the ice block, connecting people to the frozen specimen `[observed]`. | Cuts at `1096.34` and `1103.94` `[measured]`; slow lean-in; Act 1 shed, no spoilers. Still: [v004_B.jpg](media/replacements/v004/v004_B.jpg). |
| **C** | `1486.38–1489.01` (`2.63 s`) | `450` | `61.5` `[measured]` (start `58.6`, end `63.6`) | Derek (in grey jacket and beanie) looking back in alarm right beside the glowing blue ice block `[observed]`. | Pairs an expressive human fear reaction with the thawing ice block right behind him `[observed]`. | Cuts at `1486.28` and `1489.11` `[measured]`; quick head turn; Act 1 breakout build-up, no spoilers. Still: [v004_C.jpg](media/replacements/v004/v004_C.jpg). |
| **D** | `1079.34–1082.98` (`3.64 s`) | `372` | `102.0` `[measured]` (start `101.8`, end `90.5`) | Bright wide-medium shot of the giant rectangular ice block on a table with a dark creature silhouette inside and crewmen gathered behind `[observed]`. | Brightest, clearest establishing shot of the whole ice block and crew inspecting it `[observed]`. | Cuts at `1079.24` and `1083.08` `[measured]`; slow push; Act 1 shed, no spoilers. Still: [v004_D.jpg](media/replacements/v004/v004_D.jpg). |

---

## `v005` (`1.53 s`, frames `249–295`): *"for one hundred thousand years."*

- **Contact sheet:** [v005_sheet.jpg](media/replacements/v005/v005_sheet.jpg)
- **Current shot (baseline):** `2296.45–2297.98 s`, `crop_x=250`, `Y=139` `[measured]` — empty bright Antarctic mountains `[observed]`.

| Option | Source in–out (s) | Crop x | Mean luma | Who/what is on screen | Why it fits the line | Notes (cuts nearby, motion, spoiler check) |
|---|---|---|---|---|---|---|
| **A** | `885.32–890.83` (`5.51 s`) | `372` | `89.9` `[measured]` (start `90.7`, end `89.2`) | High-angle shot looking straight down through cracked blue ice at the massive dark silhouette of the buried alien craft/wing `[observed]`. | Visually sells deep geological time ("100,000 years") buried under the ice sheet `[observed]`. | Cuts at `885.22` and `890.93` `[measured]`; steady overhead push; Act 1 dig site, no spoilers. Still: [v005_A.jpg](media/replacements/v005/v005_A.jpg). |
| **B** | `1151.58–1157.77` (`6.19 s`) | `372` | `59.0` `[measured]` (start `59.3`, end `61.6`) | Two-shot of a bearded crewman in brown parka and Kate (back-of-head/side) peering down intently at the ice block; crewman turns at end `[observed]`. | Puts a clear human face on the discovery/age line; best in the first `2.0 s` (`1151.58–1153.5`) before he turns `[observed]`. | Cuts at `1151.48` and `1157.87` `[measured]`; crewman turns away after `~1155 s`; Act 1 shed, no spoilers. Still: [v005_B.jpg](media/replacements/v005/v005_B.jpg). |
| **C** | `1056.91–1060.67` (`3.76 s`) | `300` | `133.9` `[measured]` (start `135.8`, end `129.5`) | Bright daylight exterior of a yellow snowcat hauling the giant excavated ice block under a tarp, with a crewman visible at top-right near the end `[observed]`. | Shows the massive scale of the 100,000-year-old ice block being dragged out of the glacier `[observed]`. | Cuts at `1056.81` and `1060.77` `[measured]`; steady tracking pan; Act 1 exterior, no spoilers. Still: [v005_C.jpg](media/replacements/v005/v005_C.jpg). |
| **D** | `1185.20–1190.80` (`5.60 s`) | `372` | `92.1` `[measured]` (start `86.2`, end `99.7`) | Close-up of a metal drill bit boring down into the ancient blue ice block, kicking up ice chips and meltwater `[observed]`. | Kinetic, tactile science/excavation shot bridging the frozen creature (`v004`) to the microscope beat (`v006`) `[observed]`. | Cuts at `1185.10` and `1190.90` `[measured]`; active drilling motion; Act 1 shed, no spoilers. Still: [v005_D.jpg](media/replacements/v005/v005_D.jpg). |

---

## `v006` (`1.90 s`, frames `295–352`): *"And it could copy any living thing,"*

- **Contact sheet:** [v006_sheet.jpg](media/replacements/v006/v006_sheet.jpg)
- **Current shot (baseline):** `2270.30–2272.20 s`, `crop_x=372`, `Y=142` `[measured]` — microscope POV of alien cells latching onto Henrik's cells `[observed]`.

| Option | Source in–out (s) | Crop x | Mean luma | Who/what is on screen | Why it fits the line | Notes (cuts nearby, motion, spoiler check) |
|---|---|---|---|---|---|---|
| **A** | `2237.92–2243.72` (`5.80 s`) | `470` | `82.7` `[measured]` (start `92.0`, end `73.2`) | Tight profile close-up of Kate looking into the binocular microscope eyepieces against a bright lab window `[observed]`. | Puts Kate's face directly on the science beat and leads naturally into the microscope cell POV (`v007 A`) `[observed]`. | Cuts at `2237.82` and `2243.82` `[measured]`; slight lean-in; Act 1 lab, no spoilers. Still: [v006_A.jpg](media/replacements/v006/v006_A.jpg). |
| **B** | `2284.30–2286.60` (`2.30 s`) | `400` | `86.7` `[measured]` (start `86.6`, end `86.0`) | Tight close-up of Adam in plaid shirt looking down/left at the microscope in stunned disbelief `[observed]`. | Expressive human reaction to seeing the cells replicate; stays on his face for the full `2.30 s` window `[observed]`. | Cut at `2284.20`, shot ends at `2288.16` (trimmed at `2286.60` before he turns away) `[measured]`; Act 1 lab, no spoilers. Still: [v006_B.jpg](media/replacements/v006/v006_B.jpg). |
| **C** | `2106.91–2111.05` (`4.14 s`) | `300` | `97.9` `[measured]` (start `96.7`, end `99.4`) | Close-up of Henrik's pale, intact copied human face inside the wet translucent sac in the autopsy cavity `[observed]`. | Literal visual proof that it copied a human being (`"copy any living thing"`), best if `v003` uses a reaction face (`B` or `C`) `[observed]`. | Cuts at `2106.81` and `2111.15` `[measured]`; steady; Act 1 autopsy, no spoilers. Still: [v006_C.jpg](media/replacements/v006/v006_C.jpg). |
| **D** | `2253.60–2256.65` (`3.05 s`) | `430` | `58.9` `[measured]` (start `58.0`, end `58.0`) | Medium close-up of Kate looking forward with tense, dawning realization in the lab `[observed]`. | Clean frontal face of Kate reacting to the cellular mimicry discovery `[observed]`. | Cuts at `2253.50` and `2256.75` `[measured]`; steady; Act 1 lab, no spoilers. Still: [v006_D.jpg](media/replacements/v006/v006_D.jpg). |

---

## `v007` (`0.80 s`, frames `352–376`): *"cell by cell."*

- **Contact sheet:** [v007_sheet.jpg](media/replacements/v007/v007_sheet.jpg)
- **Current shot (baseline):** `2275.50–2276.30 s`, `crop_x=362`, `Y=138` `[measured]` — microscope POV of an alien cell turning into a copy of a human cell `[observed]`.

| Option | Source in–out (s) | Crop x | Mean luma | Who/what is on screen | Why it fits the line | Notes (cuts nearby, motion, spoiler check) |
|---|---|---|---|---|---|---|
| **A** | `2259.95–2263.29` (`3.34 s`) | `372` | `150.4` `[measured]` (start `149.5`, end `150.0`) | Bright, razor-sharp microscope POV of spiky alien cells surrounding smooth round human cells `[observed]`. | Literal `0.80 s` payoff for `"cell by cell."` — works best paired right after Kate (`v006 A`) or Adam (`v006 B`) at the microscope `[observed]`. | Shot starts at `2258.67`, cut at `2263.39` (`2259.95` keeps `>= 3.25 s` gap from `v006 D`) `[measured]`; Act 1 lab, no spoilers. Still: [v007_A.jpg](media/replacements/v007/v007_A.jpg). |
| **B** | `2290.55–2292.36` (`1.81 s`) | `130` | `90.0` `[measured]` (start `90.6`, end `89.9`) | Close-up of Adam looking stunned and terrified in the bright lab (`"They're imitating him"` beat) `[observed]`. | Human horror reaction if `v006` uses Henrik's copied face (`C`) or Kate (`A`/`D`) `[observed]`. | Cuts at `2290.45` and `2292.46` `[measured]`; steady close-up; Act 1 lab, no spoilers. Still: [v007_B.jpg](media/replacements/v007/v007_B.jpg). |
| **C** | `2247.30–2249.61` (`2.31 s`) | `280` | `60.5` `[measured]` (start `60.0`, end `58.9`) | Close-up of Kate looking toward Adam with grim realization (`"I think you should take a look at this"`) `[observed]`. | Strong human realization beat if `v006` already shows Henrik's copied face (`C`) or Adam (`B`) `[observed]`. | Cuts at `2247.20` and `2249.71` `[measured]`; steady; Act 1 lab, no spoilers. Still: [v007_C.jpg](media/replacements/v007/v007_C.jpg). |
| **D** | `2091.02–2093.83` (`2.81 s`) | `250` | `95.7` `[measured]` (start `104.1`, end `92.8`) | Close-up of gloved fingers peeling the translucent white membrane off Henrik's pale, copied human face `[observed]`. | Visceral reveal of a copied human face underneath, if avoiding microscope POV entirely `[observed]`. | Cuts at `2090.92` and `2093.93` `[measured]`; peeling motion across frame; Act 1 autopsy, no spoilers. Still: [v007_D.jpg](media/replacements/v007/v007_D.jpg). |

### Note on `v006–v007` pairing (microscope + human reaction)

Pairing **Kate at the microscope (`v006 A`) -> microscope cells (`v007 A`)** works noticeably better than the current double-microscope stretch (`v006` + `v007`). Putting Kate on screen for the `1.90 s` line (*"And it could copy any living thing,"*) anchors the science beat in a recognizable person, and cutting to the `0.80 s` cell POV on *"cell by cell."* lands as an eye-line match rather than a static abstract diagram.

---

## Top Pick per Cut

1. **`v003` -> Option `A` (`2132.48 s`, `x=310`)** — Henrik's unburned copied face emerging from the peeled sac (`Y=108`). It delivers an immediate human-face shock right after Olav's scream (`v002`) and makes *"Turns out he wasn't a man at all,"* visceral and readable on a phone. (Runner-up if you prefer a reaction face first: **`B`**, Kate at `860.92 s`).
2. **`v004` -> Option `B` (`1096.44 s`, `x=280`)** or **`A` (`1163.68 s`, `x=372`)** — Pick **`B`** if you want human faces leaning over the glowing blue ice block (`Y=59`), or **`A`** if you want the clearest silhouette of the creature suspended inside the glowing blue ice (`Y=75`) right after Henrik's face in `v003 A`.
3. **`v005` -> Option `B` (`1151.58 s`, `x=372`)** or **`A` (`885.32 s`, `x=372`)** — **`B`** puts two human faces peering down into the ice (`Y=59`, strong in the first `1.53 s`), while **`A`** (`885.32 s`, `Y=90`) gives the epic buried-craft-in-blue-ice reveal for *"for one hundred thousand years."* (If choosing `v004 A`, `v005 B` alternates cleanly between creature-in-ice and human faces; if choosing `v004 B`, `v005 A` or `v005 C` avoids back-to-back shed two-shots).
4. **`v006` -> Option `A` (`2237.92 s`, `x=470`)** — Kate looking into the microscope eyepieces (`Y=83`). Puts a human face on *"And it could copy any living thing,"* and sets up the eye-line cut into `v007 A`.
5. **`v007` -> Option `A` (`2259.95 s`, `x=372`)** — Crisp, bright microscope POV of spiky alien cells surrounding human cells (`Y=150`), trimmed to `0.80 s` on *"cell by cell."* (If you want zero microscope POV shots at all, pick **`B`**, Adam stunned at `2290.55 s`).
