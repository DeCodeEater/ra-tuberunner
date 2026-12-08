# BGM Review Notes: Gods of Egypt (2016), Short

- **Author:** Gemini (Antigravity)
- **Date:** 2026-12-07
- **Channel / Format:** Ra Movie Recaps / Shorts (`brand/short-form.md` + `.agents/skills/movie-recaps-shorts/references/audio-bgm.md`)
- **Inputs reviewed:**
  - `media/bgm/take_a1.mp3` ("Ominous Pulse", Prompt A take 1)
  - `media/bgm/take_a2.mp3` ("Ominous Pulse (Remix)", Prompt A take 2)
  - `media/vo/vo_preview_with_clips.wav` (`137.724 s`, `-20.8 LUFS` mono, `-20.0 dBFS` speech RMS) and `media/vo/measure.json`
- **Tagging convention:** `[measured]` = computed via `ffprobe`, `ffmpeg -af ebur128=peak=true`, `tools/research/analyze_audio_bgm.py` (`estimate_tempo`), or RMS/FFT sample envelopes; `[observed]` = direct listening audit of 64k stereo MP3 proxies (`take_a1_64k.mp3`, `take_a2_64k.mp3`) and the full rough mix (`media/bgm/preview_mix.mp3`).

---

## Take A1: `take_a1.mp3` ("Ominous Pulse")

1. **Vocals:** None `[observed]`. Clean dark hybrid-electronic / orchestral-synth instrumental from `0.0 s` to `159.57 s`. No singing, humming, choir, or vocal chops anywhere in the track. **Passes "instrumental".**
2. **Clarity under the voice:** Very clean vocal midrange `[observed]`.
   - `0.0–47.9 s`: Sparse low sub-drone, muted woody/electronic ticking, and a low pulsing bassline (`23.9 s+`); almost nothing in the `300 Hz–3 kHz` vocal pocket (`-39.5` to `-31.0 dB` `[measured]`).
   - `47.9–94.8 s`: Kick and clean sub bass sit in the center low end while wide airy string swells sit out in the stereo field, keeping the center midrange open (`voc 300–3k` stays at `-28.7` to `-26.4 dB` `[measured]`).
   - `96.0–133.9 s`: Peak strings and hybrid brass-like synth layers add midrange body (`voc 300–3k` rises to `-24.1` to `-20.6 dB` between `95` and `130 s` `[measured]`), most noticeably from `~105–130 s`, though stereo width keeps them around rather than on top of a centered dry narrator `[observed]`.
3. **Structure `[observed]` (cross-checked with RMS transients `[measured]`):**
   - `0.0–23.9 s`: Quiet rhythmic intro — **has a clear pulse from `0.0 s`** (opening sub-pad hit at `0.0 s` followed by steady muted ticking percussion, not empty/beatless).
   - `23.9–47.9 s`: Pre-drop pulse — deep pulsing synth bass enters cleanly at `23.9 s` (`+13.1 dB/s` jump `[measured]`), building suspense without full drums.
   - `47.9–48.0 s`: **Beat drop** — heavy kick drum, deep clean sub bass, and wide airy string swells enter (`-21.5 -> -15.4 dB` step `[measured]`).
   - `72.0–94.8 s`: **Build / intensification** — layered percussion and rising synth textures build tension (`72–94.8 s`), leading into a deliberate `~1.1 s` pre-peak breath/drop-out (`94.8–95.9 s`, `-38.9 dBFS` trough at `95.4 s` `[measured]`).
   - `96.0–133.9 s`: **Full-power peak** — pounding drums, massive sub bass, and soaring wide strings (`-12.9 dBFS` impact at `96.0 s`, sustaining `-14.5` to `-17.9 dB` `[measured]`).
   - `133.9–155.8 s`: **Sudden breakdown** — drops abruptly (`-7.0 dB` step `[measured]`) to sparse dark synth pads and a slow heartbeat sub pulse.
   - `155.8–159.57 s`: **Tail / fade-out** — clean fade to silence by `~158.0 s` (`-73.2 dBFS` `[measured]`).
4. **Measurements `[measured]` & BPM:**
   - **Duration:** `159.573 s` (`48000 Hz`, 2 ch, `185.4 kbps` MP3; usable audio before fade-out `~155.8 s`). From the proposed `4.40 s` start point: **`155.17 s` remaining to EOF** (`>= 140 s`, passes with `+15.17 s` margin) and **`151.4 s` of clean non-fading music** (still playing strongly at `139.5 s` edit time with `11.9 s` spare tail).
   - **Loudness / Peak:** `-16.6 LUFS` integrated, `LRA 12.0 LU`, True Peak `-0.4 dBFS` `[measured]`. (Sliced `[4.40, 143.90 s]` measures `-16.2 LUFS` integrated, `LRA 10.9 LU` `[measured]`.)
   - **BPM:** **~80 BPM half-time feel (`160 BPM` double-time subdivision)** `[observed]` — every major section lands on an exact `24.0 s` (`8-bar` at `80 BPM`) grid (`0.0`, `24.0`, `48.0`, `72.0`, `96.0 s`). Tool (`analyze_audio_bgm.py` `estimate_tempo`): `40–110 s` body measures **`79.8 BPM`** (`mid`, conf `3.99`) and **`78.9 BPM`** (`side`, conf `2.69`), matching the ear; full-track overall reads `161.5 BPM` (`mid`, conf `2.95`, exact `2x` double-time) and `123.0 BPM` (`side`, conf `2.06`, low confidence — flagged as an outlier caused by the quiet intro/outro).
5. **Artifacts:** None `[observed]`. No warbles, AI vocal smear, or unintended splices. The `94.8–95.9 s` dip (`-38.9 dBFS` `[measured]`) is a clean intentional pre-peak pause/breath, and the `23.9 s`, `47.9 s`, and `133.9 s` transitions are clean musical bar boundaries.
6. **Suggested start point:** **`4.40 s`** (`0:04.40` in `take_a1.mp3`), which aligns `48.00 s` (`47.90 s` kick transient) to `43.60 s` (`43.50 s`) in Claude's projected `139.5 s` edit:
   - **Drop (`48.0 s` track):** lands at **`43.6 s` edit time** (`0.0 s` offset — exact match for `n12`, *"Seconds later, thousands of armored soldiers..."*).
   - **Peak (`96.0 s` track):** lands at **`91.6 s` edit time** (`-5.1 s` early vs `96.7 s` Transformation `n31`; hits right at `n29` Set's taunt `92.1 s` and holds full peak across `n31` Transformation `96.7–103.6 s` and the battle).
   - **Breakdown (`133.9–134.0 s` track):** lands at **`129.5–129.6 s` edit time** (`+12.8` to `+12.9 s` late vs `116.7 s` The eyes `n35`; hits during `n39` *"and for some reason, he let Horus live"* `128.9–132.5 s` and leaves `n40–n41` over the dark heartbeat pulse through `139.5 s`).

---

## Take A2: `take_a2.mp3` ("Ominous Pulse (Remix)")

1. **Vocals:** **FAILS "instrumental" `[observed]`.** Prominent processed, stuttered/distorted rhythmic vocal chops (robotic vocal stabs) enter at **`~95.5 s`** and run continuously through **`~127.0 s`** (`1:35.5–2:07.0`).
2. **Clarity under the voice:** Busy midrange `[observed]`.
   - From `~15 s` to `~95 s`, a bright melodic synth pluck/arpeggio riff occupies the vocal midrange (`voc 300–3k` `-30.3` to `-24.7 dB` `[measured]`).
   - Between `50` and `80 s`, the sub-bass actually drops out (`<120 Hz` falls to `-25.5 dB` while `voc 300–3k` climbs to `-24.7 dB` `[measured]`), leaving the midrange brighter and busier than the low end.
   - From `95.5` to `127.0 s`, distorted vocal chops and gritty lead synth textures sit directly in the narrator's frequency range.
3. **Structure `[observed]` (cross-checked with RMS transients `[measured]`):**
   - `0.0–32.0 s`: Quiet rhythmic intro — **has a pulse from `0.0 s`** (dark pad + hi-hat tick), with the melodic synth arp entering around `~15 s`.
   - `32.0–48.0 s`: Early kick and sub-bass entry at `32.0 s` (`-14.5 dBFS` hit `[measured]`), functioning more like an early verse groove than a main drop.
   - `48.0–80.0 s`: Mid-track groove where the sub-bass pulls back and bright synth arps + claps dominate.
   - `80.0–95.5 s`: Build — sub-bass returns around `80 s`, with risers and drums intensifying from `88 s` into a brief `95.0 s` dip (`-34.1 dBFS` `[measured]`).
   - `95.7–127.0 s`: **Full-power peak** — driving drums, heavy bass, gritty synth leads, and distorted vocal chops.
   - `127.0–146.5 s`: **Breakdown** — sparse dark synth chords and gentle pulse from `~127–130 s` onward.
   - `146.5–158.83 s`: **Early fade-out** — drops rapidly from `146.5 s` (`-34.9 dBFS` at `146.75 s`, `-50.0 dBFS` by `151.0 s` `[measured]`), effectively silent for the final `~8 s`.
4. **Measurements `[measured]` & BPM:**
   - **Duration:** `158.827 s` (`48000 Hz`, 2 ch, `185.7 kbps` MP3; usable audio ends around `~146.5–147.0 s`, about `9 s` earlier than `take_a1`).
   - **Loudness / Peak:** `-17.5 LUFS` integrated, `LRA 7.3 LU`, True Peak `-1.3 dBFS` `[measured]`.
   - **BPM:** **~80 BPM half-time / ~160 BPM double-time** `[observed]`. Tool (`estimate_tempo`): overall `mid = 157.8 BPM` (conf `2.90`), `side = 165.4 BPM` (conf `3.42`); `40–110 s` `mid = 157.8 BPM` (conf `3.37`), `side = 164.1 BPM` (conf `3.30`) — tool locks onto the ~160 BPM double-time subdivision, matching the ear's double-time feel.
5. **Artifacts:** Harsh, distorted/glitchy vocal-chop synth textures during the peak (`95.5–127.0 s` `[observed]`), an awkward mid-track loss of sub-bass weight (`50–80 s` `[measured + observed]`), and an uneven stepped fade-out tail (`146.5–152 s` `[measured + observed]`).
6. **Suggested start point:** **None recommended** because the track fails the instrumental requirement and its structure cannot hit both the `43.6 s` drop and the `140 s` duration floor:
   - Starting from `0.0 s` puts the `32.0 s` kick entry `11.6 s` early (`32.0 s` vs `43.6 s`), puts the `80.0 s` sub return `36.4 s` late, and leaves the usable tail ending around `146.5 s`.
   - Sliding to align the `80.0 s` sub return to `43.6 s` (`start_s = 36.4 s`) leaves only `122.4 s` of file (`< 140 s` fail) and fades out around `110 s` edit time.

---

## Recommendation & Start Point

| Criterion | `take_a1.mp3` ("Ominous Pulse") | `take_a2.mp3` ("Ominous Pulse (Remix)") |
|---|---|---|
| Instrumental (no vocals) | **PASS** — 0 vocals `[observed]` | **FAIL** — vocal chops `95.5–127.0 s` `[observed]` |
| Midrange clarity under voice | Clean; open center pocket `[observed]` | Busy arp (`15–95 s`) + gritty vocal chops `[observed]` |
| Intro (`0–40 s`) pulse | Yes, ticking pulse from `0.0 s` `[observed]` | Yes, pulse + distracting arp from `~15 s` `[observed]` |
| Usable tail past `139.5 s` (from start) | **PASS** — `151.4 s` before fade (`155.2 s` EOF) `[measured]` | Shortened early fade (`~146.5 s` from `0.0 s`) `[measured]` |
| Alignment to `43.6 / 96.7 / 116.7 s` | Drop exact (`43.6 s`), peak `-5.1 s`, breakdown `+12.9 s` `[measured]` | Cannot align drop without failing `< 140 s` length `[measured]` |

- **Recommendation:** **`take_a1.mp3` ("Ominous Pulse")** `[observed + measured]`. It is a clean instrumental with zero vocals, keeps the vocal midrange clear for narration, hits the `43.6 s` army drop cleanly, builds through a dramatic breath into a massive peak across the transformation (`n31`) and fight (`n32–n38`), and drops into a haunting heartbeat breakdown as Set spares Horus (`n39–n41`) with `~12 s` of clean tail to spare past `139.5 s`. *(Final selection belongs to the user.)*
- **Proposed start point (`in`):** **`4.40 s`** in `take_a1.mp3` (landing the `48.0 s` drop / `47.9 s` kick transient at `43.6 s` / `43.5 s` edit time).
- **G3.3 reminder:** Record Google Flow's commercial-use / monetization terms for the user's account before final publish.

### Beat Map at `start_s = 4.40 s` (Projected `139.5 s` Edit Timeline)

| Edit time (s) | Story beat | Track time (`edit + 4.40 s`) | What `take_a1.mp3` is doing `[observed + measured]` |
|---|---|---|---|
| `0.0` | Hook (`n01`) | `4.40 s` | Quiet dark synth drone + muted ticking pulse (see preview notes on intro level) |
| `19.6` | Approaching gift (`n06`) | `24.00 s` | Deep pulsing synth bass enters under the ticking pulse |
| `31.5` | The gift / horn (`n09`) | `35.90 s` | Pulsing bass + ticking suspense groove |
| `41.5` | Clip 1: *"I think someone heard you."* | `45.90 s` | Tension holding right before the drop; clip swell window |
| **`43.6`** | **Army marches in (`n12`)** | **`48.00 s`** (`47.90 s` hit) | **Beat drop:** heavy kick, deep clean sub bass, wide airy strings (`0.0 s` offset) |
| `58.8` | Reveal (`n17`) | `63.20 s` | Driving dark hybrid groove with open midrange |
| `67.8` | The dagger (`n20`) | `72.20 s` | **Build begins (`72.0 s`):** extra percussion and rising textures |
| `84.4` | The spear (`n27`) | `88.80 s` | Rising tension and layered percussion |
| `92.1` | Set's taunt (`n29`) | `96.50 s` | **`90.4–91.5 s` breath -> `91.6 s` full-power peak impact** (`-5.1 s` vs `96.7 s`) |
| **`96.7`** | **Transformation (`n31`)** | **`101.10 s`** | **Full-power peak** in full swing: pounding drums, massive sub, soaring strings |
| **`116.7`** | **The eyes (`n35`)** | **`121.10 s`** | Still at full peak energy (carries through `n37` staff raised & `n38` scream) |
| `124.5` | Staff raised, a scream (`n37`) | `128.90 s` | Climax peak continues -> **breakdown hits at `129.6 s` (`134.0 s` track, `+12.9 s` vs `116.7 s`)** on `n39` |
| `136.6–139.5` | Last line (`n41`), cut music | `141.00–143.90 s` | Sparse dark pads + slow heartbeat pulse playing steadily (still `~12 s` before track fades) |

---

## Rough Mix Preview (`media/bgm/preview_mix.mp3`)

### Build Specs & Measurements `[measured]`
- **File:** `media/bgm/preview_mix.mp3` (`139.500 s`, `48000 Hz`, 2 ch stereo MP3, `64.0 kbps`, `1,116,525` bytes).
- **Voice source:** `media/vo/vo_preview_with_clips.wav` (`137.724 s`, mono `-20.0 dBFS` speech RMS / `-20.8 LUFS` mono, centered `L=R` at `0 dB` gain, padded `1.776 s` to `139.50 s`). Note: `vo_preview_with_clips.wav` uses `0.07 s` narration gaps (`137.72 s`), which is `1.80 s` shorter than the projected edit's `0.12 s` gaps (`139.52 s`), so the four `+6 dB` clip swells in the preview were aligned to the actual clip spans inside `vo_preview_with_clips.wav` (`40.95–42.89 s`, `65.34–66.76 s`, `88.84–90.60 s`, `113.50–115.04 s`) with `0.15 s` cosine ramps.
- **Bed gain:** `take_a1.mp3` starting at `4.40 s`, attenuated `-17.6 dB` (`-16.2 LUFS` sliced -> `-33.8 LUFS`, ~`13.0 dB` below `-20.8 LUFS` voice LUFS overall; `+6.0 dB` during clips; `0.70 s` fade-out at `138.80–139.50 s`).
- **Achieved RMS by section `[measured]`** (vs `-20.0 dBFS` speech/clip RMS):
  - Hook (`0–8 s`): `-44.5 dBFS` (`24.5 dB` under voice)
  - Post-drop narration (`45–90 s`): `-34.2 dBFS` (`14.2 dB` under voice)
  - Peak narration (`92–128 s`): `-31.9 dBFS` (`11.9 dB` under voice)
  - Clip swells (`+6 dB` lift): Clip 1 `-32.7 dBFS`, Clip 2 `-28.5 dBFS`, Clip 3 `-28.9 dBFS`, Clip 4 `-26.5 dBFS`
- **Overall mix loudness:** `-18.1 LUFS` integrated, `LRA 1.0 LU`, True Peak `-4.7 dBFS` (`-4.23 dBFS` sample peak, zero clipping) `[measured]`. *(Note: final Shorts render will normalize to `~ -8` to `-9 LUFS` per `brand/short-form.md`, capped at `<= -1 dBTP`.)*

### Listening Notes `[observed]`
- **Hook (`0–8 s`, `n01`–`n02`):** **Yes, at flat `-17.6 dB` gain the hook (`0–8 s`) feels too thin.** Because `take_a1.mp3` has `~11–12 LU` of dynamic range (`LRA`), calibrating the bed's overall LUFS to `-13 dB` under voice pushes the quiet `4.4–24.0 s` intro down to `-44.5 dBFS` (`~24.5 dB` under voice). The ticking pulse is barely audible behind `n01`–`n05` until the pulsing bass enters at `19.6 s` (`n06`). **Suggestion for Claude's final edit:** ride the intro (`0.0–19.6 s` edit time) up by **`+6` to `+8 dB`** so the ticking pulse sits around `~16–18 dB` under voice during the hook, then ease smoothly back to base level as the sub bass enters at `19.6 s`.
- **Word masking:** **Zero unintelligible or masked words across the full `139.5 s` mix.** Every line `n01`–`n41` and all four clips remain clear and intelligible:
  - `0–90 s`: Completely clean; the centered voice dominates effortlessly over the wide pads and sub-bass.
  - `91.6–129.6 s` (peak, `n29`–`n39`): At `-11.9 dB` under voice, the pounding kick and soaring strings feel powerful and exciting without drowning out any words (`n31` *"black-armored beast"*, `n32` *"pillars"*, `n35` *"glowing eyes"*, `n36` *"screamed in agony"* all read clearly). If extra vocal headroom is wanted in the densest stretch (`~100–125 s`), trimming the peak by `1–2 dB` (to `~ -13` to `-14 dB` under voice) gives even cleaner separation, though it already works as-is.
- **Drop, peak, and breakdown feel:**
  - The `43.6 s` drop lands with great impact right out of Clip 1 (`"I think someone heard you."`) onto `"Seconds later, thousands of armored soldiers..."` (`n12`).
  - Clip swells (`+6 dB`) work smoothly on Clips 1–3; Clip 4 (`"You're not fit to be King."`) sits right inside the peak, so a `+6 dB` boost puts the bed at `-26.5 dBFS` (`6.5 dB` under the dialogue) — still completely intelligible, though `+4 dB` would feel slightly less crowded if the peak stays at `-12 dB`.
  - The `129.6 s` breakdown (`134.0 s` track) hitting right as Set spares Horus (`n39`) and continuing under `n40`–`n41` creates a strong emotional drop-off into the ending cut at `139.5 s`.

---

## Files Written & Ownership Check

- **Created:** `media/bgm/preview_mix.mp3` (`64k` stereo MP3, `139.50 s`) and `BGM_NOTES.md` (this file).
- **Left untouched:** `BGM_PROMPT.md`, `SCRIPT_NOTES.md`, `BRIEF.md`, `VO_NOTES.md`, `GEMINI_BGM_REVIEW.md`, `GEMINI_TRAILER_INVENTORY.md`, `GEMINI_VO.md`; `timeline.json` and `EDIT_PLAN.md` were not created.
