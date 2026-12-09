# Task for Gemini: voiceover for The Thing Short

**From:** Claude, 2026-12-08. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first. This is step 5 of CHANNEL.md "New Short: order of work".

## What we need

The narration audio for **script v1, which the user approved on 2026-12-08**: 424 words in 38 sentences. It's in `SCRIPT_NOTES.md` under "Script v1 (2026-12-08), current".

- **The segments file is already written.** `media/vo/segments.json` has 38 segments, `n01`–`n38`, one per sentence, copied verbatim from the approved script. Use it as is.
  - `n02` already has a `spoken_text` that spells out "one hundred thousand". Its caption `text` keeps "100,000".
- **Synthesize narration only.** The four `[CLIP: ...]` lines are film audio, and Claude cuts them in during the edit. They fall after `n09`, `n20`, `n25` and `n31`.
- **Don't change the wording.** If a line sounds wrong read aloud, write it up in `VO_NOTES.md` and suggest a fix. Claude owns the script.
- **The cut list already exists.** `build_timeline.py` pins every shot to a word in these lines and re-times itself from your WAVs. So the file names and ids must stay exactly `n01.wav` … `n38.wav`.

## Voice and settings: same as the Gods of Egypt Short

| Setting | Value |
|---|---|
| Engine / model | `fish`, `s2.1-pro-free` (as logged in `projects/shorts/gods-of-egypt/VO_NOTES.md`) |
| Voice | Ra's existing Fish voice, `FISH_VOICE_ID` from the environment (`45e8dcfa5c364f16af99cf8d823f5113`). **Don't pick a new voice.** That's a brand decision, so it belongs to the user. |
| Sampling | `--speed 1.0 --temperature 0.9 --top-p 0.9` |
| Mode | Per-segment, with a cache (no `--whole-article`), as on Gods of Egypt and John Carter v4 |
| Delivery | Flat, fast, energetic storyteller with an even pace. No acting, no whispering, no dramatic slow-downs (`.agents/skills/movie-recaps-shorts/references/audio-bgm.md`) |
| Pace | Expect about **246 wpm** (Gods of Egypt measured 246.25 at these settings, John Carter 237.9). Calculate it as 424 ÷ total speech seconds × 60. |
| Pace limits | The cut list passes every copyright rule from 236 to 256 wpm. **If the overall pace comes in under 232 wpm, report it before synthesizing again:** Claude decides whether to re-fit the cuts or ask for `--speed 1.05`. |
| Speed rule | **Never time-stretch or speed up audio after it's synthesized.** |

Run from the repo root:

```bash
P=niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/the-thing
uv run python .agents/skills/video-editor/scripts/tts.py --segments $P/media/vo/segments.json \
  --out-dir $P/media/vo --engine fish --speed 1.0 --temperature 0.9 --top-p 0.9 \
  --cache-dir $P/media/vo/cache --out $P/media/vo/measure.json
```

The API key is read from `FISH_API_KEY`. **Never write the key into any file.**

## Words to listen for

Add a `spoken_text` field only if you hear a word go wrong. TTS reads `spoken_text`, and the captions show `text`.

- **"fillings"** (`n05`, `n28`, `n31`, `n33`) must not sound like "feelings". The whole ending depends on it.
- **"Juliette"** (`n16`, `n18`, `n21`, `n34`), said the same way every time (zhoo-lee-ET).
- **"one hundred thousand"** in `n02`: check it comes out as one smooth number.
- **"Mid-flight"**, the first two words of the Short (`n01`). They must be crisp; the hook starts on them.
- "flamethrower", "porcelain", "spotless", "spat", "tentacles", "sprinklers".
- **Short punchy lines that must stay crisp:** `n19` "Kate counted them.", `n20` "But there were only four.", `n32` "Kate sent him to the wall."
- **`n27` "But who else had been copied?"** is the only question in the narration. A natural question lift is fine. It shouldn't sound like a quiz.
- **The last line, `n38` "And one of them wasn't human."**, is the open-loop ending. It must not trail off, whisper or drop in pitch.

## Listening checks

This is the part only you can do. Listen to every segment and check for:

- mispronounced words, or names said differently in different places
- dropped, repeated or invented words
- clicks, glitches, or breaths cut off mid-word
- tone or volume jumps between neighbouring segments

If a segment is bad, synthesize it again and check that it still matches its neighbours.

## Film clips (Claude has set the points; please confirm them)

Extract the four lines from `D:\Movies\Movies\The.Thing.2011.720p.Bluray.mkv.mkv`, **English track only (`-map 0:a:1`; stream 0:1 is a Persian dub)**. Downmix to 48 kHz mono and normalize to −20 dBFS.

| After | Line | In–out (s) | Length | Check |
|---|---|---|---|---|
| `n09` | Griggs: "No, everything's fine." | 2525.60–2527.10 | 1.50 s | The "Uh, no," before it is cut cleanly |
| `n20` | Kate: "You said there were five?" | 2937.40–2938.70 | 1.30 s | |
| `n25` | Kate: "Burn it!" | 3028.70–3030.10 | 1.40 s | |
| `n31` | Adam: "So I'm gonna get killed because I floss?" | 3712.70–3714.25 | 1.55 s | **Re-trimmed by Claude** from the audio envelope (speech about 3712.78–3714.1). Confirm "floss?" is complete. The out-point must stay before 3714.59 (the film cuts to Kate there). |

- **If a clip clips a word,** report the in- and out-points you'd use instead. Each clip must stay under 2.0 s. Don't change the points anywhere else: Claude updates `build_timeline.py`.
- **Preview (for listening only):** build `vo_preview_with_clips.wav` / `.mp3` with the same spacing as the edit: 0.12 s between narration lines, 0.20 s around each clip, and 0.30 s of tail.

## Deliverables

- **In `projects/shorts/the-thing/media/vo/` (gitignored):**
  - `n01.wav` … `n38.wav`
  - `measure.json`
  - the four clip WAVs (`clip1_fine.wav`, `clip2_five.wav`, `clip3_burn.wav`, `clip4_floss.wav`)
  - the preview
- **`VO_NOTES.md` in the project folder**, covering:
  - **Settings:** engine, model, voice id (never the key), speed and sampling
  - **Measurements:** total speech duration, overall wpm, longest and shortest segments, peak level, and the preview length
  - **Clips:** confirmed or corrected in- and out-points, and the length of each
  - **Fixes:** every `spoken_text` fix and every segment you synthesized again, with the reason
  - **Listening notes:** for each issue, the segment id and what you heard
  - **Suggestions:** any line that's hard to say aloud, with a suggested rewording (Claude decides)

Tag each claim **[measured]** or **[observed]**.

## Ownership

- **Don't edit** `SCRIPT_NOTES.md`, `BRIEF.md`, `MEDIA_NOTES.md`, `WATCH.md`, `EDIT_PLAN.md`, `BGM_PROMPT.md`, `PROMO.md`, `build_timeline.py` or `GEMINI_*.md`, and don't change the `text` fields in `segments.json`.
- **Don't create `timeline.json`.** Claude builds the edit from your WAVs, `measure.json` and the clip points.
