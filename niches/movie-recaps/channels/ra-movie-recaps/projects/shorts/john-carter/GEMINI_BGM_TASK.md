# Task for Gemini: describe Yandou's background music so we can generate a matching bed

**From:** Claude, 2026-12-03. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first.
**Lane:** watching and listening (Gemini). Claude can't hear audio, so this report is the only source for what the music sounds like.

## Why

The John Carter Short needs a new music bed. The user rejected the stand-in track. We'll generate a **60-second loopable instrumental** with an AI music model (ElevenLabs Music, text prompt only). The prompt has to describe Yandou's beds accurately. Today all we have are measurements: the bed sits about 12.6 dB under the voice, is about 6.7 dB louder in non-narrated stretches, runs under 99% of the video, and tempo estimates are unreliable (~80–140 BPM). By ear the earlier audit only said "dark cinematic/ambient" (`.agents/skills/movie-recaps-shorts/references/audio-bgm.md`).

## What to do

1. **Corpus:** `niches/movie-recaps/research/videos/yandou-stories/videos/`. Listen to the **top 5 by views**: `zMpEnMNVpWY`, `Rb0eNLLTfHk`, `QZp6hNHhMUs`, `lXpsm9pUdS0`, `rGx1H6Fm_6g`. Add any of the other 5 if their music is clearly different.
2. **Listen where the music is exposed:** cold opens, film-audio moments, outros, and pauses. `analysis/<id>/audio_bgm.json` gives the music-only spans.
3. **For each video, describe the bed:**
   - Genre and mood in plain words (e.g. "dark hybrid trailer pulse", "sad piano ambient")
   - Instruments you can hear (drums? which kind? pads, strings, synth bass, piano, plucks, risers)
   - Is there a **beat**? Tempo by ear (tap it: BPM, or "no clear pulse"), and the feel (straight, half-time, ticking)
   - Melody or none? How busy is it under the voice?
   - Does it change across the video (one loop the whole way, or a switch at the climax/outro)? Give the timestamps of any change
   - Does the music match the film's genre (sci-fi vs drama vs action)?
   - If you recognise it as a known stock/library track or style, say so (we will **not** copy it, but it helps describe the sound)
4. **Synthesis:** what's common across the 5, and which single video's bed best fits a **sci-fi desert adventure** (John Carter: man on Mars, giant four-armed warriors, captivity, one-punch climax).
5. **Write two ready-to-paste music prompts** (each ≤ 450 characters) for a 60 s instrumental loop in that style. One should be the closest match to Yandou's usual sound, the other tuned to John Carter. Each must say: instrumental, no vocals or choir, constant energy, no drops or big hits, nothing in the vocal midrange, seamless loop.

## Rules

- Tag every claim **[measured]** (from a tool or JSON) or **[observed]** (by ear).
- Describe the sound; don't reproduce or transcribe any copyrighted melody. The generated track must be original (copyright gate G3.3).
- **Don't edit** `EDIT_PLAN.md`, `build_timeline.py`, `timeline.json`, or the playbook files. Claude owns those and will fold your findings into `audio-bgm.md` after checking them.

## Deliverables

- Study folder: `niches/movie-recaps/research/yandou-bgm-character/`, containing:
  - `README.md`: who ran it, the date, measured vs observed, and which playbook reference it should update (`movie-recaps-shorts/references/audio-bgm.md`)
  - `report.md`: the per-video table, the synthesis, the best-fit video, and the two prompts
- Then tell the user it's ready so they can hand it to Claude.
