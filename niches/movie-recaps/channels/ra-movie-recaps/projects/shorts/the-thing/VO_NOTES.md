# Voiceover Notes: The Thing (2011), Short (Script v1)

- **Author:** Gemini (Antigravity)
- **Date:** 2026-12-08
- **Channel / Format:** Ra Movie Recaps / Shorts (Yandou style: `.agents/skills/movie-recaps-shorts/references/audio-bgm.md` + `brand/short-form.md`)
- **Script source:** `SCRIPT_NOTES.md`, section "Script v1 (2026-12-08), current" (38 narration sentences `n01`–`n38`, 424 whitespace words, plus 4 film-audio `[CLIP]` lines after `n09`, `n20`, `n25`, and `n31`)
- **Tagging convention:** `[measured]` = computed from `measure.json`, WAV headers/samples, `ffmpeg silencedetect`, or 50 ms RMS envelopes; `[observed]` = direct listening audit of the 4 MP3 reels, individual clip proxies, and `vo_preview_with_clips.mp3`.

---

## Settings

- **Engine:** `fish` (`tts.py --engine fish`, reading `FISH_API_KEY` and `FISH_VOICE_ID` from environment variables; API key never written to disk) `[measured]`
- **Model:** `s2.1-pro-free` `[measured]`
- **Voice ID:** `45e8dcfa5c364f16af99cf8d823f5113` (Ra's existing Fish Audio narrator voice) `[measured]`
- **Speed / Sampling:** `speed = 1.0`, `temperature = 0.9`, `top_p = 0.9` `[measured]`
- **`--whole-article`:** `false` (per-segment synthesis with SHA-256 cache in `media/vo/cache/`, matching Gods of Egypt and John Carter v4) `[measured]`
- **Output format:** `48000 Hz`, `1` channel (mono), `16-bit PCM` WAV, silence-trimmed and RMS-normalized by `tts.py` to `-20.0 dBFS` `[measured]`

---

## Measurements `[measured]`

| Metric | Value | Notes |
|---|---|---|
| Narration segments | `38` (`n01`–`n38`) | Zero `measure.json` warnings; `0` segments needed re-synthesis |
| Word count | `424` whitespace words | Matches approved Script v1 (`segments.json` untouched) |
| Total speech duration | `104.7936 s` | Sum of `n01.wav`–`n38.wav` |
| Speech rate (narration only) | `242.76 wpm` | `424 / 104.7936 * 60`; inside the `236–256 wpm` cut-list window; no post-synthesis time-stretching applied |
| Per-segment WPM range | `168.4` (`n34`) to `332.0` (`n32`) wpm | `n34` is `10` words with parenthetical commas (`3.562 s`); `n32` is `6` short words (`1.084 s`, *"Kate sent him to the wall."*), crisp and punchy by ear `[observed]` |
| Longest segment | `n05` (`5.6318 s`, `21` words, `223.7 wpm`) | *"Minutes before takeoff, a young scientist named Kate had found four bloody tooth fillings next to a shower full of blood."* |
| Shortest segment | `n19` (`0.8177 s`, `3` words, `220.1 wpm`) | *"Kate counted them."* |
| Peak sample amplitude | `0.4565` max across all 38 WAVs (`n08`) | Zero clipping (`< 0.99`), `rms_dbfs = -20.00` on all 38 segments |
| Internal dead air | `0` spans `>= 0.40 s` across `n01`–`n38` | Checked via `ffmpeg silencedetect=n=-35dB:d=0.40` |
| Film clips total (`4` clips) | `5.9992 s` | `1.7497 s + 1.3005 s + 1.3993 s + 1.5497 s` (every clip `< 2.0 s`) |
| Preview (`vo_preview_with_clips.wav` / `.mp3`) | `116.6527 s` | `104.7936 s` speech + `5.9992 s` clips + `5.8600 s` spacers (`33 * 0.12 s` narration gaps + `8 * 0.20 s` clip gaps + `0.30 s` tail); `63.35 s` under the `180 s` Shorts ceiling |

---

## Clips

Source: `D:\Movies\Movies\The.Thing.2011.720p.Bluray.mkv.mkv`, English audio track only (`-map 0:a:1`, stream `0:2`, `aac`, `48000 Hz`, 2ch; stream `0:1` is Persian `mp3`). Downmixed to `48000 Hz` mono `16-bit PCM` WAV and RMS-normalized to `-20.0 dBFS` via `_audio.normalize_wav_rms`.

| File | After | Line | Status | In (s) | Out (s) | Length (s) | Raw RMS / Gain / Peak `[measured]` | Notes `[measured]` + `[observed]` |
|---|---|---|---|---|---|---|---|---|
| `clip1_fine.wav` | `n09` | Griggs: *"No, no, everything's fine."* | **Corrected** (was `2525.60–2527.10`) | `2526.00` | `2527.75` | `1.7497` | `-28.926 dBFS` / `+8.926 dB` / `0.4359` | Original `2525.60–2527.10` had `~0.45 s` of helicopter noise before *"No, no,"* and cut mid-word in *"everything's"*, dropping *"-thing's fine."* 50 ms RMS envelope shows *"Uh..."* at `2525.10–2525.50`, pause `2525.55–2526.00`, *"No, no,"* `2526.05–2526.60`, *"everything's fine."* `2526.80–2527.60`. Trimming to `2526.00–2527.75` (`1.75 s`, `< 2.0 s`) isolates the full line cleanly with no *"Uh..."* bleed. Claude to update `build_timeline.py`. |
| `clip2_five.wav` | `n20` | Kate: *"You said there were five?"* | **Confirmed** | `2937.40` | `2938.70` | `1.3005` | `-36.826 dBFS` / `+16.826 dB` / `0.5273` | Clean, crisp, unclipped, `< 2.0 s`. |
| `clip3_burn.wav` | `n25` | Kate: *"Burn it!"* | **Confirmed** | `3028.70` | `3030.10` | `1.3993` | `-24.425 dBFS` / `+4.425 dB` / `0.4841` | Punchy, complete shout with creature/flamethrower ambiance, `< 2.0 s`. |
| `clip4_floss.wav` | `n31` | Adam: *"So I'm gonna get killed because I floss?"* | **Confirmed** | `3712.70` | `3714.25` | `1.5497` | `-34.897 dBFS` / `+14.897 dB` / `0.5288` | Full line intact; *"floss?"* finishes cleanly (final `"s"` + brief room tone) well before the `3714.59 s` picture cut, `< 2.0 s`. |

---

## Fixes

- **`spoken_text` edits:** `0`. Existing `n02` `spoken_text` (*"one hundred thousand"*) worked cleanly; no new `spoken_text` overrides were needed `[observed]`.
- **Re-synthesized segments:** `0`. All 38 segments passed on the first synthesis with clean diction, consistent timbre, and `242.76 wpm` overall pace `[measured]` + `[observed]`.

---

## Listening Notes `[observed]`

All 38 narration segments were audited via four `64k` mono MP3 reels (`n01`–`n10`, `n11`–`n20`, `n21`–`n30`, `n31`–`n38`), individual clip MP3 proxies, and the full `vo_preview_with_clips.mp3`:

- **Target words and phrases:**
  - **"fillings" / "filling"** (`n05`, `n28`, `n31`, `n33`): clearly pronounced with a short `"i"` (*"fillings"*) in every instance — never sounds like *"feelings"*.
  - **"Juliette"** (`n16`, `n18`, `n21`, `n34`): pronounced consistently across all four occurrences as standard English `JOO-lee-et` (hard `"J"`, not French `zhoo-lee-ET`). Kept as-is because forcing phonetic `zh` in Fish English TTS tends to introduce artifacts, and the pronunciation is natural and identical every time.
  - **"one hundred thousand"** (`n02`): delivered as one smooth number.
  - **"Mid-flight"** (`n01`): crisp, sharp hook opening.
  - **"flamethrower"** (`n25`, `n30`), **"porcelain"** (`n33`), **"spotless"** (`n13`, `n34`), **"spat"** (`n06`), **"tentacles"** (`n11`), **"sprinklers"** (`n26`), **"shone"** (`n30`): all crisp and clear.
- **Short punchy lines, question, and open-loop ending:**
  - `n19` (*"Kate counted them."*, `0.8177 s`), `n20` (*"But there were only four."*, `1.089 s`), `n32` (*"Kate sent him to the wall."*, `1.084 s`): dry, crisp, and punchy.
  - `n27` (*"But who else had been copied?"*, `1.164 s`): natural question lift, does not sound like a quiz.
  - `n38` (*"And one of them wasn't human."*, `1.248 s`): energetic open-loop delivery; holds pitch and forward momentum through *"human"* without trailing off or whispering.
- **Pacing notes:**
  - `n21` (`180.2 wpm`, `3.662 s`) and `n34` (`168.4 wpm`, `3.562 s`) are slightly slower than the `242.76 wpm` average due to their internal commas (*"Behind her, ..."` and *"The radio operator, the one Juliette blamed, ..."*), but both sound natural, match neighboring timbre and loudness, and have zero internal dead air (`< 0.40 s`).
- **Word accuracy, artifacts, and transitions:**
  - All 38 segments match `segments.json` verbatim with zero dropped, repeated, or invented words, zero clicks/glitches, and zero mid-word boundary cuts.
  - In `vo_preview_with_clips.mp3`, all four clip handoffs (`n09 -> clip1 -> n10`, `n20 -> clip2 -> n21`, `n25 -> clip3 -> n26`, `n31 -> clip4 -> n32`) sit at matched perceived loudness (`-20.0 dBFS` RMS) and flow naturally.

---

## Suggestions

- None needed for wording: all 38 lines read cleanly and naturally aloud at `242.76 wpm`.
- **Action for Claude:** update `clip1_fine` in `build_timeline.py` from `2525.60–2527.10` (`1.50 s`) to **`2526.00–2527.75`** (`1.75 s`) so *"No, no, everything's fine."* is complete.

---

## Files Written & Handoff Notes

- **In `media/vo/` (gitignored):**
  - `n01.wav`–`n38.wav` (48 kHz mono 16-bit PCM, `-20.0 dBFS` RMS)
  - `measure.json`
  - `clip1_fine.wav` (`2526.00–2527.75 s`, `1.7497 s`)
  - `clip2_five.wav` (`2937.40–2938.70 s`, `1.3005 s`)
  - `clip3_burn.wav` (`3028.70–3030.10 s`, `1.3993 s`)
  - `clip4_floss.wav` (`3712.70–3714.25 s`, `1.5497 s`)
  - `vo_preview_with_clips.wav`, `vo_preview_with_clips.mp3` (`116.6527 s`)
- **Project doc:** `VO_NOTES.md` (this file).
- **Untouched files verified:** `SCRIPT_NOTES.md`, `BRIEF.md`, `MEDIA_NOTES.md`, `WATCH.md`, `EDIT_PLAN.md`, `BGM_PROMPT.md`, `PROMO.md`, `build_timeline.py`, `GEMINI_VO.md`, and `media/vo/segments.json` were not modified; `timeline.json` was not created.
