# Task for Gemini: voiceover for the Gods of Egypt Short

**From:** Claude, 2026-12-07. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first. This is step 5 of CHANNEL.md "New Short: order of work".

## What we need

The narration audio for **script v2, which the user approved on 2026-12-07**: 521 words in 41 sentences, in `SCRIPT_NOTES.md` under "Script v2 (2026-12-07), current".

- **The segments file is already written:** `media/vo/segments.json` has 41 segments, `n01`–`n41`, one per sentence, copied verbatim from the approved script. Use it as is.
- **Synthesize narration only.** The four `[CLIP: ...]` lines are film audio, and Claude cuts them in during the edit. They fall after `n11`, `n19`, `n28` and `n34`.
- **Don't change the wording.** If a line sounds wrong read aloud, write it up in `VO_NOTES.md` and suggest a fix. Claude owns the script.

## Voice and settings: same as the John Carter Short

| Setting | Value |
|---|---|
| Engine / model | `fish`, `s2.1-pro-free` (as logged in `projects/shorts/john-carter/VO_NOTES.md`) |
| Voice | Ra's existing Fish voice, `FISH_VOICE_ID` from the environment (`45e8dcfa5c364f16af99cf8d823f5113`). **Don't pick a new voice.** That's a brand decision, so it belongs to the user. |
| Sampling | `--speed 1.0 --temperature 0.9 --top-p 0.9` |
| Mode | Per-segment, with a cache (no `--whole-article`). John Carter v4 shipped this way, and it avoided pause-splitting errors at the clip points. |
| Delivery | Flat, fast, energetic storyteller with an even pace. No acting, no whispering, no dramatic slow-downs (`.agents/skills/movie-recaps-shorts/references/audio-bgm.md`). |
| Pace | Expect about **235 wpm** (John Carter measured 237.9 at these settings). Anything from 210 to 240 is fine. Calculate it as 521 ÷ total speech seconds × 60. |
| Speed rule | **Never time-stretch or speed up audio after it's synthesized.** If the pace comes in under ~195 wpm, synthesize again with `--speed 1.1` and report it. |

Run from the repo root:

```bash
P=niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/gods-of-egypt
uv run python .agents/skills/video-editor/scripts/tts.py --segments $P/media/vo/segments.json \
  --out-dir $P/media/vo --engine fish --speed 1.0 --temperature 0.9 --top-p 0.9 \
  --cache-dir $P/media/vo/cache --out $P/media/vo/measure.json
```

The API key is read from `FISH_API_KEY`. **Never write the key into any file.**

## Words to listen for

Add a `spoken_text` field only if you hear a word go wrong. TTS reads `spoken_text`, and the captions show `text`.

- **"Horus"** (HOR-us) appears in 11 segments, and **"Set"** in many. Make sure they sound the same everywhere, and that "Set" doesn't get swallowed into the next word ("Set urged", "Set looked").
- "Goddess of Love", "the Nile", "black-armored", "Horus's".
- Short punchy lines that must stay crisp: `n14` "It was a signal.", `n30` "That was it."
- **The last line, `n41`**, is the ending's open loop. It must not trail off or drop in pitch at the end.

## Listening checks

This is the part only you can do. Listen to every segment and check for:

- mispronounced words, or names said differently in different places
- dropped, repeated or invented words
- clicks, glitches, or breaths cut off mid-word
- tone or volume jumps between neighbouring segments

If a segment is bad, synthesize it again and check that it still matches its neighbours.

## Preview with the film clips (for listening only)

Extract the four lines from `D:\Movies\Movies\Gods.of.Egypt.2016.1080p.10bit.BluRay.8CH.x265.HEVC-PSA.mkv`. Downmix to 48 kHz mono and normalize to −20 dBFS. **Trim each to the spoken words, and keep every clip under 2.0 s:**

| After | Line | Subtitle cue (s) |
|---|---|---|
| `n11` | "I think someone heard you." | 696.92–698.98 (needs trimming) |
| `n19` | "I love you, too, brother." | 774.60–776.17 |
| `n28` | "I thought your sight was perfect." | 894.44–896.20 |
| `n34` | "You're not fit to be King." | second half of 1021.32–1024.56 (about 1022.9–1024.5) |

Build `vo_preview_with_clips.wav` / `.mp3`: narration with 0.07 s gaps and 0.20 s around each clip. **Report each clip's exact trimmed in and out points.** Claude uses those in `timeline.json`.

## Deliverables

- **In `projects/shorts/gods-of-egypt/media/vo/` (gitignored):**
  - `n01.wav` … `n41.wav`
  - `measure.json`
  - the four clip WAVs
  - the preview
- **`VO_NOTES.md` in the project folder**, covering:
  - **Settings:** engine, model, voice id (never the key), speed and sampling
  - **Measurements:** total speech duration, overall wpm, longest and shortest segments, peak level, preview length (must be under 180 s)
  - **Clips:** the trimmed in and out points and the length of each
  - **Fixes:** every `spoken_text` fix and every segment you synthesized again, with the reason
  - **Listening notes:** for each issue, the segment id and what you heard
  - **Suggestions:** any line that's hard to say aloud, with a suggested rewording (Claude decides)

Tag each claim **[measured]** or **[observed]**.

## Ownership

- **Don't edit** `SCRIPT_NOTES.md`, `BRIEF.md`, `MEDIA_NOTES.md` or `GEMINI_*.md`, and don't change the `text` fields in `segments.json`.
- **Don't create `timeline.json` or `EDIT_PLAN.md`.** Claude builds the edit from your WAVs, `measure.json` and the clip points.
