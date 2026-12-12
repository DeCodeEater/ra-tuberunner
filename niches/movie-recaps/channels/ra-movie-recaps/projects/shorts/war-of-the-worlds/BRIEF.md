# Project Brief: War of the Worlds (2005), Short

**Status: ready for the film watch (2026-12-12).** All 24 proxies and shot sheets are built. Next: the main Gemini chat runs the watch with `film-watcher` subagents ([CHANNEL.md](../../../../../../../.agents/rules/ra-movie-recaps-channel.md), "Watching a film in parallel"). The story is in parts 01–22, which makes batches of 4, 4, 4, 4, 4, 2. Parts 23–24 are end credits (section 3). No segment pick or script before `WATCH.md` is finished.

## 1. Scope

- **Channel / format:** Ra Movie Recaps, Short (Yandou style), 1:1 1080x1080, 30 fps. Spec: `movie-recaps-shorts` playbook + [brand/short-form.md](../../../brand/short-form.md).
- **Film pick:** user, 2026-12-12.
- **Format:** filed as a Short. Move the folder if it turns out to be long-form.
- **Segment, working title, runtime:** not chosen yet. Claude proposes 2–4 segments from `WATCH.md`, and the user picks. Mind the darkness map (section 5).

## 2. Source

- **`s1`:** `D:\Movies\Movies\War of the Worlds (2005) REMASTERED 1080p BluRay x265 10bit .mkv`
- **Length:** the file says 7057.1 s, but **the picture ends at 6991.8 s**; the last 65 s are sound only [measured: packet times]. The last line of dialogue (the closing narration) ends at 6578.9 s, then the end credits run to 6991.8 s [measured: subtitles; observed: frames]. The story runs 0–about 6585 s (1:49:45).
- **Video:** HEVC 10-bit, 1920x1080 with no letterbox bars, 23.976 fps [measured: ffprobe, cropdetect].
- **Audio: stream 0:2, English AAC 5.1 (`-map 0:a:1`).** The default track, 0:1, is a **Telugu dub**: never use the default.
- **Subtitles:** `media/transcript.srt` from OpenSubtitles (1,113 cues; release `War.of.the.Worlds.2005.mHD.Bluray.DD5.1.x264-EPiK`, 23.976 fps). Not a hash match. Checked against the file's own English subtitle track (copied to `media/embedded_en.srt`): 840 lines match, and the OpenSubtitles cues sit 0.21–0.22 s later all through the film [measured]. So the two tracks agree, and no drift needs fixing. Whether the file's own track matches the speech wasn't checked by ear; the watcher's `setup` stage confirms that.

## 3. Watch proxies

`media/watch/part_01.mp4` to `part_24.mp4` (gitignored): 854x536, 15 fps, H.264 crf 31, English audio (0:2) at 64k stereo, 367 MB in all. The picture is the full 854x480 under a 56 px black bar. The bar shows the film time as a clock (left) and in seconds (right, yellow). Log that time. Exact ranges are also in `media/watch/parts.json`.

| Part | Start (s) | End (s) | Length | Shots | Sheets |
|---|---|---|---|---|---|
| 01 | 0.000 | 315.691 | 5:15 | 24 | 4 |
| 02 | 315.691 | 601.060 | 4:45 | 56 | 4 |
| 03 | 601.060 | 903.570 | 5:02 | 47 | 4 |
| 04 | 903.570 | 1215.757 | 5:12 | 90 | 6 |
| 05 | 1215.757 | 1502.419 | 4:46 | 48 | 4 |
| 06 | 1502.419 | 1801.008 | 4:58 | 31 | 4 |
| 07 | 1801.008 | 2098.514 | 4:57 | 32 | 4 |
| 08 | 2098.514 | 2399.523 | 5:01 | 81 | 5 |
| 09 | 2399.523 | 2694.234 | 4:54 | 63 | 5 |
| 10 | 2694.234 | 3015.513 | 5:21 | 61 | 4 |
| 11 | 3015.513 | 3317.148 | 5:01 | 67 | 4 |
| 12 | 3317.148 | 3600.348 | 4:43 | 63 | 4 |
| 13 | 3600.348 | 3884.215 | 4:43 | 67 | 4 |
| 14 | 3884.215 | 4202.658 | 5:18 | 130 | 6 |
| 15 | 4202.658 | 4488.985 | 4:46 | 57 | 4 |
| 16 | 4488.985 | 4799.295 | 5:10 | 74 | 5 |
| 17 | 4799.295 | 5105.685 | 5:06 | 45 | 4 |
| 18 | 5105.685 | 5400.855 | 4:55 | 27 | 4 |
| 19 | 5400.855 | 5700.154 | 4:59 | 48 | 4 |
| 20 | 5700.154 | 5988.984 | 4:48 | 54 | 4 |
| 21 | 5988.984 | 6301.213 | 5:12 | 58 | 4 |
| 22 | 6301.213 | 6600.000 | 4:58 | 40 | 4 |
| 23 | 6600.000 | 6880.083 | 4:40 | 1 | 4 |
| 24 | 6880.083 | 6991.800 | 1:51 | 1 | 2 |

- **Use these parts as they are** (5-minute parts, user request). One watcher per part.
- **Parts 23–24 are end credits only** [observed: frames at 6590–6660 s show the credits over a star field; no subtitle lines after 6578.9 s]. Part 22 holds the end of the story and the start of the credits. Don't start watchers for 23–24 unless the trailer inventory or the user needs them.
- **Part edges:** every edge from 01/02 to 21/22 is a detected shot cut outside any subtitle line [measured]. The 22/23 edge (6600.0 s) is not a cut, but it falls inside the credits, with no dialogue near it [checked].
- **Shot sheets:** `part_NN_shots_*.jpg` and `part_NN_shots.tsv` in the same folder, made from the 1080p film with `shots.py`. They're for the `part N check` stage. 1,265 shots on 101 sheets. `part_24_shots_02.jpg` was made by hand, because `shots.py` crashed trying to grab frames from the sound-only tail; part 24's end is set to 6991.8 s to match.
- **The shot lists miss cuts in places** [measured]. ffmpeg's cut detector scores low in dark scenes and fades, and the film's long takes add to it. "Shots" of 20 s or longer, where a real cut may be missing: part 01: 0–28, 28–99, 113–191; 04: 1016–1046, 1046–1067, 1078–1113; 05: 1401–1430; 06: 1633–1673, 1710–1732; 07: 1811–1841, 1923–1996, 1997–2073; 08: 2141–2176, 2250–2270, 2270–2306, 2306–2327; 09: 2441–2477, 2477–2505, 2505–2560, 2576–2604; 10: 2798–2845; 11: 3047–3070, 3280–3317; 12: 3444–3475, 3493–3514; 13: 3607–3627; 14: 3884–3919, 3926–3949; 15: 4370–4405; 16: 4496–4527, 4533–4553, 4557–4626, 4626–4654, 4669–4693; 17: 4890–4911, 4911–4950; 18: 5117–5146, 5146–5168, 5199–5230, 5323–5344, 5344–5366; 19: 5517–5542, 5646–5670; 20: 5703–5724, 5922–5947; 21: 6118–6141, 6141–6178, 6178–6201; 22: 6381–6407, 6519–6600. The sheets still show a picture about every 3 s there, so take shot changes from the video, not from the `.tsv`.
- **Re-check of those stretches (Claude, 2026-12-12)** [measured, then checked on before/after frames]. Every "shot" of 8 s or longer in parts 01–22 was scanned again with a test that ignores lighting (now `shots.py --recheck`): each frame shrunk to 64x36 grey, brightness and contrast evened out, and compared with the frame before. 13 candidates came back. 7 were real cuts and are in `part_14/17/18/19_extra_cuts.tsv` (`source` = `recheck`, frame-exact to about 1 frame). The other 6 were the logo animation, white-outs and lights switching on or off. So most of these long "shots" are real long takes. **The test isn't complete:** on a stretch with known cuts (4020–4060 s) it found only 6 of 15, so it misses some fast cuts. Log any cut you still see in `part_NN_extra_cuts.tsv` with `source` = `watch` ([film-watcher.md](../../../../../../../.agents/agents/film-watcher.md), "Missed cuts").

## 4. Copyright gates

**Skipped for this project (user decision, 2026-12-12).** No Gate 0 (release window, studio tier, trailer inventory) and no gate checks are run unless the user asks for them.

## 5. Darkness check

[measured] Mean luma per keyframe (0–255, black is about 16), with the share of keyframes under 40 ("dark"). Keyframes only: 1,197 of them, a median 3.1 s apart. "Full" is the whole 16:9 frame scaled to 192x108 gray; "square" is the centred 1080x1080 crop a Short shows, scaled to 108x108. Same method as [The Thing's](../the-thing/BRIEF.md) section 5.

| Range | Median luma (full) | Dark (full) | Median luma (square) | Dark (square) |
|---|---|---|---|---|
| **Whole film** | **46** | **43%** | 46 | 44% |
| The Thing, whole film | 42 | 44% | 44 | 40% |
| Gods of Egypt, whole film | 45 | 45% | | |
| Pitch Black, whole film | 26 | 63% | | |
| Pitch Black, second half | 15 | 84% | | |

Overall, War of the Worlds is as bright as The Thing and Gods of Egypt. But the darkness sits in one long block rather than being spread out:

| Part | Film time | Median (full) | Dark (full) | Median (square) | Dark (square) |
|---|---|---|---|---|---|
| 01 | 0:00–5:16 | 59 | 36% | 56 | 36% |
| 02 | 5:16–10:01 | 65 | 12% | 63 | 18% |
| 03 | 10:01–15:04 | 65 | 8% | 63 | 17% |
| 04 | 15:04–20:16 | 52 | 26% | 52 | 31% |
| 05 | 20:16–25:02 | 66 | 8% | 64 | 10% |
| 06 | 25:02–30:01 | 79 | 16% | 78 | 16% |
| 07 | 30:01–34:59 | 76 | 8% | 71 | 15% |
| 08 | 34:59–40:00 | 47 | 46% | 50 | 44% |
| 09 | 40:00–44:54 | 53 | 40% | 53 | 42% |
| 10 | 44:54–50:16 | 75 | 10% | 72 | 13% |
| 11 | 50:16–55:17 | 32 | 64% | 36 | 57% |
| 12 | 55:17–60:00 | 43 | 40% | 41 | 50% |
| 13 | 60:00–64:44 | 49 | 28% | 52 | 30% |
| 14 | 64:44–70:03 | 39 | 52% | 39 | 50% |
| **15** | **70:03–74:49** | **20** | **82%** | 19 | 80% |
| **16** | **74:49–79:59** | **19** | **79%** | 18 | 75% |
| **17** | **79:59–85:06** | **20** | **89%** | 21 | 87% |
| **18** | **85:06–90:01** | **16** | **88%** | 17 | 85% |
| **19** | **90:01–95:00** | **22** | **86%** | 23 | 84% |
| 20 | 95:00–99:49 | 33 | 61% | 32 | 59% |
| 21 | 99:49–105:01 | 65 | 33% | 57 | 35% |
| 22 | 105:01–110:00 | 68 | 12% | 66 | 17% |
| 23–24 (credits) | 110:00–116:32 | 13 | 97% | 21 | 97% |

- **Bright:** 0:00–35:00 (parts 01–07) and 44:54–50:16 (part 10) are the brightest stretches, median 52–79 with mostly under 30% dark.
- **Mixed:** 35:00–70:00 (parts 08–14), median 32–53, 28–64% dark. Minutes 37–41 and 50–54 are the dim spots inside it.
- **Too dark: 70:00–96:00 (parts 15–19), median 16–22 and 79–89% dark, as dark as Pitch Black's second half.** By the per-minute medians, minutes 71–96 sit at 12–37, almost all under 30. Brightness comes back from about 96:00 and is high again from 101:00 to the end of the story.
- **For the segment pick:** avoid 70:00–96:00. Parts 01–07, 10 and 21–22 are the safest picture.
