# Voiceover Notes: John Carter (2012), Short (Script v4 draft 2)

- **Author:** Gemini (Antigravity)
- **Date:** 2026-12-03
- **Channel / Format:** Ra Movie Recaps / Shorts (Yandou style: `.agents/skills/movie-recaps-shorts/references/audio-bgm.md` + `brand/short-form.md`)
- **Script source:** `SCRIPT_NOTES.md`, section "Script v4 draft 2 (2026-12-03), awaiting user approval" (48 narration sentences, 648 whitespace words, plus 3 film-audio `[CLIP]` lines)
- **Tagging convention:** `[measured]` = computed from `measure.json`, WAV headers, `ffmpeg silencedetect` / RMS envelopes, or `placement_draft.json`; `[observed]` = direct listening audit of the WAV files.

---

## Settings

- **Engine:** `fish` (`tts.py --engine fish`, reading `FISH_API_KEY` and `FISH_VOICE_ID` from environment variables; API key never written to disk) `[measured]`
- **Model:** `s2.1-pro-free` `[measured]`
- **Voice ID:** `45e8dcfa5c364f16af99cf8d823f5113` (Ra's existing Fish Audio narrator voice) `[measured]`
- **Speed / Sampling:** `speed = 1.0`, `temperature = 0.9`, `top_p = 0.9` `[measured]`
- **`--whole-article`:** `false` (per-segment synthesis with SHA-256 cache in `media/vo/cache/`). Using per-segment synthesis preserved all 33 unchanged v3.1 lines on cache hits while synthesizing the 15 updated/added v4 draft 2 segments (`n29`, `n34`–`n47`), and avoided DP pause-splitting errors across 48 sentences and 3 film-clip insertion points. Tone, timbre, and volume consistency across cached and newly synthesized segments were verified by listening to all 15 new WAVs alongside their cached neighbors (`n28`, `n30`, `n33`, `n48`) `[observed]`.
- **Output format:** `48000 Hz`, `1` channel (mono), `16-bit PCM` WAV, RMS-normalized by `tts.py` to `-20.0 dBFS` `[measured]`.

---

## Measurements `[measured]`

| Metric | Value | Notes |
|---|---|---|
| Narration segments | `48` (`n01`–`n48`) | 33 unchanged (preserved from v3.1 cache), 15 newly synthesized (`n29`, `n34`–`n47`); first `tts.py` pass synthesized `n29` and `n34`–`n40` before a transient `ConnectionResetError` (`WinError 10054`), and the retry cached those 8 and synthesized `n41`–`n47` |
| Word count | `648` whitespace words (`656` alphanumeric tokens) | Matches `SCRIPT_NOTES.md` v4 draft 2 |
| Total speech duration | `163.4196 s` | Sum of `n01.wav`–`n48.wav` |
| Speech rate (narration only) | `237.92 wpm` | `648 / 163.4196 * 60` |
| Per-segment WPM range | `196.5` (`n11`) to `359.4` (`n34`) wpm | Zero `measure.json` warnings. Three short, predominantly single-syllable new lines exceed `320` wpm (`n34` `359.4`, `n37` `335.3`, `n38` `356.4`); all three were audited by ear and confirmed crisp with zero dropped words `[observed]` |
| Longest segment | `n01` (`6.0641 s`, 25 words, `247.4 wpm`) | *"This man took his very first step in a strange desert, and it launched him into the air, then slammed him face-first into the dirt."* |
| Shortest segment | `n38` (`1.0102 s`, 6 words, `356.4 wpm`) | *"It was there to guard him."* |
| Peak sample amplitude | `0.4758` max across all 48 WAVs | Zero clipping (`< 0.99`), `rms_dbfs = -20.0` on all 48 segments |
| Internal dead air (new WAVs) | `0` spans `>= 0.45 s` inside `n29` or `n34`–`n47` | Checked via `ffmpeg silencedetect=n=-35dB:d=0.40` |
| Audition preview (`vo_preview_with_clips.wav` / `.mp3`) | `173.6395 s` total (`223.91 wpm` overall) | `163.4196 s` speech + `5.9400 s` extracted film clips (`1.94 s` + `2.10 s` + `1.90 s`) + `4.2800 s` spacers (`0.07 s` narration gaps, `0.20 s` around clips); under the `180 s` Shorts ceiling |
| Preview narration pauses (`vo_narration_only.wav`) | Median `0.127 s` (min `0.050 s`, max `0.225 s`, `n = 137`) | Built with `0.07 s` spacers between `tts.py`'s `0.04 s` trimmed edges; fits Yandou's `0.10–0.15 s` pause target and `185–235 wpm` overall pace (`223.91 wpm`) |

---

## Changes (v3.1 -> v4 draft 2)

1. **Preserved cached lines (`33` segments):**
   - `n01`–`n23` unchanged (keeping `n02` `"spoken_text": "Turns out this place had less than forty percent of Earth's gravity."`).
   - Old v3.1 `n24` (*"Yet the most chilling moment was still to come."*) removed; old `n25`–`n29` shifted to `n24`–`n28` (cache hits).
   - Old v3.1 `n32`–`n35` shifted to `n30`–`n33` (cache hits).
   - Old v3.1 `n39` (*"Only then did John realize he had understood every single word."*) shifted to `n48` (cache hit).
2. **Newly synthesized (`15` segments: `n29`, `n34`–`n47`):**
   - **`n29`** (`5.4924 s`, 21 words): *"Back at their city, a rival warrior wanted him dead, but Tars proudly showed him off to the entire tribe instead."* (replaces old `n30`+`n31`).
   - **`n34`** (`2.0035 s`, 12 words): *"He had no idea what it was about to do to him."*
   - **`n35`** (`4.1624 s`, 15 words): *"When he woke up chained to a wall, a huge toad-faced beast crept in, growling."*
   - **`n36`** (`3.1489 s`, 12 words): *"But instead of attacking, it flopped down across the exit and yawned."*
   - **`n37`** (`1.0737 s`, 6 words): *"It wasn't there to eat him."*
   - **`n38`** (`1.0102 s`, 6 words): *"It was there to guard him."*
   - **`n39`** (`4.0500 s`, 15 words): *"So the moment it dozed off, John snapped his chains and leapt across the ruins."*
   - **`n40`** (`3.1750 s`, 13 words): *"But the second he landed, the beast was already there, waiting for him."*
   - **`n41`** (`5.3520 s`, 20 words): *"He ran, he jumped walls, he even launched himself into the sky, but every time, the beast got there first."*
   - **`n42`** (`2.8537 s`, 12 words): *"Finally, he jumped up to a window high above the Thark camp."*
   - **`n43`** (`3.3379 s`, 15 words): *"But the beast chased him straight into the crowd, barking up at his hiding spot."*
   - **`n44`** (`3.0247 s`, 10 words): *"Immediately, the warriors surrounded it and beat it with sticks."*
   - **`n45`** (`1.1891 s`, 5 words): *"John could have stayed hidden."*
   - **`n46`** (`4.0486 s`, 16 words): *"Instead, he leapt down to stop them, and hit one of the giant warriors just once."*
   - **`n47`** (`2.0051 s`, 8 words): *"The warrior flew backward and never got up."*
3. **New preview clip (`clip2_how_the_hell.wav`):**
   - Extracted `"How the hell did you..."` from `John Carter (2012) 1080p Bluray x264 1.70GB.mkv` at `2371.10–2373.20 s` (`2.10 s`, per `WOOLA_WATCH.md`), 48 kHz mono PCM16, RMS-normalized to `-20.0 dBFS` (`peak_after = 0.8258`, `+19.635 dB` gain from `-39.635 dBFS` raw) to match `clip1_virginia.wav` (`-20.17 dBFS`) and `clip2_one_blow.wav` (`-20.00 dBFS`) in the preview mix `[measured]`.
4. **No re-rolls or extra `spoken_text` fixes needed:** Zero segments required regeneration for pronunciation, artifact, or boundary defects `[observed]`.

---

## Listening Notes `[observed]`

All 15 newly synthesized WAVs (`n29`, `n34`–`n47`), their immediate cached neighbors (`n28`, `n30`, `n33`, `n48`), and `clip2_how_the_hell.wav` were listened to directly:

- **Proper nouns & tricky words:**
  - `"Tars"` (`n29`): clean `TARZ`, matches `n30` and earlier occurrences.
  - `"toad-faced"` (`n35`), `"dozed off"` (`n39`), `"leapt"` (`n39`, `n46`), `"Thark"` (`n42`): all crisp and natural, consistent with `"Thark"` in `n33`.
- **High-WPM short lines (`n34`, `n37`, `n38`):**
  - `n34` (`359.4 wpm`), `n37` (`335.3 wpm`), and `n38` (`356.4 wpm`) read quickly because they consist of short one-syllable words, but every word is cleanly articulated with zero slurring, clipped edges, or dropped syllables.
- **Word accuracy & boundary checks:** All 15 new WAVs match `SCRIPT_NOTES.md` v4 draft 2 word for word with zero dropped, repeated, or invented words, zero clicks or metallic artifacts, and clean start/end edges.
- **Tone & level consistency:** `n29` blends smoothly between cached `n28` and `n30`; `n34` picks up naturally after cached `n33`; `n47` leads cleanly into `[CLIP 3]` and cached `n48`.
- **Film clip `[CLIP 2]` (`clip2_how_the_hell.wav`, `2371.10–2373.20 s`):** `"How the hell did you..."` is clear and unclipped, with a brief `~0.3 s` low ambient/breath lead-in (`2371.10–2371.40 s`) and a clean end after `"you"` before `2373.20 s`.

---

## Handoff Notes (for Claude)

1. **`media/vo/words.json` still reflects v3.1.** Re-run faster-whisper word alignment for the shifted/new WAVs (`n24`–`n48`) before running `build_timeline.py` / `timeline.json`.
2. **Runtime headroom:** With `0.12 s` narration gaps (as used in `build_timeline.py`, vs `0.07 s` in `placement_draft.json`) and `0.20 s` clip gaps, `44` narration-to-narration gaps add `5.28 s` + `6` clip gaps (`1.20 s`) = `6.48 s` of gaps on top of `163.42 s` speech + `5.94 s` clips = **`175.84 s`** before the ending hold (~`4.16 s` remaining under the `180 s` Shorts limit).

---

## Files Written

- **Gitignored (`media/vo/`):**
  - `segments.json` (48 segments, `{"segments": [...]}` format, `n02` `spoken_text`)
  - `n01.wav`–`n48.wav` (48 kHz mono PCM16, `-20.0 dBFS` RMS)
  - `measure.json`
  - `clip2_how_the_hell.wav` (`2371.10–2373.20 s`, `2.10 s`; existing `clip1_virginia.wav` and `clip2_one_blow.wav` untouched)
  - `vo_narration_only.wav`, `vo_preview_with_clips.wav`, `vo_preview_with_clips.mp3`, `placement_draft.json`
- **Project doc:** `VO_NOTES.md` (this file). `SCRIPT_NOTES.md`, `PROMO.md`, `BRIEF.md`, `EDIT_PLAN.md`, `GEMINI_*.md`, `build_timeline.py`, `timeline.json`, and `media/vo/words.json` were not touched.
