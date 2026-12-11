# Project Brief: Edge of Tomorrow (2014), Short

**Status: ready for the film watch (2026-12-11).** Next: the main Gemini chat runs the watch with `film-watcher` subagents ([CHANNEL.md](../../../CHANNEL.md), "Watching a film in parallel"), in batches of 4, 4 and 3, and `WATCH.md` is written. No segment pick or script before that is finished.

## 1. Scope

- **Channel / format:** Ra Movie Recaps, Short (Yandou style), 1:1 1080x1080, 30 fps. Spec: `movie-recaps-shorts` playbook + [brand/short-form.md](../../../brand/short-form.md).
- **Film pick:** user, 2026-12-11.
- **Segment, working title, runtime:** not chosen yet. Claude proposes 2–4 segments from `WATCH.md`, and the user picks.

## 2. Source

- **`s1`:** `D:\Movies\Movies\Edge Of Tomorrow 2014 1080p DS4K SDR BluRay x265 10bit H.mkv`
- **Length:** 6869.9 s. The credits start at 6346.5 s (from the long-form project's notes), so the watch covers 0–6346.5 s.
- **Video:** HEVC 10-bit, 1920x1080, 29.97 fps, with black letterbox bars top and bottom (about 2.39:1 picture).
- **Audio:** use stream 0:1, English AC3 5.1 (`-map 0:1`). Stream 0:2 is a Hindi dub; never use it.
- **Subtitles:** `media/transcript.srt`, the film file's own English SDH track (1,402 cues). Ignore the encoder's ad cues at the start and during the credits.
- **Subtitle sync:** lines up with no shift needed and no drift. Speech starts about 0.25 s after the cue in all four quarters of the film, over 315 cues that follow a silence [measured].

## 3. Watch proxies

`media/watch/part_01.mp4` to `part_11.mp4` (gitignored): 854x480, 15 fps, H.264, English audio at 64k stereo. The exact times are also in `media/watch/parts.json`.

| Part | Start (s) | End (s) | Length |
|---|---|---|---|
| 01 | 0.0 | 544.08 | 9:04 |
| 02 | 544.08 | 1125.194 | 9:41 |
| 03 | 1125.194 | 1722.757 | 9:58 |
| 04 | 1722.757 | 2314.916 | 9:52 |
| 05 | 2314.916 | 2913.38 | 9:58 |
| 06 | 2913.38 | 3489.356 | 9:36 |
| 07 | 3489.356 | 4060.359 | 9:31 |
| 08 | 4060.359 | 4604.9 | 9:05 |
| 09 | 4604.9 | 5148.98 | 9:04 |
| 10 | 5148.98 | 5745.076 | 9:56 |
| 11 | 5745.076 | 6346.5 | 10:01 |

- **Use these parts as they are** (the user asked for 10-minute chunks).
- **One part per conversation or subagent.** Each file is up to about 20 MB, which fills the media limit in AGENTS.md.
- **Log the time burned into the top black bar.** It's the film's own time, as a clock and in seconds.
- Parts split between subtitle lines, so no line is cut in half.
- **Shot sheets:** `part_NN_shots_*.jpg` and `part_NN_shots.tsv` in the same folder, made from the film file. They're for the `part N check` stage. All 11 parts are done: 1,471 shots on 87 sheets.
- **Shot lists miss cuts where one "shot" runs very long**, mostly in the dark finale: 4424–4524 s (part 08), 5172–5711 s (part 10), 5884–6100 s and 6197–6326 s (part 11) [measured: long shots; observed on one part 10 sheet: several different shots under one number]. The sheets still show a picture about every 3 s there. Take shot changes in these stretches from the video, not from the `.tsv`, and tell Claude that `cuts.csv` is incomplete there.
- **Cast sheet:** the long-form project's [MEDIA_NOTES.md](../../long/edge-of-tomorrow/MEDIA_NOTES.md) names and describes the characters, scene by scene. Use it for names and looks only, never to fill in a stretch that wasn't watched.
- **Time loops:** the same day repeats with small changes. Log what shows which loop it is (injuries, what Cage already knows, who is alive), and mark it "unclear" when the part doesn't show it.

## 4. Copyright gates

**Skipped by user decision (2026-12-11):** "dont worry abuout all the copy right gates, we are skipping them". This applies to this Short only. The trailer inventory (G0.3) is part of that, so the watch doesn't need one.
