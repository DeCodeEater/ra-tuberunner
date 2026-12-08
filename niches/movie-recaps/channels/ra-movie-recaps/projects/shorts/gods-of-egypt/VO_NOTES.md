# Voiceover Notes: Gods of Egypt (2016), Short (Script v2)

- **Author:** Gemini (Antigravity)
- **Date:** 2026-12-07
- **Channel / Format:** Ra Movie Recaps / Shorts (Yandou style: `.agents/skills/movie-recaps-shorts/references/audio-bgm.md` + `brand/short-form.md`)
- **Script source:** `SCRIPT_NOTES.md`, section "Script v2 (2026-12-07), current" (41 narration sentences `n01`–`n41`, 521 whitespace words, plus 4 film-audio `[CLIP]` lines after `n11`, `n19`, `n28`, and `n34`)
- **Tagging convention:** `[measured]` = computed from `measure.json`, WAV headers/samples, `ffmpeg silencedetect`, or RMS envelopes; `[observed]` = direct listening audit of the MP3 reels, clip proxies, and `vo_preview_with_clips.mp3`.

---

## Settings

- **Engine:** `fish` (`tts.py --engine fish`, reading `FISH_API_KEY` and `FISH_VOICE_ID` from environment variables; API key never written to disk) `[measured]`
- **Model:** `s2.1-pro-free` `[measured]`
- **Voice ID:** `45e8dcfa5c364f16af99cf8d823f5113` (Ra's existing Fish Audio narrator voice) `[measured]`
- **Speed / Sampling:** `speed = 1.0`, `temperature = 0.9`, `top_p = 0.9` `[measured]`
- **`--whole-article`:** `false` (per-segment synthesis with SHA-256 cache in `media/vo/cache/`, matching John Carter v4 to avoid pause-splitting errors across the four clip insertion points) `[measured]`
- **Output format:** `48000 Hz`, `1` channel (mono), `16-bit PCM` WAV, silence-trimmed (`-40 dB`, `0.04 s` pad) and RMS-normalized by `tts.py` to `-20.0 dBFS` `[measured]`

---

## Measurements `[measured]`

| Metric | Value | Notes |
|---|---|---|
| Narration segments | `41` (`n01`–`n41`) | Zero `measure.json` warnings; `1` segment (`n12`) re-rolled once for tighter delivery (see Fixes) |
| Word count | `521` whitespace words (`522` alphanumeric tokens) | Matches `SCRIPT_NOTES.md` Script v2 |
| Total speech duration | `126.9434 s` (`126.9435 s` rounded sum in `measure.json`) | Sum of `n01.wav`–`n41.wav` |
| Speech rate (narration only) | `246.25 wpm` | `521 / 126.9434 * 60`; no post-synthesis time-stretching applied |
| Per-segment WPM range | `170.1` (`n12`) to `330.8` (`n41`) wpm | `n12` is `11` words / `22` syllables (`3.8801 s`); `n41` is `16` short words (`2.9023 s`), crisp and clear by ear `[observed]` |
| Longest segment | `n31` (`6.8942 s`, `22` words, `191.5 wpm`) | *"Horus transformed into a towering golden warrior with giant wings, and Set answered by becoming a black-armored beast with glowing red eyes."* |
| Shortest segment | `n30` (`0.6438 s`, `3` words, `279.6 wpm`) | *"That was it."* |
| Peak sample amplitude | `0.5092` max across all 41 WAVs (`n16`) | Zero clipping (`< 0.99`), `rms_dbfs = -20.00` on all 41 segments |
| Internal dead air | `0` spans `>= 0.40 s` across `n01`–`n41` | Checked via `ffmpeg silencedetect=n=-35dB:d=0.40` |
| Film clips total (`4` clips) | `6.6603 s` | `1.9395 s + 1.4200 s + 1.7608 s + 1.5400 s` (every clip `< 2.0 s`) |
| Preview (`vo_preview_with_clips.wav` / `.mp3`) | `137.7237 s` (`226.98 wpm` overall) | `126.9434 s` speech + `6.6603 s` clips + `4.1200 s` spacers (`36 * 0.07 s` narration gaps + `8 * 0.20 s` clip gaps); `42.28 s` under the `180 s` Shorts ceiling |
| Narration-only preview (`vo_narration_only.wav`) | `129.7434 s` | `41` segments with `0.07 s` spacers (`40 * 0.07 s = 2.80 s`) |
| Projected edit duration (`0.12 s` / `0.20 s` gaps) | `139.5238 s` | `126.9434 s` speech + `6.6603 s` clips + `5.9200 s` gaps (`36 * 0.12 s` + `8 * 0.20 s`); `40.48 s` headroom under `180 s` |

---

## Clips

Source: `D:\Movies\Movies\Gods.of.Egypt.2016.1080p.10bit.BluRay.8CH.x265.HEVC-PSA.mkv` (`0:a:0`, 48 kHz 7.1 AAC downmixed to 48 kHz mono 16-bit PCM WAV and RMS-normalized to `-20.0 dBFS` via `_audio.normalize_wav_rms`).

| File | After | Line | In (s) | Out (s) | Length (s) | Raw RMS / Gain / Peak `[measured]` | Notes `[measured]` + `[observed]` |
|---|---|---|---|---|---|---|---|
| `clip1_heard_you.wav` | `n11` | *"I think someone heard you."* | `697.12` | `699.06` | `1.9395` | `-40.217 dBFS` / `+20.217 dB` / `0.5025` | Starts after `696.8 s` (clear of Trailer A shot `696.3–696.8` per G1.7) and after the preceding shout ends (`<= 696.98 s`); full line unclipped, `< 2.0 s` |
| `clip2_love_you_brother.wav` | `n19` | *"I love you, too, brother."* | `774.64` | `776.06` | `1.4200` | `-42.291 dBFS` / `+22.291 dB` / `0.4847` | Brief soft breath lead-in, full whispered line clear, stops cleanly before the dagger stab impact at `776.22 s`, `< 2.0 s` |
| `clip3_sight_perfect.wav` | `n28` | *"I thought your sight was perfect."* | `894.38` | `896.14` | `1.7608` | `-38.167 dBFS` / `+18.167 dB` / `0.4574` | Starts cleanly in the `-40.0 dBFS` pause after Set's laugh (`893.92–894.24 s`), captures final `"t"` in `"perfect"`, stops before `896.26 s` hit, `< 2.0 s` |
| `clip4_not_fit_king.wav` | `n34` | *"You're not fit to be King."* | `1022.90` | `1024.44` | `1.5400` | `-40.086 dBFS` / `+20.086 dB` / `0.5567` | Starts in the `-51.3` to `-54.7 dBFS` gap after `"And do all Egypt a favor"`, completely isolates `"You're not fit to be King."`, `< 2.0 s` (note G1.7: picture uses Trailer A range `1022.3–1025.8`, keep visual `< 2.0 s` with non-trailer neighbors) |

---

## Fixes

- **`spoken_text` edits:** `0`. Every name and phrase pronounced cleanly on `text` as written in `segments.json` `[observed]`.
- **Re-synthesized segments (`1`):**
  - **`n12`** (*"Seconds later, thousands of armored soldiers marched straight into the coronation."*): The first synthesis measured `3.8143 s` (`173.0 wpm`) and sounded slightly slower and heavier after `"Seconds later,"` than neighboring `n11` (`225.3 wpm`) and `n13` (`226.4 wpm`). Its cache entry (`f9f4f1cf64d82100da8de9de9c81c8aa`) was cleared and `n12` was re-synthesized at the same settings (`3.8801 s`, `170.1 wpm`), yielding a brighter, more energetic delivery that blends smoothly out of `[CLIP 1]` and into `n13` `[observed]`.

---

## Listening Notes `[observed]`

All 41 narration segments were audited via four `64k` mono MP3 reels (`n01`–`n11`, `n12`–`n21`, `n22`–`n31`, `n32`–`n41`), the `n12` neighbor check (`n11`–`n12`–`n13`), the four normalized clip proxies, and the full `vo_preview_with_clips.mp3`:

- **Target names and tricky phrases:**
  - **"Horus"** (`HOR-us`, 11 segments: `n04`, `n07`, `n10`, `n11`, `n26`, `n31`, `n33`, `n35`, `n36`, `n39`, `n40`) and **"Horus's"** (`HOR-us-iz`, `n07`): pronounced consistently and clearly everywhere.
  - **"Set"** (`n07`, `n15`, `n16`, `n19`, `n22`, `n24`, `n28`, `n29`, `n31`, `n33`, `n34`, `n36`, `n37`, `n39`): crisp final `"t"` throughout, never swallowed into following words (including `"Set urged"` / `"Set looked"` / `"Set answered"`).
  - **"Goddess of Love"** (`n05`, `n39`), **"the Nile"** (`n16`), **"black-armored"** (`n31`): all clean and natural.
- **Short punchy lines & ending:**
  - `n14` (*"It was a signal."*, `0.7759 s`, `309.3 wpm`) and `n30` (*"That was it."*, `0.6438 s`, `279.6 wpm`): crisp, dry, and punchy.
  - `n41` (*"But he had no idea what his lover had just given up to save his life."*, `2.9023 s`, `330.8 wpm`): energetic open-loop delivery; holds pitch and forward momentum right through `"to save his life"` without trailing off.
- **Word accuracy, artifacts, and continuity:**
  - All 41 segments match `segments.json` verbatim with zero dropped, repeated, or invented words, zero clicks or metallic glitches, and zero mid-word boundary clipping.
  - Neighboring segments match cleanly in timbre, pitch floor, and loudness (`-20.00 dBFS` RMS).
- **Preview clip transitions (`vo_preview_with_clips.mp3`):**
  - All four narration-to-clip-to-narration handoffs (`n11 -> clip1 -> n12`, `n19 -> clip2 -> n20`, `n28 -> clip3 -> n29`, `n34 -> clip4 -> n35`) sit at matched perceived loudness (`-20.0 dBFS` RMS) and preserve natural story pacing.

---

## Suggestions

- None needed for wording: all 41 lines read smoothly and energetically aloud, and `n12` fits cleanly after its re-roll.

---

## Files Written & Handoff Notes

- **In `media/vo/` (gitignored):**
  - `n01.wav`–`n41.wav` (48 kHz mono 16-bit PCM, `-20.0 dBFS` RMS)
  - `measure.json`
  - `clip1_heard_you.wav` (`697.12–699.06 s`, `1.9395 s`)
  - `clip2_love_you_brother.wav` (`774.64–776.06 s`, `1.4200 s`)
  - `clip3_sight_perfect.wav` (`894.38–896.14 s`, `1.7608 s`)
  - `clip4_not_fit_king.wav` (`1022.90–1024.44 s`, `1.5400 s`)
  - `vo_narration_only.wav`, `vo_preview_with_clips.wav`, `vo_preview_with_clips.mp3`
- **Project doc:** `VO_NOTES.md` (this file).
- **Untouched files verified:** `SCRIPT_NOTES.md`, `BRIEF.md`, `MEDIA_NOTES.md`, `BGM_PROMPT.md`, `GEMINI_TRAILER.md`, `GEMINI_VO.md`, and `media/vo/segments.json` were not modified; `timeline.json` and `EDIT_PLAN.md` were not created.
