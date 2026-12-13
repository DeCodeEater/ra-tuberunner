# Voiceover Notes: Monster Hunter (2020), Short (script A)

- **Author:** Claude (the user asked Claude to make it; Gemini's lane per CHANNEL.md step 5), 2026-12-13.
- **Script:** [SCRIPT.md](SCRIPT.md) A, "The broken promise". 43 narration lines, 510 words, 4 film lines.

## Settings [measured]

- `tts.py --engine fish`, run with `uv run --env-file .env`. Model `s2.1-pro-free`, the channel narrator voice (`45e8dcfa…`, from `FISH_VOICE_ID`), speed 1.0, temperature 0.9, top_p 0.9.
- One call per sentence (`n01`–`n43`), not `--whole-article`, as on John Carter. Cache in `media/vo/cache/`.
- 48 kHz mono 16-bit WAV, silence-trimmed, RMS-normalized to −20 dBFS.

## Measurements [measured]

| Metric | Value |
|---|---|
| Speech | 125.2 s for 510 words, 244 wpm (John Carter: 238) |
| Longest / shortest line | 6.14 s / 1.22 s |
| Slowest line | `n11` "But back in the cave, something unbelievable happened." 184 wpm (likely a dramatic pause; listen) |
| Dead air inside a line | none ≥ 0.45 s (`silencedetect -35 dB`) |
| Preview | `vo_preview_with_clips.wav` / `.mp3`: **136.5 s**, with 0.12 s between lines, 0.2 s around film lines, 1 s tail |

**Runtime: 136.5 s.** No length target since the named tests were retired (2026-12-13); hold shots the way the Yandou playbook measures.

## Film lines [measured]

Subtitle cues run about 1.0 s early against the film audio. Cuts were placed from local Whisper word timings (`small.en`, no cloud) and a loudness envelope, with 50 ms fades, RMS-matched to −20 dBFS. **Not yet checked by ear.**

| File | Source (s) | Length | Trimmed off |
|---|---|---|---|
| `clip1_more_of_them.wav` | 1359.66–1360.45 | 0.79 s | "I'm sorry." and the swear word |
| `clip2_youre_alive.wav` | 1691.30–1692.60 | 1.30 s | "Link." |
| `clip3_gotta_go.wav` | 1760.30–1761.45 | 1.15 s | "No!" before it |
| `clip4_coming_home.wav` | 1970.08–1970.95 | 0.87 s | "But" (whispered; Whisper's words were unreliable here, the cut is from the loudness envelope. Check that "But" is gone and "home" isn't clipped) |

All four are under the 2.0 s ceiling.

## Line starts in the preview (s)

n01 0.0 · clip1 14.0 · n05 15.0 · n11 35.6 · n19 58.6 · clip2 73.8 · clip3 90.3 · n34 106.8 · clip4 131.1 · n43 132.1 (full list: `media/vo/preview_starts.json`).

## Script C, for comparison only (2026-12-13)

The user asked to hear C. Same settings, shared cache. `media/vo_c/`: 30 lines, 366 words, 89.4 s of speech at 246 wpm; preview `vo_c_preview_with_clips.mp3` **98.1 s** with clips 2–4 (C has no "There's more of them!"). Fast lines: `n04` "And none of them had noticed her yet." (337 wpm), `n06` (325). Slow: `n26` "Clearly, these monsters couldn't stand the sun." (186). No dead air ≥ 0.45 s.

## Files (gitignored, `media/vo/`)

`segments.json`, `measure.json`, `n01.wav`–`n43.wav`, `clips/clip1…4.wav`, `vo_preview_with_clips.wav` / `.mp3`, `preview_starts.json`.
