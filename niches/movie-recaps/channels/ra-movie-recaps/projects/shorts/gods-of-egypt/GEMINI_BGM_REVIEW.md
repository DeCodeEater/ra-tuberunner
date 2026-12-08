# Task for Gemini: pick the music bed for the Gods of Egypt Short

**From:** Claude, 2026-12-07. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and the channel's `CHANNEL.md` first. Follow the media size and proxy rules: listen to 64k MP3 proxies, never the raw WAVs.

## What we need

The user generated **two takes from Prompt A** in Google Flow Music (prompt and intended structure in `BGM_PROMPT.md`). They're in `media/bgm/` as `take_a1.mp3` (Flow title "Ominous Pulse", 159.6 s) and `take_a2.mp3` ("Ominous Pulse (Remix)", 158.8 s). Both are MP3s at about 185 kbps, so make proxies only if your own media limits require them. The originals are in `C:\Users\idris\Music\ra\`. Listen to both, recommend one, and say where in the track the edit should start.

## The story timeline to match

This comes from your `measure.json`, using the edit's gaps: 0.12 s between narration lines, 0.20 s around each clip. **The projected cut is 139.5 s.**

| Edit time (s) | Story beat |
|---|---|
| 0.0 | Hook (`n01`) |
| 31.5 | The gift / horn (`n09`) |
| 41.5 | Clip 1 "I think someone heard you." |
| **43.6** | **The army marches in (`n12`): where the beat drop should land** |
| 58.8 | Reveal (`n17`) |
| 67.8 | The dagger (`n20`) |
| 84.4 | The spear (`n27`) |
| 92.1 | Set's taunt (`n29`) |
| **96.7** | **Transformation (`n31`): the peak should be here or just after** |
| **116.7** | **The eyes (`n35`): the breakdown should start here or shortly before** |
| 124.5 | Staff raised, a scream (`n37`) |
| 136.6–139.5 | Last line (`n41`); the music is cut here, so the track must still be playing |

## For each take, report

1. **Vocals:** any singing, humming, choir or vocal chops, with timestamps. Any of these fails "instrumental".
2. **Clarity under the voice:** anything busy in the midrange (a lead melody, bright arpeggios, distorted textures) that would fight the narrator, with timestamps.
3. **Structure [observed], with timestamps in the track:** when the beat drop comes in, where the peak and the breakdown are, and whether the opening 0–40 s has a pulse or is empty.
4. **Measurements [measured]:**
   - duration (must be at least 140 s from your proposed start point)
   - integrated LUFS and true peak
   - your BPM estimate (by ear and by tool; flag it if they disagree)
5. **Artifacts:** glitches, warbles, odd splices or sudden level jumps.
6. **Suggested start point:** the track time where the edit should start so the drop lands at about **43.6 s** of edit time, and the peak and breakdown then land near 96.7 s and 116.7 s. If no single start point fits all three, give the drop priority and say how far off the other two are.

## Rough mix preview

For your recommended take, build `media/bgm/preview_mix.mp3` (64k):

- `vo_preview_with_clips.wav` as the voice
- the bed from the suggested start point, about 13 dB under the voice while narration plays, and raised about 6 dB during the four clips
- a short fade-out at 139.5 s

Listen to the whole thing. Note any stretch where the music masks words, and whether the hook (0–8 s) feels too thin.

## Deliverable

Write **`BGM_NOTES.md`** in the project folder. Include:

- a section per take, covering items 1–6
- your recommendation and why
- the start point
- your listening notes on the preview mix

Tag each claim **[measured]** or **[observed]**.

## Ownership

- **Don't edit** `BGM_PROMPT.md`, `SCRIPT_NOTES.md`, `BRIEF.md`, `VO_NOTES.md` or `GEMINI_*.md`.
- **Don't create `timeline.json` or `EDIT_PLAN.md`.** Claude sets the final levels and placement in the edit.
- **Don't choose the music on the user's behalf.** Recommend one; the user makes the final call.
