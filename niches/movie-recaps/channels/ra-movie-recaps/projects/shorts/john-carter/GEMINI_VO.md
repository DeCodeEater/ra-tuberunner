# Task for Gemini: voiceover for the John Carter Short

**From:** Claude, 2026-12-03. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first.

## What we need

The narration audio for script **v3.1**: 536 words in 39 sentences. The script is in `SCRIPT_NOTES.md`, section "Script v3.1 (2026-12-03), current".

- **Synthesize narration only.** Skip the two `[CLIP: ...]` lines. They are film audio, and Claude cuts them in during the edit.
- **Don't change the wording.** If a line sounds wrong read aloud, write it up in `VO_NOTES.md` and suggest a fix. Claude owns the script.

## Voice and delivery (Yandou spec, `.agents/skills/movie-recaps-shorts/references/audio-bgm.md`)

| Target | Value |
|---|---|
| Voice | One narrator, using Ra's existing Fish Audio voice (`FISH_VOICE_ID` from the environment). **Don't pick a new voice.** Choosing a voice is a brand decision, so it belongs to the user. If you think a different voice would suit Shorts better, suggest it in `VO_NOTES.md`. |
| Delivery | Flat, fast, energetic storyteller with an even pace. No acting, no whispering, no dramatic slow-downs. |
| Pace | About **210 wpm** overall (Yandou's range is 185–235). Calculate it as 536 ÷ total speech seconds × 60. |
| Pauses | **Leave them as they are.** Claude trims pauses to 0.10–0.15 s in the edit. |
| Speed rule | **Never time-stretch or speed up audio after it's synthesized.** If the pace at `--speed 1.0` comes in under ~195 wpm, synthesize again with `--speed 1.1` (Fish's own prosody setting) and report which speed you used. |

## Steps

1. **Write `media/vo/segments.json`** with one segment per sentence, in order, with ids `n01`–`n39`:
   ```json
   {"segments": [{"id": "n01", "text": "This man took his very first step in a strange desert, and it launched him into the air, then slammed him face-first into the dirt."}]}
   ```
   Where a word needs help, add a `spoken_text` field. TTS reads `spoken_text`, and the captions show `text`. Known cases:
   - "40 percent" → `"forty percent"`
   - Add others only if you hear a mispronunciation, for example "Tars Tarkas" (TARZ TAR-kus), "Thark", "Apache".
2. **Synthesize the whole article in one pass,** so the tone stays consistent across segments. Run from the repo root:
   ```bash
   P=niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/john-carter
   uv run python .agents/skills/video-editor/scripts/tts.py --segments $P/media/vo/segments.json \
     --out-dir $P/media/vo --engine fish --whole-article --cache-dir $P/media/vo/cache \
     --out $P/media/vo/measure.json
   ```
   The API key is read from the `FISH_API_KEY` environment variable. **Never write the key into any file.**
3. **Listen to every segment.** This is the part of the job only you can do. Check for:
   - mispronounced words, or names said differently in different places
   - dropped, repeated or invented words
   - clicks, glitches, or breaths cut off mid-word
   - tone or volume changes between segments
   - segment boundaries that cut a word in half

   If a segment is bad, synthesize it again and check that it still matches its neighbours. If it doesn't match, redo the whole article rather than leave one odd segment.
4. **Measure** the total speech duration and the wpm, and check the result against the pace target.

## Deliverables

Save to `projects/shorts/john-carter/media/vo/` (gitignored):

- `segments.json`, `n01.wav` … `n39.wav`, and `measure.json`

Then write **`VO_NOTES.md`** in the project folder (`projects/shorts/john-carter/`) covering:

- **Settings:** engine, model, voice id (the id is fine to include, the API key is not), speed, and whether you used `--whole-article`
- **Measurements:** total speech duration, overall wpm, and the longest segment
- **Fixes:** every `spoken_text` fix, and every segment you synthesized again, with the reason
- **Listening notes:** for each issue, the segment id and what you heard
- **Suggestions:** any line that's hard to say aloud, with a suggested rewording (Claude decides)

Tag each claim **[measured]** or **[observed]**.

## Ownership

- **Don't edit** `SCRIPT_NOTES.md`, `PROMO.md`, `BRIEF.md` or `GEMINI_*.md`.
- **Don't create `timeline.json`.** Claude builds the edit from your WAV files and `measure.json`.
