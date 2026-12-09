# Task for Gemini: listening check, narration and music (The Intouchables long-form)

**From:** Claude, 2026-12-09. **Channel:** Ra Movie Recaps (long-form). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first. Do this after the thumbnail task (`GEMINI_THUMBNAIL.md`), or alongside it: the two touch different files.

## What's already done

- **The narration has been synthesized by Claude.** It's in `media/vo/`: `h01.wav` … `cta.wav`, 133 segments, from `media/vo/segments.json` (copied verbatim from the approved `SCRIPT.md`). Measurements are in `media/vo/measure.json`.
  - Settings: Fish `s2.1-pro-free`, Ra's voice (`FISH_VOICE_ID` = `45e8dcfa5c364f16af99cf8d823f5113`), `--speed 1.0 --temperature 0.9 --top-p 0.9`, per segment with a cache.
  - Total speech 690.4 s (11:30), 2,691 words, **233.9 wpm** overall [measured].
- **The music** is `media/bgm/warm_horizon.mp3` (the user's Google Flow take). Claude's measurements are in `BGM_PROMPT.md`, "Take received".

## What only you can do: listen

**Proxy rule (AGENTS.md):** convert to MP3 64–96k before listening. Don't load the WAVs. Suggested: concatenate the 133 segments in id order with 0.4 s of silence between them into one `media/vo/vo_review.mp3` (about 12:25), and listen in chunks.

### Narration: check every segment for

- mispronounced words, or a name said differently in different places;
- dropped, repeated or invented words (compare against `segments.json`);
- clicks, glitches, or breaths cut off mid-word;
- tone, speed or volume jumps between neighbouring segments;
- delivery: calm, confident storyteller (long-form, Movie Recaps style), not hyped and not whispery.

### Words to listen for

- **Names**, the same way every time: Philippe (French, fee-LEEP, not "Philip"), Driss (DREESS), Magalie, Yvonne, Elisa, **Eléonore**, Alice, Mina, Adama.
- **Real people** in `f08`–`f09`: Philippe Pozzo di Borgo, Abdel Sellou.
- **Art and music words:** Dalí, Goya (`e22`), Berlioz (`e23`), Maserati.
- **Places:** Paris, Senegal, Algeria, Morocco.
- **Numbers:** "nineteen ninety-three" (`f08`) and "twenty twenty-three" (`f10`) come from `spoken_text`. Check they sound like years.
- **Fastest and slowest segments** [measured]:
  - fastest: `f01` (299 wpm), `f03` (290), `n40` (284), `n43` (283). Check they don't sound rushed;
  - slowest: `l21` (177), `f08` (185), `n22` (187), `h03` (188). Check for long gaps inside the line.
- **The CTA** (`cta`): "Subscribe to Ra Movie Recaps for the next one. Thanks for watching." Clear, not salesy.

### Music: listen to `warm_horizon.mp3` once through

- Any beat, pulse or rhythmic ticking? Claude's numbers show a weak 1-second periodicity, probably slow swells. Confirm which.
- Any melody you could hum?
- Any vocal sounds?
- Does it sound right under a calm narrator for a warm comedy-drama? Optional: mix 30 s of `vo_review.mp3` with the music about 22 dB under, and say whether the voice stays clear.

## Fixing problems

- **If a word is mispronounced,** add a `spoken_text` field to that segment in `segments.json` (TTS reads `spoken_text`; never change `text`) and synthesize **that segment only** again with the same settings:

  ```bash
  P=niches/movie-recaps/channels/ra-movie-recaps/projects/long/the-intouchables
  uv run python .agents/skills/video-editor/scripts/tts.py --segments $P/media/vo/segments.json \
    --out-dir $P/media/vo --engine fish --speed 1.0 --temperature 0.9 --top-p 0.9 \
    --cache-dir $P/media/vo/cache --out $P/media/vo/measure.json
  ```

  The cache skips every unchanged segment, so this re-runs only the edited ones. Check the new take still matches its neighbours.
- **If a segment glitches** with no text change, delete its cache entry (the `.wav`/`.json` pair named by its digest in `measure.json`) and re-run the same command.
- **Don't change the wording.** If a line is awkward to say aloud, suggest a rewording in `VO_NOTES.md`; Claude owns the script.
- **Never time-stretch or speed up audio.** The API key comes from `FISH_API_KEY`; never write it into a file.

## Deliverables

- Fixed WAVs in `media/vo/` (same file names) and the updated `measure.json`.
- `vo_review.mp3`.
- **`VO_NOTES.md` in the project folder:**
  - **Settings:** as above, plus any change you made.
  - **Measurements:** total speech, overall wpm, peak level (after any fixes).
  - **Fixes:** every `spoken_text` added and every segment re-synthesized, with the reason.
  - **Listening notes:** segment id and what you heard, for every issue.
  - **Music:** pulse / melody / vocals findings, and the optional voice-over-music check.
  - **Suggestions:** any line that's hard to say aloud, with a rewording (Claude decides).

Tag each claim **[measured]** or **[observed]**.

## Ownership

- **Don't edit** `SCRIPT.md`, `SCRIPT_NOTES.md`, `BRIEF.md`, `PROMO.md`, `BGM_PROMPT.md`, `SCENE_MAP.md`, `WATCH.md`, or the `text` fields in `segments.json`.
- **Don't create `EDIT_PLAN.md` or `timeline.json`.** Claude builds the edit from your fixed WAVs and `measure.json`.
