# Cut Review: Gods of Egypt (2016), Short

- **Author:** Gemini (Antigravity)
- **Date:** 2026-12-07
- **Channel / Format:** Ra Movie Recaps / Shorts (`brand/short-form.md` + `movie-recaps-shorts`)
- **Inputs reviewed:**
  - `out/preview_captions.mp4` (`540p`, `20 fps`, `8.6 MB`, master audio + burned-in caption overlay) `[observed]`
  - `timeline.json`, `build_timeline.py`, `captions/captions.json`, `media/vo/n01.wav`–`n41.wav`, `media/scene_cuts.json` `[measured]`
  - Contact sheets in `media/frames/`: `horn_664_700.jpg`, `coup_625_745.jpg`, `stab_766_802.jpg`, `stab_check_775_780.jpg`, `coup_745_865.jpg`, `spear_884_902.jpg`, `coup_865_985.jpg`, `shields_982_1018.jpg`, `eyes_1010_1082.jpg`, `mercy_1054_1094.jpg` `[observed]`
- **Tagging convention:** `[measured]` = computed from `timeline.json`, `captions/captions.json`, `media/vo/n*.wav`, or `media/scene_cuts.json`; `[observed]` = directly seen/heard in `out/preview_captions.mp4` and the `media/frames/` contact sheets.

## Verdict: Ready for CapCut after 2 small polish fixes (0 must-fix blockers)

**Re-check (fixed cut, 2026-12-07):** All 8 must-fix items, the new golden-Horus hook, the `v002`/`v093` back-of-head swaps, the stab readability fix (`v048`), the `109.97–115.00 s` rebuild, and all five caption-drift lines now pass (`103` clips, median `1.40 s`, max `1.93 s`, zero 1-frame flashes `[measured + observed]`). Two small **should-fix** items remain for Claude before CapCut: (1) `v036` (`52.87–54.47 s`) still shows the back of the king's head during his backstory, and (2) the ending bed still swells `+16.2 dB` (`-24.3` to `-8.1 dBFS`) right after `n41` ends because the ducker releases faster than the `0.45 s` `fade_out` (`[measured + observed]`). Two additional face-overlap captions (`v054`, `v100`) are flagged for the user's CapCut pass alongside `v059`.

*(First-pass summary, pre-fix: `101` clips, 8 must-fix and 9 should-fix items — all resolved below except the 2 minor items Claude intentionally left unchanged.)*

---

## Priority Fix List (sorted by timeline second)

All suggested swaps preserve `< 2.0 s` per clip, `>= 3.0 s` forward skips between consecutive same-source shots, and `G1.7`/`G2.6` non-trailer boundaries.

| Timeline (s) | Shot | Severity | What's wrong | Suggested fix |
|---|---|---|---|---|
| `8.67–10.23` | `v006` | Should fix | `src 947.50–949.07` is a heavily motion-blurred CGI falcon/beast streak on *"bled liquid gold"* `[observed]`. | Swap to a crisp golden winged-god shot (e.g., `994.50–995.80` at `x=560`, outside trailer zones) or a clearer gold-blood/god-form frame. |
| `15.30–16.70` | `v010` | Should fix | At `x=420`, the king is pushed to the far right edge with his crown and face clipped `[observed]`. | Shift crop right to `x=740` (range `720–800`). |
| `38.87–40.47` | `v026` | **Must fix** | Wrong action: `src 693.30–694.90` shows Set's back facing the crowd and statue while narration says *"But the moment Horus blew it"* — Horus is not even in frame `[observed]`. | Swap to `src 687.00–688.60` at `x=100` (Horus actually blowing the horn on the left side of the dais on `horn_664_700.jpg`); leaves a `+3.10 s` skip before `v027` (`691.70`). |
| `50.47–51.70` | `v034` | Minor | Note says `"Set levels his spear"`, but `src 741.90–743.13` shows Set standing beside a drum with no spear visible `[observed]`. Still reads passably as a confrontation beat. | Optional swap if a spear-challenge shot exists around `745–751 s` (`743.1–749.5 s` is **unclear**, falling between sheet frames). |
| `64.30–65.30` | `v044` | Should fix | At `x=650`, the king stepping toward Set is half-clipped on the far right edge while Horus sits centered behind him `[observed]`. | Shift crop right to `x=800` (range `780–850`). |
| `65.30–66.20` | `v045` | **Must fix** | Cutaway to an unnamed goddess (Isis, `src 753.60–754.50`) lands directly on *"and Set pulled him into a hug"*, contradicting the words and risking confusion with Hathor `[observed]`. | Replace with an earlier closing-distance or brother-embrace shot (e.g., `src 772.32–773.07` if `v054` uses another angle, or trim `v045` and extend `v044` while staying `<= 771.64` before `clip2` at `774.64`). |
| `67.60–68.07` | `v047` | Should fix | At `0.47 s` (`src 771.45–771.92`) `[measured]`, Horus's reaction cutaway is a subliminal flash too brief to register cleanly `[observed]`. | Lengthen to `~0.58–0.70 s` (e.g., `771.44–772.02` is `0.58 s` between scene cuts, still `4.13 s` before `776.15`). |
| `68.07–69.97` | `v048` | **Must fix** | The dagger stab is unreadable `[observed]`. The blade-entry insert (`776.15–776.53`) is only `0.38 s` `[measured]`; starting late at `776.25` combined with the `68.066 s` `tmix` smear blurs the blade out, and after the `776.53` cut `x=400` clips the stabbed king off the right edge as he reels back `[observed]`. | Start `v048` at `776.15`, disable the `68.066 s` `tmix` smear on this cut, and shift crop right to `x=520` so both Set and the reeling king remain inside the square frame. |
| `73.50–74.60` | `v052` | Should fix | Note says `"Set with the dagger"`, but at `x=270` Set and the dagger are pushed off the right edge while a background extra fills the left half `[observed]`. | Shift crop right to `x=540` (range `520–560`) to center Set holding the dagger. |
| `84.37–85.67` | `v060` | **Must fix** | Wrong character: `src 867.70–869.00` shows Set standing alone with a spear and shield while narration says *"Then he [Horus] grabbed a spear and hurled it at his uncle"* `[observed]`. Immediately followed by `v061` (`85.67–86.67`, `src 885.90–886.90`) where Horus only glances back with no spear visible `[observed]`. | Swap `v060` to Horus with the spear (e.g., `src 871.00–872.30` or `874.50–875.80` on `coup_865_985.jpg`) and `v061` to Horus raising/aiming the spear (`src 888.20–889.20` at `x=560` or `890.60–891.23` wind-up, keeping a `>= 3.0 s` skip before `v062`). |
| `86.67–88.57` | `v062` | Should fix | Crosses 4 source cuts (`891.23, 891.60, 891.93, 892.35`) inside `1.90 s` `[measured]`, producing a strobing jumble where the final `0.15 s` flashes to a wide shot `[observed]`. | Hold the clean shield-impact span `891.23–892.35` (`1.12 s`) at `x=480–520` and drop the trailing `892.35` cut. |
| `88.57–90.10` | `v063` | Should fix | Crosses source cut `888.18` `[measured]`, causing a `0.27 s` flash of Horus (`888.18–888.45`) right before Clip 3 opens on Horus (`894.38`) `[observed]`. Also Set + shield sit slightly right at `x=480` `[observed]`. | End `v063` at `888.15` (`1.23 s`) and shift crop right to `x=560`. |
| `93.17–94.27` | `v066` | Minor | Horus's head is grazed at the left edge during combat (`x=560`) `[observed]`. | Nudge crop left to `x=480`. |
| `94.27–95.93` | `v067` | Should fix | Shows the back of Set's head walking away (`src 921.10–922.77`, `x=300`) during Set's crucial provocation (*"asking if he was even the king's real son"*) `[observed]`. | Swap to a front-facing mocking Set shot (check `923.2–925.2` after the `923.17` cut — currently **unclear** because `923.2–925.2` falls between sheet frames). |
| `100.10–101.30` | `v071` | Should fix | Black-armored Set is pushed to the far left edge with his right arm/shoulder clipped (`x=800`) `[observed]`. | Shift crop left to `x=500` (range `480–520`). |
| `101.30–102.40` | `v072` | Should fix | Black beast is pushed toward the right edge (`x=400`), and the final `0.28 s` after cut `996.87` flashes to bright golden shields `[observed + measured]`. | Shift crop right to `x=560` and end before cut `996.87` (e.g., `995.75–996.85`). |
| `102.40–103.70` | `v073` | Should fix | Crosses 3 rapid cuts (`1004.05, 1004.55, 1004.67`) in `1.30 s` `[measured]`, reading as an indistinct dark blur `[observed]`. | Replace with a single clean shot (`1002.80–1004.05` beast strike at `x=560`, or `1000.60–1001.90` wide clash of winged Horus vs black beast at `x=520`). |
| `107.33–108.83` | `v077` | Minor | Crosses cut `967.34` `[measured]` in a fast blurry mid-air clash where it is hard to tell Set is overpowering Horus `[observed]`. | Optional swap to a cleaner single-shot hit (e.g., `1002.0–1003.3` if unused by `v073`). |
| `109.97–110.93` | `v079` | **Must fix** | Wrong character: `src 1013.15–1014.12` shows Nephthys's purple-feathered wings draped over a body with Hathor in the background, not Horus crashing onto the marble floor `[observed]`. | Swap to `src 1012.15–1013.05` (`0.90 s`, Horus flat on his back on the marble floor, clear of trailer `1008.5–1012.1`) at `x=560`. |
| `113.73–115.00` | `v082` | **Must fix** | Contradicts narration: cuts to Hathor and Thoth (`src 878.95–880.22`) while narration says *"standing over his broken nephew"* `[observed]`. Also unnecessary for the 3.0 s skip rule: `v081` (`1015.95–1017.05`) already ends `5.85 s` before `clip4` (`1022.90`) `[measured]`. | Remove `v082` and redistribute its `1.27 s` across `v080` and `v081` (`1018.95 -> 1022.90` = `+3.95 s`, `1017.05 -> 1022.90` = `+5.85 s`, both safe). |
| `121.83–123.03` | `v088` | **Must fix** | Continuity error + cut-crossing: `src 1027.90–1029.10` (crosses `1028.24` `[measured]`) is pre-blinding footage where Horus still has both eyes intact, right after we watched his eyes torn out `[observed]`. Captions also cross Horus's mouth `[observed]`. | Swap to post-blinding agony `src 1052.65–1054.05` (`x=420`, currently at `v091`), and fill `v091` with another blinded-Horus reaction (check `1045.10–1046.00` before the `1046.05` cut). |
| `123.03–124.50` | `v089` | **Must fix** | Set's palm and the eyes are completely below the bottom of the frame (`src 1048.15–1049.62`, full `h=800` crop) while narration says *"as Set held them in his palm"* `[observed]`. Whether a palm-with-eyes close-up exists at `1045.0–1050.8 s` is **unclear** (falls between sheet frames on `eyes_1010_1082.jpg`). | Inspect `1045.0–1050.8 s` for a palm shot; if none exists, use `1042.80–1044.00` (Set's hands holding the glowing eyes; `v088` sits in between `v086` and `v089`, check `check.py` duplicate/rewind rules). |
| `127.30–128.70` | `v092` | Should fix | Crosses cut `1058.35` `[measured]`, switching after `0.93 s` from Hathor screaming (`1057.42–1058.35`, strong framing at `x=560`) to Set from behind with his staff, which then jump-cuts directly into `v093` (also Set from behind) `[observed]`. | End `v092` at `1058.35` (`0.93 s`) and start `v093` immediately after. |
| `134.30–135.50` | `v097` | **Must fix** | Wrong character: `src 1046.10–1047.30` shows a crying winged goddess (Nephthys, golden headdress and purple-gold wings), not eyeless Horus on the floor, while narration says *"Horus could only whisper an apology to his dead father"* `[observed]`. | Use `src 1074.60–1076.30` (where Horus actually whispers `"Forgive me, Father"`, `1074.96–1076.56`) or reorder `v096`/`v097` so both shots on `n40` show blinded Horus (`1052.65` + `1075.50`, `> 3.0 s` apart). |
| `135.50–136.63` | `v098` | Should fix | Dead Osiris's face is cut in half on the right edge (`x=300`) while Horus's shoulder fills the left half `[observed]`. | Shift crop right to `x=500` (range `480–520`). |
| `138.33–140.03` | `v100` | Should fix | On the closing open-loop shot, Hathor is pushed near the right edge (`x=480`) while kneeling background extras fill the left half `[observed]`. | Shift crop right to `x=760` (range `720–800`) to center Hathor. |

---

## Detailed Findings by Review Area

### 1. Picture vs Narration

- **Who's who (`24–34 s` and `61–76 s`):** Clear overall `[observed]`. Set (dark armor, beard), Horus (gold armor, clean-shaven), and the king (crowned, older) remain visually distinct in both stretches. The two risks are `v045` (`65.30–66.20 s`, cutting to Isis right on Set pulling the king into a hug) and `v079`/`v097` (showing Nephthys instead of Horus).
- **The dagger (`67.6–70.0 s`):** **Needs fix (`v048`)** `[observed]`. The stab insert (`776.15–776.53`, `0.38 s` `[measured]`) is blurred out by the late `776.25` in-point and `68.066 s` `tmix` smear, and the king's reaction is clipped off the right edge. The blade lands early in the `n20` line before *"plunged a dagger"* finishes, and is hard to read without the smear removed and `x` shifted to `520`.
- **The crown (`71.3–72.5 s`):** **Works cleanly** `[observed]`. The golden crown lands on the marble floor on `v050` (`71.33–72.53 s`) right as the narrator says *"and his crown hit the floor"*.
- **The transformation (`96.7–103.6 s`):** **Mostly clear, needs crop/cut polish** `[observed]`. Horus forming golden armor (`v069`) and taking wing (`v070`) reads clearly, and Set transforming into the black armor (`v071`) and red-eyed black beast (`v072`) communicates the contrast well once `v071` (`x=800 -> 500`), `v072` (`x=400 -> 560`, drop trailing cut), and `v073` (3 rapid cuts) are cleaned up.
- **The eyes (`116.7–124.4 s`):** **Needs two fixes (`v088`, `v089`)** `[observed]`. `v084` (pinning), `v085` (tearing), and `v086` (glowing eyes) read strongly and land on *"tore out both of his glowing eyes"*. However, `v088` reverts to pre-blinding Horus with intact eyes, and `v089` crops out Set's palm entirely during *"as Set held them in his palm"*.
- **Deliberate out-of-order cutaways:**
  - `75.93 s` (`v054`, embrace under *"trust him"*): **Works well** — plays cleanly as an ironic flashback `[observed]`.
  - `113.73 s` (`v082`, Hathor under *"standing over his broken nephew"*): **Confusing / unnecessary** — breaks spatial logic right before Clip 4 and is not required for the 3.0 s skip rule (`v081` is already `5.85 s` clear of `clip4`) `[observed + measured]`.
  - `135.50 s` (`v098`, dead father under *"to his dead father"*): **Concept works**, only needs `x=300 -> 500` so Osiris's face is visible `[observed]`.

### 2. The Four Film Lines

All four film lines (`v028` at `41.47–43.40 s`, `v046` at `66.20–67.60 s`, `v064` at `90.10–91.87 s`, `v083` at `115.00–116.53 s`) pass lip sync, boundary cleanliness, and handoff continuity `[observed]`.

- **Clip 1 (`41.47–43.40 s`):** Clean lip sync, zero clipped syllables, zero stray crowd noise; crisp handoff into `n12` right on the music drop `[observed]`.
- **Clip 2 (`66.20–67.60 s`):** Whispered *"I love you, too, brother"* is clean and unclipped with no stab transient bleeding into the tail `[observed]`. Because it is a whisper, it sits slightly closer to the `+6 dB` lifted bed than Clips 1/3/4, though every word remains intelligible `[observed]`.
- **Clip 3 (`90.10–91.87 s`):** Clean lip sync and boundary, zero stray sound from neighboring action shots, smooth handoff into `n29` `[observed]`.
- **Clip 4 (`115.00–116.53 s`):** Clean isolation of *"You're not fit to be King."*, no spillover from *"And do all Egypt a favor"*, strong handoff into `n35` `[observed]`.

### 3. Framing

- **Hook (`0.00–1.73 s`, `v000`, `x=530`):** **Strong first frame** `[observed]`. Horus's profile on the left and the crowned king facing camera on the right fill the square well without clipping.
- **The 8 cut-crossing shots flagged in `GEMINI_CUT_REVIEW.md` §3:**
  - `v048` (`68.07–69.97 s`, `x=400`): **Fail** — king clipped on right after `776.53` cut; move to `x=520` `[observed]`.
  - `v062` (`86.67–88.57 s`, `x=450`): **Needs trim** — shield fire stays centered, but 4 rapid cuts create strobe and a `0.15 s` wide-shot flash; trim to `891.23–892.35` at `x=480–520` `[observed + measured]`.
  - `v063` (`88.57–90.10 s`, `x=480`): **Needs trim + nudge** — `0.27 s` flash of Horus after `888.18` cut, Set slightly right; end at `888.15` and set `x=560` `[observed + measured]`.
  - `v072` (`101.30–102.40 s`, `x=400`): **Fail** — beast pushed right, `0.28 s` golden-shield flash at tail; end at `996.85` and set `x=560` `[observed + measured]`.
  - `v073` (`102.40–103.70 s`, `x=460`): **Fail** — 3 cuts inside `1.30 s` produce an unreadable dark blur; replace with single shot `1002.80–1004.05` or `1000.60–1001.90` `[observed + measured]`.
  - `v077` (`107.33–108.83 s`, `x=560`): **Passable / minor** — stays mostly centered across `967.34`, though action is blurred `[observed]`.
  - `v088` (`121.83–123.03 s`, `x=300`): **Fail** — continuity mismatch (intact eyes) + crosses `1028.24` `[observed + measured]`.
  - `v092` (`127.30–128.70 s`, `x=560`): **Needs trim** — `0.93 s` Hathor scream is well-framed, but `0.47 s` tail after `1058.35` jump-cuts into `v093`; end at `1058.35` `[observed + measured]`.
- **Additional framing issues found:** `v010` (`x=420 -> 740`), `v044` (`x=650 -> 800`), `v052` (`x=270 -> 540`), `v066` (`x=560 -> 480`), `v071` (`x=800 -> 500`), `v089` (palm below frame), `v098` (`x=300 -> 500`), `v100` (`x=480 -> 760`) `[observed]`.

### 4. Pacing

- Overall `1.40 s` median rhythm flows well and does not feel exhausting `[observed]`.
- **Subliminal flash:** `v047` (`67.60–68.07 s`, `0.47 s`) is noticeably too short to read `[observed + measured]`.
- **Busy/strobing stretch:** `86.67–90.10 s` (`v062` + `v063`) and `101.30–103.70 s` (`v072` + `v073`) feel jumbled solely because single timeline clips cross internal film cuts; trimming to single shots will make `96–110 s` read cleanly `[observed + measured]`.
- **Jump cut:** `v092` (`128.23–128.70 s` tail) into `v093` cuts from Set's back to Set's back `[observed]`.

### 5. Music

- **43.4–43.6 s drop:** Lands dead-on at the start of `n12` right out of Clip 1 (`"I think someone heard you."`) `[observed]`.
- **Intro (`0–19 s`, `+7 dB` lift):** Gives the hook and setup solid rhythmic tension and pulse without crowding the narrator `[observed]`.
- **Peak (`91–129 s`):** Zero masked or unintelligible words across `n29`–`n39` or Clip 4 `[observed]`.
- **Ending (`140.0 s`):** Feels slightly abrupt `[observed]`. Because narration (`n41`) ends at `139.52 s` `[measured]`, the ducker (`0.25 s` fade) begins swelling the bed up during the `0.50 s` tail right before the `0.15 s` `fade_out` chops it off `[measured + observed]`. Suggest keeping the bed ducked across the final `0.5 s` with a `0.35–0.45 s` smooth fade-out (or landing the cut on a clean heartbeat pulse without swelling back up).

### 6. Captions

- Confirmed zero captions appear over any of the four film lines `[observed]`.
- **Timing drift (`> 0.2 s`):** Measured against internal VO silences in `media/vo/n*.wav` vs `captions/captions.json` word breaks `[measured]` and confirmed visually `[observed]`:
  - `n40` (`132.49 s`): Runs **`~0.39 s` early** (`KINGDOM,` ends at `1.17 s` in `captions.json`, whereas the audio pause starts at `1.38–1.68 s`; `"BLIND AND WITHOUT A KINGDOM"` runs ahead of speech) `[measured + observed]`.
  - `n16` (`52.87 s`): Runs **`~0.20–0.25 s` early** across *"for a thousand years, the king had ruled..."* (`YEARS,` ends `1.61 s` vs `1.82–1.98 s` audio pause) `[measured + observed]`.
  - `n31` (`96.69 s`): Runs **`~0.22–0.24 s` early** around *"giant wings, and Set answered..."* (`WINGS,` ends `3.18 s` vs `3.40–3.54 s` audio pause) `[measured + observed]`.
  - `n17` (`58.78 s`): Runs **`~0.20 s` early** after *"Today,"* (`0.28 s` vs `0.36–0.60 s` pause) `[measured]`.
  - `n12` (`43.59 s`): Runs **`~0.18–0.20 s` early** after *"Seconds later,"* (`0.68 s` vs `0.74–0.98 s` pause) `[measured]`.
  - **Recommendation:** Re-align captions using CapCut auto-captions (`capcut_to_captions.py`) during step 9 as noted in `EDIT_PLAN.md` §5.
- **Face overlaps (`~62%` height):**
  - `v059` (`82.67–84.37 s`): Caption sits directly over dying Osiris's mouth `[observed]`.
  - `v088` (`121.83–123.03 s`): Caption crosses screaming Horus's mouth (will shift if `v088` is swapped to `1052.65`, where `x=420` keeps his face above the caption band) `[observed]`.
  - Minor beard/chin grazes on `v016` (`24.17–25.67 s`), `v039` (`57.17–58.80 s`), and `v072` (`101.30–102.40 s`) — acceptable `[observed]`.

### 7. Logos, Credits, Watermarks, Mirrored Text

- Confirmed **none** across `0.0–140.0 s` `[observed]`. No studio logos, end credits, watermarks, PiP borders, or mirrored text appear in any frame.

### Unclear Items (between contact-sheet frames)

1. **`743.1–749.5 s` source:** Unclear whether a clearer spear-leveling shot for `v034` sits between the `2 s` frames on `coup_625_745.jpg` / `coup_745_865.jpg`.
2. **`923.2–925.2 s` source:** Unclear whether Set faces camera cleanly during that `2 s` cut for `v067` (falls between `15:23` and `15:27` on `coup_865_985.jpg`).
3. **`1045.0–1050.8 s` source:** Unclear whether a close-up of Set's palm holding the glowing eyes exists between `17:24.5` and `17:27.5` on `eyes_1010_1082.jpg` to fix `v089`.

---

## Re-check (fixed cut)

- **Date:** 2026-12-07
- **Inputs reviewed:**
  - `out/preview_captions.mp4` (`540p`, `20 fps`, `8.7 MB`, full playback with sound) `[observed]`
  - `out/final.mp4` (`1080x1080`, `30 fps`, `4201` frames): programmatic frame-to-frame boundary MAD scan across all `103` clips, `F0 / MID / END` 30 fps visual inspection strips for every changed shot (including frame-by-frame blade entry on `v048`), and `50 ms` RMS audio tail measurement `[measured + observed]`
  - Full `103`-clip midpoint sheet from `out/preview_captions.mp4` (with burned-in captions), `timeline.json`, `captions/captions.json`, `media/vo/n01.wav`–`n41.wav`, `media/scene_cuts.json`, `media/frames/coup_625_745.jpg`, `spear_884_902.jpg`, `mercy_1054_1094.jpg` `[measured + observed]`

### 1. Row-by-row check of changed shots

| Time (s) | Shot | Result | Notes |
|---|---|---|---|
| `0.00–1.60` | `v000` | **PASS** | Golden-armored Horus stands full-body, centered (`x=440`) on *"This god was seconds away"* `[observed]`. |
| `1.60–3.10` | `v001` | **PASS** | Push-in on the golden crown on its cushion lands squarely on *"from being crowned king of all Egypt."* (`x=560`) `[observed]`. |
| `3.10–4.03` | `v002` | **PASS** | Close-up of Horus looking up and turning toward the voice (`x=300`) lands cleanly on *"But before the crown could"*; replaces back-of-Set with zero boundary flash `[observed]`. |
| `4.03–5.23` | `v003` | **PASS** | Set looming over Horus (`x=560`) lands on *"touch his head, his own"* with no 1-frame flash at `1032.617` `[measured + observed]`. |
| `5.23–7.03` | `v004` | **PASS** | Glowing eyes in Set's hands (`1043.30–1045.10`, `x=450`) lands dead-on *"uncle ripped both eyes out of his skull."* `[observed]`. |
| `8.67–10.23` | `v006` | **PASS** | Crisp winged golden god clashing with dark beast (`x=560`) replaces the blurred streak on *"bled liquid gold"* `[observed]`. |
| `15.30–16.70` | `v010` | **PASS** | King (Osiris) is now dead center with full crown in frame (`x=740`) on *"to watch his father, the"* `[observed]`. |
| `38.87–40.47` | `v026` | **PASS** | Horus kneeling and blowing the horn (`687.00–688.60`, `x=100`) is fully inside the square right on *"But the moment Horus blew it"* `[observed]`. |
| `64.30–65.30` | `v044` | **PASS** | King stepping toward Set is fully inside the frame (`x=800`, Horus behind him) on *"his heart, and Set pulled him"* `[observed]`. |
| `65.30–66.20` | `v045` | **PASS (minor note)** | Replaces the wrong Isis cutaway cleanly on *"him into a hug."* Because it is a wide reverse angle (`769.00–769.90`, `x=900`), the king sits small on the right side without Set in the crop and nears the right edge on exit; optional nudge to `x=1000` centers the king better `[observed]`. |
| `67.60–68.33` | `v047` | **PASS** | `0.73 s` embrace (`772.32–773.05`, `x=400`) reads clearly on *"Then he plunged"* — no longer a subliminal flash `[measured + observed]`. |
| `68.33–69.97` | `v048` | **PASS** | Crisp `0.40 s` (`12`-frame) blade-entry insert with zero `tmix` smear, followed by Set and the reeling king both readable inside `x=520` on *"plunged a dagger deep into his brother."* `[measured + observed]`. |
| `73.50–74.60` | `v052` | **PASS** | Set in crisp right-profile holding the golden dagger is centered at `x=540` on *"Set didn't need to beat him"* `[observed]`. |
| `76.13–76.70` | `v054` | **PASS (caption note)** | Set's face over the king's shoulder (`771.44–772.01`, `x=700`, `0.57 s`) lands cleanly on *"to trust him."* Face drifts near the right edge on the final frames (readable), and the `~62%` caption sits across Set's eyes/nose (flag for CapCut pass) `[observed]`. |
| `84.37–85.30` | `v060` | **PASS** | Horus (front/3-4, furious) stepping up to Set (`874.42–875.35`, `x=960`) fixes the wrong-character Set shot on *"Then he grabbed a spear"* (spear shaft sits near bottom edge, character action reads cleanly) `[observed]`. |
| `85.30–86.30` | `v061` | **PASS (minor note)** | Horus's face reads in left profile (not pure back-of-head), though his bare back/shoulder fills the right half with no spear visible on *"and hurled it at his"* until `v062` throws it. Optional swap: `883.68–884.68` (`x=250`, `5.9 s` clear of `v062`) shows Horus gripping a spear against kneeling Set, though his face is angled away there `[measured + observed]`. |
| `86.30–88.03` | `v062` | **PASS** | Throw (`890.60–891.23`) into fiery shield impact (`x=600`) lands on *"uncle with everything he had."* Ends cleanly before the `892.35` wide-shot flash `[measured + observed]`. |
| `88.03–89.23` | `v063` | **PASS** | Set behind his shield is centered at `x=560` on *"Set blocked it with his shield"* with zero trailing flash of Horus at `888.18` `[measured + observed]`. |
| `89.23–90.10` | `v064` | **PASS** | Smug front-facing Set (`875.45–876.32`, `x=420`) lands cleanly on *"shield and laughed."* before Clip 3 `[observed]`. |
| `93.17–94.27` | `v067` | **PASS** | Combat blows on the dais (`x=480`) keep both Horus and Set cleanly inside the square (Horus's head no longer grazed at left) `[observed]`. |
| `94.27–95.93` | `v068` | **PASS** | Front-facing Set with staff (`923.25–924.92`, `x=200`) is a huge upgrade over the old back-of-head shot on *"if he was even the king's real son."* `[observed]`. |
| `98.60–103.57` | `v071–v074` | **PASS (minor timing note)** | All four shots are centered, crisp, and flash-free: winged Horus (`v071`), Set transforming (`v072`, `x=500`), red-eyed black beast (`v073`, `x=560`, zero golden-shield flash at `996.87`), single-shot clash (`v074`, `1005.37–1006.40`, `x=560`). Minor note: narration finishes *"beast with glowing red eyes"* during `v074` (`~0.3 s` after `v073` shows the red eyes) `[measured + observed]`. |
| `109.97–110.87` | `v080` | **PASS** | Hathor horrified behind the cushion (`1015.95–1016.85`, `x=560`) lands cleanly on *"onto the marble floor."* `[observed]`. |
| `110.87–112.33` | `v081` | **PASS** | Set stepping out of fiery beast form back into human form (`1014.40–1015.87`, `x=620`) lands dead-on *"The next second, Set was back"* `[observed]`. |
| `112.33–114.10` | `v082` | **PASS** | Set striding forward toward camera (`1018.90–1020.67`, `x=560`) lands on *"back in human form, standing over his"* `[observed]`. |
| `114.10–115.00` | `v083` | **PASS** | Horus broken on the marble floor (`1012.14–1013.04`, `x=600`) is centered and unmistakable on *"broken nephew."* with zero boundary flash `[measured + observed]`. |
| `121.83–123.10` | `v089` | **PASS** | Blinded Horus clutching his eyes (`1052.60–1053.87`, `x=60`) fixes the intact-eyes continuity error on *"Horus screamed in agony"*; `x=60` keeps his head/hands centered `[observed]`. |
| `123.10–124.50` | `v090–v091` | **PASS** | `v090` (`1045.12–1046.02`, `x=250`) clearly shows Set's hands pulling the glowing eyes away on *"as Set held them in"*; `v091` (`1049.05–1049.55`, `x=560`, `0.50 s`) delivers Set's snarling look down on *"his palm."* (palm sits below frame, already paid off by `v090`) `[measured + observed]`. |
| `124.50–126.43` | `v092` | **PASS** | Front low-angle Set raising his staff (`1.93 s`, `x=480`) lands cleanly on *"Set raised his staff for the final blow."* `[measured + observed]`. |
| `126.43–127.40` | `v093` | **PASS** | Hathor horrified (`1049.87–1050.83`, `x=450`) cleanly replaces back-of-Set on *"But just then,"* with zero flash at `1050.84` `[measured + observed]`. |
| `127.40–128.30` | `v094` | **PASS** | Hathor screaming (`1057.45–1058.35`, `x=560`) ends cleanly before the `1058.35` cut on *"someone screamed his"*. `v093 -> v094` changes background (dark blue/red soldiers -> cream pillars/gold), angle, and expression, reading as a dramatic build-up rather than a jump cut `[measured + observed]`. |
| `128.30–131.40` | `v095–v096` | **PASS** | Set turns from behind into crisp left profile (`v095`, `x=560`) on *"Set looked over at the Goddess of"*, cutting to Hathor (`v096`, `x=560`) on *"Love, and for some reason,"* `[observed]`. |
| `134.30–135.13` | `v099` | **PASS (minor note)** | Fixes the wrong Nephthys shot cleanly on *"Horus could only whisper"*, though `1053.92–1054.75` (`x=60`) is the immediate continuation of `v089` (`1052.60–1053.87`, `x=60`) `11.2 s` earlier and shows him clutching his eyes rather than whispering. Because `1074.6–1078.0` is already used by `v098`, keeping `v099` is acceptable if no extra cutaway is desired `[measured + observed]`. |
| `135.13–136.63` | `v100` | **PASS (caption note)** | Dead Osiris's full face is now inside the square (`x=500`) on *"an apology to his dead father."* Caption crosses his cheek/mouth — flag for CapCut pass `[observed]`. |
| `138.33–140.03` | `v102` | **PASS (minor note)** | Hathor is centered nicely (`x=760`) on *"just given up to save his life."* with zero boundary flash. Minor note: Nephthys's face and purple wings occupy the foreground bottom third below the caption `[observed]`. |

### 2. New hook (`0.00–1.60 s`) and `96.7 s` payoff

- **PASS `[observed]`.** Opening on molten-gold Horus standing full-body in the sunlit arena (`v000`, `939.35–940.95`, `x=440`) reads immediately and unmistakably as a literal god even on a phone screen — a major upgrade over the old human-Horus opener. When `v070` (`96.70–98.60 s`, `937.30–939.20`) later shows human Horus igniting into that golden armor, it lands as a chronological payoff rather than a repeat.

### 3. Full-cut back-of-head audit (all `103` clips)

- **1 should-fix found:**
  - **`v036` (`52.87–54.47 s`, `src 713.30–714.90`, `x=450`):** Shows the full back of the king's head and gold cloak (with Horus's back on the right) facing away toward the arena as `n16` opens *"The truth was, for a thousand [years, the king had ruled...]"* `[observed]`.
  - **Suggested fix:** Swap to front-facing crowned king `src 734.10–735.55` (`1.45 s` between cuts `734.07` and `735.57`, `x=800`, clear of the `732.5–734.0` trailer range; shift `0.15 s` onto `v037` `429.30–431.15`, `1.85 s`), or alternate `src 721.40–722.90` (`1.50 s` between `721.35` and `722.93`, clear of the `720.1–721.3` trailer range) `[measured + observed]`.
- **Reviewed and confirmed acceptable / intentional:**
  - **`v095` (`128.30–130.10 s`):** Starts on Set from behind, then smoothly brings his bearded face around into left profile as he looks toward Hathor — matches *"Set looked over"* and **reads cleanly** `[observed]`.
  - **`v011` (`16.70–18.10 s`):** Back of king behind the giant golden winged throne on *"hand him the throne"* — throne is the visual subject, reads fine `[observed]`.
  - **`v015` (`22.37–24.17 s`):** Backs of king and Horus facing down the aisle on *"A voice shouted for everyone to wait"* — works as a reveal setup before `v016` shows Set `[observed]`.
  - **`v061` (`85.30–86.30 s`):** Over-the-shoulder profile (Horus's face is visible in left profile, not pure back-of-head; see row note above) `[observed]`.
  - **`v030` (`45.20–46.70 s`, marching soldiers), `v037` (`54.47–56.17 s`, golden statue over the Nile), and `v067` (`93.17–94.27 s`, combat wide):** Ensemble/statue/action shots, all read cleanly `[observed]`.

### 4. One-frame flash check

- **PASS — 0 one-frame or two-frame source-cut flashes** across all changed clips `[measured + observed]`. Checked programmatically via boundary pixel MAD across all `4201` frames of the 30 fps master `out/final.mp4` and visually verified on `F0 / MID / END` 30 fps strips for every changed clip, including every tight cut boundary (`v002`, `v003`, `v047`, `v048`, `v054`, `v062`, `v063`, `v073`, `v074`, `v081`, `v083`, `v093`, `v094`, `v102`). Blended `F0` frames on `v006`, `v052`, `v062`, `v072`, `v073`, and `v074` are intentional `post_vf` `tmix=frames=4` action smears.

### 5. The stab (`68.33–69.97 s`, `v048`)

- **PASS `[measured + observed]`.** Removing the `tmix` smear and starting at `776.15` gives `12` crisp frames (`0.40 s` at 30 fps) of the golden dagger driving into the king's side, followed cleanly by Set pulling back and the king reeling inside `x=520`. Fully readable at full speed.

### 6. `109.97–115.00 s` (`v080–v083`)

- **PASS `[observed]`.** The rebuilt sequence (Hathor horrified -> Set stepping out of beast form into human form -> Set walking up -> Horus broken on the marble floor -> Clip 4) reads clearly and matches the narration beat for beat with no spatial confusion.

### 7. Captions

- **Timing drift (`> 0.2 s`):** **PASS — 0 remaining lines over `0.2 s` `[measured + observed]`.** Audited all `33` commas in `captions/captions.json` against silence pauses in `media/vo/n01.wav`–`n41.wav`: all five previously drifting lines now land within `0.01–0.05 s` (`n12` `+0.02 s`, `n16` `+0.01/+0.01/+0.02 s`, `n17` `+0.05 s`, `n31` `+0.01 s`, `n40` `+0.02 s` `[measured]`). Maximum comma offset across the entire Short is `0.11 s` (`n13` `CLEARLY,` `-0.11 s`; `n39` `REASON,` `+0.11 s` `[measured]`). Still zero captions over any of the four film lines `[observed]`.
- **Face overlaps in changed shots (add to CapCut pass alongside `v059`):**
  - **`v054` (`76.13–76.70 s`):** `"HE ONLY NEEDED HIM TO TRUST HIM."` crosses Set's eyes and nose `[observed]`.
  - **`v100` (`135.13–136.63 s`):** `"AN APOLOGY TO HIS DEAD FATHER."` crosses dead Osiris's cheek and mouth `[observed]`.
  - **`v091` (`124.00–124.50 s`):** `"AS SET HELD THEM IN HIS PALM."` crosses Set's mouth/chin (eyes clear; minor) `[observed]`.

### 8. Ending fade (`139.52–140.03 s`)

- **Should fix — bed still swells loudly before cutting/fading out `[measured + observed]`.**
- Right after `n41` ends (`139.52 s`), an audible drum/percussion surge hits before the fade pulls it down `[observed]`. Measuring `out/final.mp4` in `50 ms` RMS bins confirms the level jumps **`+16.2 dB`** from **`-24.3 dBFS`** (`-0.50` to `-0.45 s`) up to **`-8.1 dBFS`** (`-0.40` to `-0.35 s`, louder than the narration itself, holding `-8.7 dBFS` through `-0.25 s`) before dropping to `-19.4` / `-23.2 dBFS` over the final `0.20 s` `[measured]`.
- **Cause:** When `n41` ends at `139.52 s`, the ducker (`fade_s: 0.25`) releases the bed from `0.132` back up to `1.0` (`+17.6 dB`) faster than the linear `0.45 s` `fade_out` (`139.58–140.03 s`) attenuates it.
- **Suggested fix:** Keep the bed ducked through the final `0.50 s` (e.g., bake the `0.45 s` fade-out at ducked level into `bed_a1_from4.40_env.wav` or extend a `0.50 s` silent tail on `n41` so the ducker never releases while `fade_out: 0.45` glides cleanly from `-24 dBFS` to silence).
