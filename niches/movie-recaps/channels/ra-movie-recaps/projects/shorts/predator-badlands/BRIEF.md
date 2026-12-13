# Project Brief: Predator: Badlands (2025), Short

**Status: proxies and shot sheets built (2026-12-13).** Next: the main Gemini chat runs the watch with `film-watcher` subagents ([CHANNEL.md](../../../../../../../.agents/rules/ra-movie-recaps-channel.md), "Watching a film in parallel"). The story is in parts 01–20, which makes batches of 4, 4, 4, 4, 4. Parts 21–22 are most likely end credits (section 3). No segment pick or script before `WATCH.md` is finished.

## 1. Scope

- **Channel / format:** Ra Movie Recaps, Short (Yandou style), 1:1 1080x1080, 30 fps. Spec: `movie-recaps-shorts` playbook + [brand/short-form.md](../../../brand/short-form.md).
- **Format:** filed as a Short. Move the folder if it turns out to be long-form.
- **Segment, working title, runtime:** not chosen yet. Claude proposes 2–4 segments from `WATCH.md`, and the user picks.
- **Not done yet:** Gate 0 (release window, studio tier, trailer inventory) and the darkness map.

## 2. Source

- **`s1`:** `D:\Movies\Movies\Predator Badlands 2025 1080p 10bit DS4K MA WEBRip English DD.mkv`
- **Length:** 6444.8 s; the picture ends at 6444.7 s [measured: last video packet 6444.667 s].
- **Video:** HEVC 10-bit, 1920x804 (2.39:1, no letterbox bars in the file), 24 fps [measured: ffprobe].
- **Audio: stream 0:1, English E-AC-3 5.1 (`-map 0:a:0`),** the only audio track.
- **Subtitles in the file:** `0:s:0` English forced, `0:s:1` English full (copied to `media/embedded_en.srt`, 538 lines), `0:s:2` English SDH. The last line ends at 5918.5 s (1:38:38).
- **Subtitles:** `media/transcript.srt` from OpenSubtitles (541 cues; release `Predator.Badlands.2025.1080p.REPACK.Full Subtitles.WEBRip.DDP.5.1.10bit.H.265-iVy`, 24 fps). Not a hash match. Checked against `media/embedded_en.srt`: 408 lines match, and the OpenSubtitles cues sit 0.06 s earlier all through the film (median in each third of the film; spread about ±0.4 s) [measured]. So no drift needs fixing. Whether the file's own track matches the speech wasn't checked by ear; the watcher's `setup` stage confirms that.

## 3. Watch proxies

`media/watch/part_01.mp4` to `part_22.mp4` (gitignored): 854x414, 15 fps, H.264 crf 31, English audio at 64k stereo, 214 MB in all. The picture is 854x358 under a 56 px black bar. The bar shows the film time as a clock (left) and in seconds (right, yellow). Log that time. Exact ranges are also in `media/watch/parts.json`.

| Part | Start (s) | End (s) | Length | Shots | Sheets |
|---|---|---|---|---|---|
| 01 | 0.000 | 280.875 | 4:41 | 29 | 4 |
| 02 | 280.875 | 601.708 | 5:21 | 57 | 4 |
| 03 | 601.708 | 906.417 | 5:05 | 79 | 5 |
| 04 | 906.417 | 1198.833 | 4:52 | 67 | 4 |
| 05 | 1198.833 | 1484.917 | 4:46 | 69 | 4 |
| 06 | 1484.917 | 1768.250 | 4:43 | 70 | 4 |
| 07 | 1768.250 | 2102.292 | 5:34 | 52 | 4 |
| 08 | 2102.292 | 2384.708 | 4:42 | 91 | 4 |
| 09 | 2384.708 | 2721.875 | 5:37 | 10 | 4 |
| 10 | 2721.875 | 3002.417 | 4:41 | 34 | 4 |
| 11 | 3002.417 | 3313.417 | 5:11 | 64 | 4 |
| 12 | 3313.417 | 3599.083 | 4:46 | 92 | 5 |
| 13 | 3599.083 | 3899.667 | 5:01 | 83 | 4 |
| 14 | 3899.667 | 4174.417 | 4:35 | 96 | 4 |
| 15 | 4174.417 | 4500.958 | 5:27 | 24 | 4 |
| 16 | 4500.958 | 4790.458 | 4:50 | 78 | 4 |
| 17 | 4790.458 | 5098.042 | 5:08 | 75 | 5 |
| 18 | 5098.042 | 5400.750 | 5:03 | 74 | 4 |
| 19 | 5400.750 | 5705.292 | 5:05 | 57 | 4 |
| 20 | 5705.292 | 5920.208 | 3:35 | 37 | 3 |
| 21 | 5920.208 | 6180.000 | 4:20 | 1 | 3 |
| 22 | 6180.000 | 6444.700 | 4:25 | 1 | 3 |

- **One watcher per part.** Parts are about 5 minutes.
- **Part edges:** every edge from 01/02 to 20/21 is a detected shot cut outside any subtitle line [measured]. Three edges were moved off the 5-minute marks to reach one (1768.3, 2721.9, 4174.4 s). Part 20 ends on the first cut after the last line of dialogue.
- **Parts 21–22 are most likely end credits** [inferred: no subtitle lines after 5918.5 s, no cuts detected]. Not checked on frames. The 21/22 edge (6180.0 s) is a plain split, not a cut. Don't start watchers for them unless the trailer inventory or the user needs them; the setup watcher should confirm they're credits.
- **Shot sheets:** `part_NN_shots_*.jpg` and `part_NN_shots.tsv` in the same folder, made from the 1080p film with `shots.py`. For the `part N check` stage.
- **The shot lists miss cuts in places** [measured]. "Shots" of 20 s or longer, where a real cut may be missing: part 01: 2–50, 50–76, 76–97, 184–260; 02: 281–335, 348–371, 509–536; 03: 805–880, 880–906; 04: 906–957; 06: 1485–1510; 07: 1812–1842, 1847–1913; 09: 2385–2419, 2441–2505, **2526–2722**; 10: 2746–2779, 2896–2920; 15: **4174–4271**, 4364–4453, 4469–4490; 17: 4790–4820, 4916–4936; 18: 5359–5401; 19: 5417–5437, 5621–5642. Parts 09 (10 shots) and 15 (24 shots) look most under-counted, probably dark stretches. The sheets still show a picture about every 3 s there, so take shot changes from the video, not from the `.tsv`, and log missed cuts in `part_NN_extra_cuts.tsv` ([film-watcher.md](../../../../../../../.agents/agents/film-watcher.md), "Missed cuts").
- **Re-check of parts 09 and 15 (Claude, 2026-12-13)** [measured, then checked on before/after frames]. `shots.py --recheck` on every "shot" of 8 s or longer: 66 candidates in part 09 and 27 in part 15. Nearly all were real: 64 and 25 are in `part_09_extra_cuts.tsv` and `part_15_extra_cuts.tsv` (`source` = `recheck`). Left out as unclear: 2680.2 and 2686.4 s (dark fight, flash or motion), and 4250.7 and 4453.9 s (same close-up of an arm; a white-out). So those two parts aren't long takes. ffmpeg's detector simply missed the cuts: 2441–2665 s is a campfire talk in shot/reverse-shot, and 2666–2722 s, 4174–4290 s and 4364–4453 s are dark scenes. Part 09 has about 74 shots, not 10, and part 15 about 49, not 24. The test misses some fast cuts, so log any you still see with `source` = `watch`.
- **Re-check of parts 01, 02, 03 and 07 (Claude, 2026-12-13)**, the same way: 32 candidates, 28 real cuts kept in `part_01/02/03/07_extra_cuts.tsv` (8, 5, 2, 13). Left out: 190.9 s (blade light sweep in one shot), 761.5 s (gauntlet light switching on), 857.9 s (sparks, same framing) and 1799.8 s (near-black, no clear change). Part 07's 1812–1913 s is a night talk in shot/reverse-shot, not a long take. The long "shots" in parts 01–03 are mostly real long takes; the dark fight in part 01 (174–276 s) had 8 missed cuts. Parts 04–06, 08, 10–14 and 16–20 weren't re-checked.
