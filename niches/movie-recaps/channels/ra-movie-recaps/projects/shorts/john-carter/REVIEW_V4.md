# Review of `out/final_v4.mp4` (John Carter Short — v4)

- **Reviewer:** Gemini (Antigravity)
- **Date:** 2026-12-04
- **Channel / Format:** Ra Movie Recaps — Shorts (`1:1` 1080x1080, 30 fps, Yandou style, captions intentionally off)
- **File reviewed:** `niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/john-carter/out/final_v4.mp4` (`176.43 s`, 146 video clips `v000`–`v145`, 48 narration segments `n01`–`n48`, 3 film lines, spliced music bed `desert_signal_loop.wav` at `153.43–153.50 s`, gamma lift `eq=gamma=1.35:contrast=1.04` from `128.10 s` onward)
- **Inspection method:** Watched the full `176.43 s` render at full speed with untouched bit-exact audio (`-c:a copy`), watched full-resolution `1080x1080` stream-copied segments of `88–126 s` and `120–176.43 s`, listened to 6 isolated PCM WAV audio extracts (`clip1`, `clip2`, `clip3 + ending`, `149–159 s` splice zone, `n28–n30`, `n33–n36`), measured per-shot rendered luma (`v080`–`v145`) and stereo side-channel/RMS envelopes directly from `out/final_v4.mp4`, mapped `words.json` word timestamps to timeline seconds for `n24`–`n48`, and inspected all 146 rendered frames plus `1920x800` source x-ruler frames.
- **Tagging legend:** `[measured]` = derived programmatically from `out/final_v4.mp4`, `timeline.json`, `words.json`, `VO_NOTES.md`, or `1920x800` pixel coordinates; `[observed]` = directly seen or heard while watching/listening to the render and contact sheets.

---

## Must-Fix Items Ranked by Severity

| Rank | Severity | Timeline | Area | Issue Summary | Fix in Words |
|---|---|---|---|---|---|
| 1 | **must-fix** | `145.53–147.53 s` (`v119`) | Film Line 2 & Music | `"How"` is clipped at the entry boundary and the comic punchline (*"How the hell did you do that?"*) is drowned out by an un-ducked percussion/synth surge in the music bed (`-18.39 dBFS` side RMS `[measured]`; clip gain is `6.0` / `+15.6 dB`, ~4 dB below target `[measured]`). | Start `v119` earlier at `src=2371.10–2373.15 s` (trim `v118` out to `2370.10 s` to preserve the `>= 1.0 s` copyright skip); raise `v119` `audio_gain` from `6.0` to `9.0–9.5` (`+19.1` to `+19.6 dB`); keep the music bed partially ducked (~3–4 dB below full un-ducked level) across `v119`. |
| 2 | **must-fix** | `124.80–125.97 s` (`v101`) | Picture vs Narration | Narration (`n33`) says *"a young Thark woman made him swallow a strange drink,"* but `v101` (`src=2292.50–2293.67`) is from AFTER the drink (Sola touching John's chest while he grimaces — the same source shot reused at `v103`). No drink or pouring is shown anywhere in `v099`–`v101` `[observed]`. | Replace `v101` with the actual drink-pouring shot at `src=2274.40–2275.60 s` (or `2274.20–2275.40 s`), `crop_x=740` (Sola tipping the gourd spout directly into John's mouth `[measured]`). This also eliminates the shot repeat with `v103`. |
| 3 | **must-fix** | `153.20–154.00 s` (`v125`), `159.13–159.63 s` (`v131`), `122.80–123.80 s` (`v099`), `142.30–144.40 s` (`v117`), `17.73–20.47 s` (`v014`) | Framing | Severe face-chopping crops: `v125` (`x=1120`) slices John's eye/nose off the left edge leaving ~70% black void; `v131` (`x=1050`) cuts off John's entire face leaving a 0.50 s dark shoulder flash; `v099` (`x=560`) slices half John's face off the right edge; `v117` (`x=760`) cuts John's head and upper body off the left edge; `v014` (`x=560`) chops off the left half of John's face for `2.73 s` `[observed]` `[measured]`. | `v125`: change `crop_x` to `780` (or replace with wide temple look-up `src=2399.60–2400.60 s`, `crop_x=650`). `v131`: drop this `0.50 s` flash and extend Woola barking up (`v130`), or if kept set `crop_x=600` and extend to `>= 0.75 s`. `v099`: set `crop_x=920`. `v117`: set `crop_x=500`. `v014`: set `crop_x=150`. |
| 4 | **must-fix** | `163.77–170.47 s` (`v136`–`v141`) | Picture vs Narration | Action beats land too early relative to `n45`–`n47`: `v136` (John leaning out shouting) cuts in at `163.77 s` while `n45` is still finishing *"stayed hidden"*; in `v138`, the warrior flies backward (`166.37–166.87 s`) and lies motionless (`166.97–167.67 s`) before `n46` even ends, so `n47` (*"The warrior flew backward and never got up."*, `168.25–170.25 s`) plays entirely over Tars rising/staring and John looking down `[measured]` `[observed]`. | Hold `v135` (John in shadows) until `164.08 s` (end of `n45`); start `v136` (`src=2422.69–2423.49`) at `164.08 s` on `"Instead,"`; start `v137` (leap, `src=2423.53–2424.37`) at `164.88 s`; start `v138` (`src=2425.30–2428.60`, `3.30 s < 5.0 s`, `crop_x=680`) at `165.72 s` so the punch lands around `166.64 s` and the fly-back + motionless warrior stay on screen through `169.02 s` across `n47`, then cut cleanly across the film cut (`2429.89`) to `v140` (`2429.95–2430.70`) and `v141` (`2432.94–2433.71`) into `clip3` at `170.47 s`. |
| 5 | **must-fix** | `154.00–155.20 s` (`v126`) and `153.20–154.00 s` (`v125`) | Darkness | `v126` (`meanY=39.9, p50=35.0, p95=57.0` `[measured]`) is tied for the lowest peak brightness in the entire cut and reads as a muddy dark-brown shape against near-black rock/sky `[observed]`; on a phone screen you cannot tell John is leaping to a temple window until `v127`. `v125` (`meanY=44.8, p50=30.0` `[measured]`) is mostly black void due to its bad crop `[observed]`. | Apply a stronger local gamma lift (`eq=gamma=1.65:contrast=1.08`) to `v125`–`v126` (and optionally `v121`–`v122`), and trim `v126` to `src=2403.20–2404.20 s` (`crop_x=520`) where John's airborne silhouette against the torchlit temple is clearest `[measured]`. |
| 6 | **must-fix** | `133.60–139.37 s` (`v110`–`v113`) | Repeats & Visual Variety | `v110` (`src=2342.20–2343.67`, `x=1120`) and `v112` (`src=2343.72–2344.85`, `x=1120`) come from the same source shot (`0.05 s` apart `[measured]`) with identical framing, so `v112` reads as an obvious repeat of `v110`, and cutting straight from `v112` into `v113` (`src=2358.70–2360.10`, same resting posture) feels like a jump cut inside a 4-shot (`5.77 s`) static block `[observed]`. | Keep `v111` (yawn — works great) and replace `v112` (`136.83–137.97 s`, under *"It was there to guard him."*) with the wide two-subject shot at `src=2345.00–2346.13 s`, `crop_x=400`, which shows John chained to the stone wall (`x~750`) with Woola sprawled across the foreground blocking the exit `[measured]` `[observed]`. This proves "guard him", removes the repeat, and creates a clean scale change into `v113`. |
| 7 | **must-fix** | `159.63–160.53 s` (`v132`) | Picture vs Narration & Pacing | `v132` (`src=2417.40–2418.30`, `x=560`, `0.90 s`) is an unreadable motion-blur brown smear of Woola's back/snout and a leg `[observed]`. Under the opening of `n44` (*"The warriors grabbed the creature and started beating it."*), the viewer cannot tell anyone is grabbing or beating Woola until `v133` arrives at `160.53 s` `[observed]`. | Drop `v132` and open `n44` (`159.63 s`) directly on the clear high-angle wide of warriors beating Woola with sticks (`v133`, `src=2420.34–2421.50 s`, `1.16 s`, `crop_x=480`) followed by `v134` (`src=2421.54–2422.67 s`, `1.13 s`, `crop_x=760`), and extend `v135` (`src=2419.31–2420.34 s`, `1.03 s`) or pair with a clean shot of warriors surrounding Woola before the sticks swing. |

---

## Detailed Checks

### 1. Picture vs Narration

- **0.00–88.00 s (First half, `v000`–`v070`):** Generally strong visual-to-narration alignment throughout the desert landing, first jump attempts, leap over rocks, Thark encirclement, and `"I'm from Virginia"` reveal `[observed]`. No major story-logic mismatches found in the first half.
- **88.00–122.80 s (Tars Tarkas, hatchlings, march to city, throne/cage — `v071`–`v098`):**
  - `v081` (`102.73–104.00 s`, Thark city crowd) — **nice-to-have**: Cuts in `0.75 s` early while `n28` (*"To them, John was a trophy."*, `101.74–103.37 s`) is still running, before `n29` (*"Back at their city..."*, `103.49 s`) begins `[measured]` `[observed]`. **Fix:** Extend `v080` to `103.45 s` and cut to `v081` on `n29` at `103.49 s`.
  - `v073` (`92.17–93.57 s`, `src=1407.30–1408.70`) — **nice-to-have**: Close-up of dark, soft-focus green shapes is slightly hard to read instantly as hatchlings `[observed]`, though context from `v072` and `v074` carries it.
- **122.80–128.10 s (Sola & the drink, `n33`–`n34`, `v099`–`v103`):**
  - `v101` (`124.80–125.97 s`, `src=2292.50–2293.67`) — **must-fix (Rank #2)**: Narration `n33` (`122.79–125.86 s`) states *"That night, a young Thark woman made him swallow a strange drink."* The timeline note describes `v101` as pouring the drink into his mouth, but the footage actually shows Sola gently touching John's chest AFTER the drink while he winces (`2292.29–2299.92`, the exact same source shot reused at `v103` `126.97–128.10 s`) `[observed]` `[measured]`. Neither a vessel nor drinking appears anywhere in `v099`–`v101` `[observed]`. Source inspection confirms the actual drink-pouring shot is `src=2273.60–2276.60 s`, where Sola tips a large gourd spout directly into John's mouth while he is chained to the wall (spout at `x~1100–1250`, John at `x~1150–1500` `[measured]`). **Fix:** Replace `v101` with `src=2274.40–2275.60 s` (or `2274.20–2275.40 s`), `crop_x=740`.
- **128.10–145.53 s (Woola introduction, guarding, chain break, desert race — `n35`–`n39`, `v104`–`v118`):**
  - `v104`–`v109` (`128.10–133.60 s`): Strong alignment — chained John, Sola leaving, dark archway silhouette, Woola's face lighting up, John bracing, Woola flopping down `[observed]`.
  - `v111` (`135.07–136.83 s`): Woola's big toothy yawn lands right on *"and yawned. It wasn't there to eat him."* — one of the best visual beats in the short `[observed]`.
  - `v112` (`136.83–137.97 s`): Covered under **Must-Fix Rank #6** (Repeats) — swapping to the wide shot `src=2345.00–2346.13 s` (`crop_x=400`) also upgrades the visual proof of *"It was there to guard him."*
  - `v114`–`v118` (`139.37–145.53 s`): Chain snap (`v114`), chasm leap (`v116`), dust-cloud arrival (`v117`), and Woola sitting calmly (`v118`) follow the story clearly `[observed]`, aside from `v117`'s crop (Must-Fix Rank #3) and `v115`'s quick `0.60 s` cutaway (Check 6).
- **147.53–159.63 s (Running, jumping, temple hideout, Woola barking — `n40`–`n43`, `v120`–`v131`):**
  - `v120` (`147.53–148.30 s`, `src=2377.05–2377.82`, `0.77 s`) — **nice-to-have**: Under *"He ran,"* this is a quick dark bump into Woola's flank that barely reads as John running `[observed]`. Acceptable as a kinetic cut into `v121` (leaping), or can swap to `src=2377.90–2378.70 s`.
  - `v123` (`151.07–151.90 s`, `src=2388.40–2389.23`, `0.83 s`) — **nice-to-have**: Heavy motion-blur streak across the sand `[observed]`. Works passably in 1080p motion as a speed-blur bridge into `v124` (Woola panting happily on the rock, crystal clear), though a first-time viewer on a phone may only register a fast blur.
  - `v125`–`v126` (`153.20–155.20 s`): Covered under **Must-Fix Rank #3** (Framing) and **Rank #5** (Darkness) — together they muddy *"Finally, he jumped into a high window to hide"* until `v127` (`155.20 s`) arrives `[observed]`.
  - `v128` (`156.40–157.30 s`, Woola running up ramp) and `v130` (`158.20–159.13 s`, Woola barking up) read clearly `[observed]`. `v129` (`157.30–158.20 s`, overhead Thark crowd) — **nice-to-have**: Woola is small and camouflaged among the warriors `[observed]`, but `v128` and `v130` bracket it cleanly enough that the story stays clear.
  - `v131` (`159.13–159.63 s`): Covered under **Must-Fix Rank #3** (Framing) and Check 6 (Pacing).
- **159.63–170.47 s (Warriors beat Woola, John intervenes, one-punch knockout — `n44`–`n47`, `v132`–`v141`):**
  - `v132` (`159.63–160.53 s`) — **must-fix (Rank #7)**: Unreadable brown motion-blur smear during the opening of `n44` (*"The warriors grabbed the creature and started beating it."*) `[observed]`. Clear beating action only starts at `v133` (`160.53 s`).
  - `v136`–`v141` (`163.77–170.47 s`) — **must-fix (Rank #4)**: Exact `words.json` alignment `[measured]` shows:
    - `n45` (`162.77–163.96 s`): *"John could have stayed hidden."* (`hidden` starts at `163.57 s`), yet `v136` (John leaning out shouting muted *"Stop it!"*) cuts in at `163.77 s` while *"hidden"* is still finishing, contradicting *"stayed hidden"* `[measured]` `[observed]`.
    - `n46` (`164.08–168.13 s`): *"Instead (`164.08`) he (`164.76`) leapt (`164.86`) down (`165.02`) to (`165.26`) stop (`165.40`) them, (`165.64`) and (`166.10`) hit (`166.20`) one (`166.32`) of (`166.48`) the (`166.56`) giant (`166.68`) warriors (`166.94`) just (`167.32`) once. (`167.60`)"* `[measured]`.
    - In `v138` (`165.37–167.67 s`, `src=2425.30–2427.60`), the punch impact (`src=2426.22`) hits at `166.29 s` (good on *"hit one"*), the warrior flies backward across `166.37–166.87 s`, and lies motionless across `166.97–167.67 s` — completely finished before `n46` ends `[measured]` `[observed]`.
    - Consequently, `n47` (`168.25–170.25 s`: *"The (`168.25`) warrior (`168.37`) flew (`168.67`) backward (`168.93`) and (`169.33`) never (`169.63`) got (`169.83`) up. (`170.05`)"*) plays entirely over `v139` (pan up to Tars rising, `167.67–168.87 s`), `v140` (Tars staring, `168.87–169.70 s`), and `v141` (John looking down, `169.70–170.47 s`). The fallen warrior is never on screen during `n47` `[observed]`.
    - **Fix:** Hold `v135` through `164.08 s`; start `v136` (`src=2422.69–2423.49`) at `164.08 s` on `"Instead,"`; start `v137` (`src=2423.53–2424.37`) at `164.88 s` on `"leapt down"`; start `v138` (`src=2425.30–2428.60`, `3.30 s < 5.0 s`, `crop_x=680`) at `165.72 s` so the punch lands at ~`166.64 s` and the fly-back + motionless body stay on screen through `169.02 s` across `n47`, then cut cleanly across the source cut (`2429.89`) to `v140` (`2429.95–2430.70`) and `v141` (`2432.94–2433.71`) into `clip3` at `170.47 s`.
- **172.37–176.43 s (Closing reveal, `n48`, `v144`–`v145`):** Visuals match *"The whole tribe fell silent. They had never seen a human fight like that."* cleanly `[observed]` (see Framing for `v144` nice-to-have crop adjustment).

---

### 2. The Three Film Lines

1. **Film Line 1 — `52.43–54.40 s` (`v042`, *"I'm from Virginia."*):** **PASS.**
   - `[observed]` Listened in full render and isolated `aud_clip1.wav`: clean entry and exit with zero clipped syllables, crisp lip sync on John, smooth handoffs from `n15` into the line and out into `n16`.
   - `[measured]` Music bed side-channel RMS sits at `-21` to `-26 dBFS` during the line, leaving the dialogue cleanly intelligible.
2. **Film Line 2 — `145.53–147.53 s` (`v119`, *"How the hell did you do that?"*):** **FAIL — must-fix (Rank #1).**
   - `[observed]` Listened in full render and isolated `aud_clip2.wav`: the initial `"How"` is clipped/half-lost right at the cut-in boundary, and `"the hell did you do that?"` is hushed and buried beneath an assertive percussion/synth swell in the un-ducked music bed. The comic punchline does not land on first listen.
   - `[measured]` `VO_NOTES.md` measured raw `clip2` (`src=2371.10–2373.20`) at `-39.635 dBFS` (needing `+19.6 dB` gain to hit `-20 dBFS`), but `timeline.json` starts `v119` late at `src=2371.40` (clipping `0.30 s` off the start of `"How"`) and applies only `audio_gain: 6.0` (`+15.6 dB`, ~4 dB below target). At the same time, because `v119` falls inside `Desert Signal Loop`'s loudest full-return phrase with no ducking, the stereo side-channel RMS (bed proxy) spikes to **`-18.39 dBFS`** at `146.3–146.5 s` — 4 to 6 dB hotter than during Film Line 1 or Film Line 3.
   - **Fix:** Shift `v119` start earlier to `src=2371.10–2373.15 s` (and trim `v118` out to `2370.10 s` to preserve the `>= 1.0 s` copyright skip); increase `v119` `audio_gain` from `6.0` to `9.0–9.5` (`+19.1` to `+19.6 dB`); keep the music bed partially ducked (~3–4 dB lower than full un-ducked level) across `v119`.
3. **Film Line 3 — `170.47–172.37 s` (`v142`–`v143`, *"You killed him with one blow."*):** **PASS.**
   - `[observed]` Listened in full render and isolated `aud_clip3_end.wav`: clean start and end, zero clipped words, tight lip sync on Tars, and the `0.20 s` `v142` head at `170.47 s` is completely invisible/continuous into `v143`. Dramatic pause into `n48` lands well.
   - `[measured]` Side-channel bed RMS sits at `-22` to `-26 dBFS`, keeping the dialogue completely clear.

---

### 3. Music

- **Bed splice at `153.43–153.50 s` (Claude's flag):** **CONFIRMED SEAMLESS / PASS.**
  - `[observed]` Listened closely in both the full render and isolated `aud_splice.wav` (`149.0–159.0 s`): zero click, zero pop, zero doubled beat, and no obvious musical restart. The splice lands cleanly on the bar downbeat right under *"Finally,"* and sounds like a continuous driving loop.
  - `[measured]` Stereo side-channel RMS across `152.0–155.5 s` (0.1 s bins) stays continuous with no dropout or transient spike, and remains continuous through `176.4 s`.
- **Ending fade (`172.5–176.43 s`):** **PASS.**
  - `[observed]` Listened in `aud_clip3_end.wav`: smooth, natural tail fade right after `n48` finishes, with no abrupt chop or dead silence tail.
  - `[measured]` Side-channel RMS holds steady at `-39` to `-43 dBFS` under `n48` and tapers cleanly across `175.8–176.4 s`.
- **Bed level consistency:** **PASS under narration; FAIL at Film Line 2 (covered under Must-Fix Rank #1).**
  - `[measured]` Under narration across both halves, stereo side-channel RMS stays consistent (`-34` to `-40 dBFS` in narrated buckets, matching the `-17.3 dB` bed-under-voice average in `EDIT_PLAN.md`), never fighting the narrator `[observed]`. The only level spike that hurts clarity is the un-ducked `-18.39 dBFS` surge under Film Line 2 (`145.5–147.5 s`).

---

### 4. Darkness (128.10 s Onward)

- **Overall verdict on the `eq=gamma=1.35:contrast=1.04` lift:** Works well across the majority of the night-time Woola section (`v104`–`v106`, `v110`–`v119`, `v124`, `v127`–`v130`, `v133`–`v145`), where rendered luma stays readable (`meanY=48–62, p95=75–106` `[measured]`) and faces/actions read cleanly `[observed]`.
- **Shots still too dark / hard to read on a phone screen:**
  - **`v126` (`154.00–155.20 s`, `src=2402.85–2404.05`, `x=560`) — must-fix (Rank #5):** `[measured]` `meanY=39.9, p50=35.0, p95=57.0` — tied for the lowest peak brightness in the entire video. `[observed]` Even at 1080p on desktop, John is a muddy dark-brown smudge moving right-to-left against near-black rock/sky; on a phone in normal room or daylight, viewers cannot tell he is leaping to a window until `v127`. **Fix:** Apply a local lift (`eq=gamma=1.65:contrast=1.08`) and trim to `src=2403.20–2404.20 s`, `crop_x=520`, where his airborne leap above the torchlit temple silhouette is clearest `[measured]`.
  - **`v125` (`153.20–154.00 s`, `src=2400.95–2401.75`, `x=1120`) — must-fix (Rank #3 & #5):** `[measured]` `meanY=44.8, p50=30.0`. `[observed]` Most of the frame is pitch-black empty void because `x=1120` pushes John's face off the left edge. **Fix:** Re-crop to `crop_x=780` (or replace with `src=2399.60–2400.60 s`, `crop_x=650`) and apply the local `gamma=1.65` lift with `v126`.
  - **`v131` (`159.13–159.63 s`, `src=2412.72–2413.22`, `x=1050`) — must-fix (Rank #3):** `[measured]` `meanY=42.9, p95=64.0`. `[observed]` Dark shirtless shoulder + black void because John's face is cropped off left. **Fix:** Drop this `0.50 s` flash (see Rank #3).
  - **`v121` (`148.30–149.33 s`, `src=2380.80–2381.83`) — nice-to-have:** `[measured]` `meanY=38.2, p95=57.0` (tied lowest `p95`). `[observed]` Reads slightly better than `v126` because John's full-body silhouette clears the stone wall against the night sky, but will still look dim on a phone outdoors. **Fix:** Optional local lift (`eq=gamma=1.55:contrast=1.06`).
  - **`v122` (`149.33–151.07 s`, `src=2383.80–2385.53`) — nice-to-have:** `[measured]` `meanY=41.5, p95=71.0`. `[observed]` Readable in motion, borderline dim on a phone in bright light. **Fix:** Optional local lift (`eq=gamma=1.50:contrast=1.05`).
  - **`v107` (`130.40–131.40 s`, `src=2328.90–2329.90`) — nice-to-have:** `[measured]` `meanY=41.8, p95=70.0`. `[observed]` Dark silhouette of Woola in the archway; works intentionally as a mysterious reveal because `v108` immediately illuminates Woola's face.
- **Note on `v123` (`151.07–151.90 s`, Claude's flag `151.5`):** **Not a darkness problem.** `[measured]` `meanY=54.2, p95=77.0` — plenty bright; the readability issue is heavy motion blur (covered in Check 1 & Section 9).

---

### 5. Framing (`1:1` Crop in `1920x800` Source Coordinates)

All `crop_x` suggestions below specify the left edge of the `800x800` crop window inside the `1920x800` source frame (`[measured]` against rendered contact sheets and `1920x800` pixel-ruler extracts).

#### Must-Fix Framing Issues (Rank #3)

| Shot | Timeline | Source (`s`) | Current `crop_x` | What is Wrong (`[observed]` / `[measured]`) | Suggested `crop_x` |
|---|---|---|---|---|---|
| `v125` | `153.20–154.00 s` | `2400.95–2401.75` | `1120` | John's face is at `x~1050–1300` `[measured]`; `x=1120` slices through his eye/nose on the far left edge, leaving ~70% black void on the right `[observed]`. | `780` (or replace with `src=2399.60–2400.60`, `crop_x=650`) |
| `v131` | `159.13–159.63 s` | `2412.72–2413.22` | `1050` | John's face is at `x~820–1150` `[measured]`; `x=1050` chops his entire face off the left edge, leaving a dark shoulder + black void `[observed]`. | Drop shot (preferred), or `600` if kept (`>= 0.75 s`) |
| `v099` | `122.80–123.80 s` | `2280.50–2281.50` | `560` | John's face is at `x~1200–1480` `[measured]`; `x=560` slices half his face off the far right edge `[observed]`. | `920` |
| `v117` | `142.30–144.40 s` | `2367.11–2369.21` | `760` | John crouches at `x~520–850` (head `x~550`), Woola head `x~1000–1600` `[measured]`; `x=760` cuts John's head and torso off the left edge `[observed]`. | `500` (frames both crouched John on left and Woola's face on right) |
| `v014` | `17.73–20.47 s` | `1303.10–1305.83` | `560` | Pre-existing first-half issue: John's face sits at `x~350–700` (center `~520`) `[measured]`, so `x=560` chops off the left half of his face for `2.73 s` `[observed]`. | `150` |

#### Nice-to-Have Framing Improvements

| Shot | Timeline | Source (`s`) | Current `crop_x` | Observation (`[observed]` / `[measured]`) | Suggested `crop_x` |
|---|---|---|---|---|---|
| `v072` | `89.97–92.17 s` | `1605.70–1607.90` | `560` | Tars's head clipped top-left `[observed]`. | `150` |
| `v074` | `93.57–95.17 s` | `1614.00–1615.60` | `560` | Tars's head tight top-left `[observed]`. | `300` |
| `v080` | `101.63–102.73 s` | `1619.40–1620.50` | `560` | John's face sliced on left edge `[observed]`. | `280` |
| `v085` | `106.17–106.97 s` | `2133.20–2134.00` | `560` | Tars clipped on left edge `[observed]`. | `320` |
| `v093` | `116.70–118.13 s` | `2215.31–2216.74` | `560` | John's face pressed against right edge `[observed]`. | `900` |
| `v095` | `118.90–119.60 s` | `2227.05–2227.75` | `700` | Tars pushed to left edge `[observed]`. | `400` |
| `v103` | `126.97–128.10 s` | `2296.50–2297.63` | `600` | John's face tight on right edge `[observed]`. | `760` |
| `v138` | `165.37–167.67 s` | `2425.30–2427.60` | `600` | John slightly tight on right edge during punch windup `[observed]`. | `680` |
| `v144` | `172.37–173.27 s` | `2436.70–2437.60` | `560` | John pressed on far right edge behind blurred foreground tusk `[observed]`. | `820` |
| `v042`, `v044`, `v060` | `52.43–54.40 s`, `57.00–58.60 s`, `78.37–79.67 s` | pre-existing | `560` | John slightly tight to right edge in first half `[observed]`. | `700–750` |

*(Note: `v045` at `58.60–60.07 s` is soft-focus desert brush, already logged in `EDIT_PLAN.md` G4.3 — nice-to-have only.)*

---

### 6. Pacing

- **Overall rhythm (`1.13 s` median shot length `[measured]`):** Feels energetic, punchy, and consistent with Yandou-style Shorts pacing `[observed]`. The `138–165 s` action stretch reads as brisk and exciting rather than overly frantic, with two specific exceptions below.
- **Too-fast / unreadable flashes:**
  - **`v131` (`159.13–159.63 s`, `0.50 s` `[measured]`) — must-fix (Rank #3):** Combined with its broken crop (`x=1050`) and low luma, this half-second flash reads as an accidental glitch right before `v132` `[observed]`. **Fix:** Drop `v131` and hold Woola barking up (`v130`) through the end of `n43`.
  - **`v132` (`159.63–160.53 s`, `0.90 s` `[measured]`) — must-fix (Rank #7):** Back-to-back with `v131`, this unreadable motion-blur smear makes `159.1–160.5 s` the single most visually confusing 1.4-second stretch in the video `[observed]`. Dropping both `v131` and `v132` completely resolves the chaos at `159–161 s`.
  - **`v115` (`140.53–141.13 s`, `0.60 s` `[measured]`) — nice-to-have:** Brief torchlit rampart cutaway between the chain snap (`v114`) and chasm leap (`v116`). Borderline fast, though it passes as a quick glimpse of his escape path `[observed]`.
  - **`v120` (`147.53–148.30 s`, `0.77 s` `[measured]`) — nice-to-have:** Brief dark bump into Woola under *"He ran,"* — fast but tolerable if kept; swapping to a clearer frame improves readability (Check 1).
- **Check on `v142` (`170.47–170.67 s`, `0.20 s` `[measured]`):** **PASS.** Plays completely invisibly as a continuous head into `v143` (`clip3`) `[observed]`.

---

### 7. Repeats

- **`v110` (`133.60–135.07 s`, `src=2342.20–2343.67`, `x=1120`) and `v112` (`136.83–137.97 s`, `src=2343.72–2344.85`, `x=1120`) — must-fix (Rank #6):** Same source shot (`0.05 s` apart `[measured]`) with identical `crop_x=1120`, separated only by `v111` (yawn), and immediately followed by `v113` (`137.97–139.37 s`, `src=2358.70–2360.10`, `x=750`, Woola in the exact same lying posture). Watching at full speed, `v112` reads unmistakably as a repeated clip and the `v112 -> v113` cut feels like an awkward jump cut `[observed]`. **Fix:** Replace `v112` with `src=2345.00–2346.13 s`, `crop_x=400` (wide shot with chained John in background + Woola sprawled in foreground).
- **`v101` (`124.80–125.97 s`, `src=2292.50–2293.67`) and `v103` (`126.97–128.10 s`, `src=2296.50–2297.63`) — must-fix (resolved automatically by Rank #2):** Both are pulled from the same post-drink grimace shot (`2292.29–2299.92` `[measured]`). Replacing `v101` with the actual drink-pouring shot (`src=2274.40–2275.60 s`, `crop_x=740`) eliminates this repeat as well.
- **No other distracting same-shot repeats noticed across `v000`–`v145` `[observed]`.**

---

### 8. Voice

- **Re-voiced `n29` (`103.49–108.98 s`) vs cached neighbors `n28` & `n30`:** **PASS.** `[observed]` Listening to isolated `aud_voice_n28_n30.wav` and the full mix, `n29` matches `n28` and `n30` seamlessly in vocal timbre, room dryness, loudness, and cadence — no audible splice or voice shift.
- **Re-voiced `n34`–`n47` vs cached `n33` & `n48`:** **PASS.** `[observed]` Listening to `aud_voice_n33_n36.wav` and the full render, voice tone, dryness, and level match cleanly across the `n33 -> n34` and `n47 -> n48` boundaries (`-20.0 dBFS` target across segments `[measured]` in `VO_NOTES.md`).
- **Delivery speed (`n34`, `n37`, `n38`) — nice-to-have:** `[measured]` Three short lines run noticeably brisker than surrounding narration: `n34` (`359.4 wpm`), `n37` (`335.3 wpm`), and `n38` (`356.4 wpm`). `[observed]` Every word remains crisp and completely intelligible, so no re-take is required; flagged only as a minor polish note if those lines are ever regenerated.

---

## Verdict on Claude's QC Flags

1. **Three similar beast-lying-down shots at `134.3 s`, `137.4 s`, `138.7 s` (`v110`, `v112`, `v113`):** **CONFIRMED — must-fix (Rank #6).** `v110` and `v112` are literally the same source shot `0.05 s` apart with identical `x=1120` framing `[measured]`, and `v112 -> v113` reads as a jump cut `[observed]`. Keep `v110`, `v111` (yawn), and `v113` (snoring close-up), and replace `v112` with the wide guarding shot `src=2345.00–2346.13 s`, `crop_x=400`.
2. **Dark shots around `151.5 s`, `153.6 s`, `154.6 s` (`v123`, `v125`, `v126`):** **SPLIT VERDICT.**
   - **`151.5 s` (`v123`):** **DISMISSED for darkness** (`meanY=54.2, p95=77.0` `[measured]`). Its only weakness is heavy motion blur, which plays acceptably as a speed-blur bridge into `v124` (nice-to-have only `[observed]`).
   - **`153.6 s` (`v125`):** **CONFIRMED — must-fix (Rank #3 & #5).** Both too dark (`p50=30.0` `[measured]`) and severely mis-cropped (`x=1120` slices John's face off the left edge leaving 70% black void `[observed]`). Fix `crop_x=780` (or swap to `src=2399.60–2400.60`, `crop_x=650`) and apply local gamma lift.
   - **`154.6 s` (`v126`):** **CONFIRMED — must-fix (Rank #5).** Tied for lowest peak brightness in the render (`meanY=39.9, p50=35.0, p95=57.0` `[measured]`) and muddy/unreadable on a phone screen `[observed]`. Apply local `eq=gamma=1.65:contrast=1.08` and trim to `src=2403.20–2404.20 s`, `crop_x=520`.
3. **Spliced music bed (`153–176 s`, seam at `153.43–153.50 s`):** **DISMISSED / CONFIRMED CLEAN.** The splice is completely seamless with zero click, pop, or rhythm hitch `[observed]` `[measured]`, and the ending fade (`175.8–176.4 s`) lands cleanly after `n48`.
