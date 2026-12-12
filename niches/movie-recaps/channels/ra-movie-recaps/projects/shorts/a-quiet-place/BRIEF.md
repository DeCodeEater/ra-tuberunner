# Project Brief: A Quiet Place (2018), Short

**Status: ready for the film watch (2026-12-12).** All 17 proxies and shot sheets are built. Next: the main Gemini chat runs the watch with `film-watcher` subagents ([CHANNEL.md](../../../../../../../.agents/rules/ra-movie-recaps-channel.md), "Watching a film in parallel"), in batches of 4 (17 parts: 4, 4, 4, 4, 1), and `WATCH.md` is written. No segment pick or script before that is finished. Gate 0 is still open (section 4).

## 1. Scope

- **Channel / format:** Ra Movie Recaps, Short (Yandou style), 1:1 1080x1080, 30 fps. Spec: `movie-recaps-shorts` playbook + [brand/short-form.md](../../../brand/short-form.md).
- **Film pick:** user, 2026-12-11. It's on the [Yandou shortlist](../../../../../research/2026-12-08-yandou-film-selection/SHORTLIST.md).
- **Format:** filed as a Short because the film is on the Shorts shortlist. Move the folder if it turns out to be long-form.
- **Segment, working title, runtime:** not chosen yet. Claude proposes 2–4 segments from `WATCH.md`, and the user picks.

## 2. Source

- **`s1`:** `D:\Movies\Movies\A.Quiet.Place.2018.1080p.WEBRip.6CH.H264-Incursi0.mkv`
- **Length:** 5414.9 s. The film ends in a black at about 5025 s, then the credits run [measured: blackdetect]. The watch covers 0–5130 s.
- **Video:** HEVC 10-bit despite the file name, 1920x1080 with thin letterbox bars, 59.94 fps [measured: packet times].
- **Audio:** stream 0:1, English AC3 5.1 (`-map 0:a:0`). The file's own subtitles are PGS pictures (unused).
- **Subtitles:** `media/transcript.srt` from OpenSubtitles (138 cues; release `A.Quiet.Place.2018.720p.KORSUB.HDRip`, 23.976 fps). **Not a hash match**, so sync is unchecked: the watcher's `setup` stage does that. The film has little spoken dialogue; much of it is sign language, which may or may not be in the cues.

## 3. Watch proxies

`media/watch/part_01.mp4` to `part_17.mp4` (gitignored): 854x536, 15 fps, H.264 crf 31, English audio at 64k stereo, 140 MB in all. The picture is the full 854x480 under a 56 px black bar. The bar shows the film time as a clock (left) and in seconds (right, yellow). Log that time. Exact ranges are also in `media/watch/parts.json`.

| Part | Start (s) | End (s) | Length |
|---|---|---|---|
| 01 | 0.0 | 307.874 | 5:08 |
| 02 | 307.874 | 599.499 | 4:52 |
| 03 | 599.499 | 900.967 | 5:01 |
| 04 | 900.967 | 1193.642 | 4:53 |
| 05 | 1193.642 | 1493.308 | 5:00 |
| 06 | 1493.308 | 1798.497 | 5:05 |
| 07 | 1798.497 | 2107.889 | 5:09 |
| 08 | 2107.889 | 2399.881 | 4:52 |
| 09 | 2399.881 | 2699.931 | 5:00 |
| 10 | 2699.931 | 3012.626 | 5:13 |
| 11 | 3012.626 | 3297.494 | 4:45 |
| 12 | 3297.494 | 3602.716 | 5:05 |
| 13 | 3602.716 | 3927.991 | 5:25 |
| 14 | 3927.991 | 4198.344 | 4:30 |
| 15 | 4198.344 | 4510.99 | 5:13 |
| 16 | 4510.99 | 4800.412 | 4:49 |
| 17 | 4800.412 | 5130.0 | 5:30 (film ends ~5025, then credits) |

- **Use these parts as they are** (the user asked for 5-minute parts). One watcher per part.
- Every boundary is a detected shot cut. All but two (3602.716 and 3927.991) also fall outside subtitle lines; those two may split a line, so check the line on both sides.
- **Shot sheets:** `part_NN_shots_*.jpg` and `part_NN_shots.tsv` in the same folder, made from the 1080p film with `shots.py`. They're for the `part N check` stage. All 17 parts are done: 598 shots on 68 sheets.
- **The shot lists miss many cuts here** [measured]. This film is dark and quiet, and its cuts score low for ffmpeg's cut detector, so 598 shots is far too few for 85 minutes (Monster Hunter gave 3,010). `shots.py` also flagged fast motion or fades at 596–598 s (part 02) and 3271–3273 s (part 11). "Shots" of 20 s or longer, where real cuts are most likely missing: part 01: 0–47, 91–112, 150–184, 205–230; 03: 625–645, 662–693, 693–716, 878–900; 04: 911–935, 1041–1073, 1166–1193; 05: 1193–1219, 1219–1241, 1290–1312, 1431–1464; 06: 1493–1516, 1567–1608, 1608–1639, 1693–1722, 1722–1754; 07: 1975–2024, 2049–2071; 08: 2201–2222, 2268–2302, 2333–2356; 09: 2496–2517, 2657–2699; 10: 2801–2835, 2841–2941, 2956–3012; 11: 3038–3059, 3128–3156, 3183–3250; 12: 3297–3363, 3363–3386, 3389–3414, 3419–3443, 3515–3546, 3560–3586; 13: 3627–3666, 3672–3755, 3781–3802, 3802–3861, 3861–3927; 14: 3930–3973, 4014–4047, 4123–4194; 15: 4264–4297, 4299–4364, 4364–4400, 4409–4443, 4471–4507; 16: 4517–4567, 4567–4591; 17: 5025–5130 (credits). The sheets still show a picture about every 3 s there, so take shot changes from the video, not from the `.tsv`.

## 4. Copyright gates

**Gate 0 is open.**

- **G0.1 Release window:** theatrical release April 2018 [observed, not looked up here]. Well past the window.
- **G0.2 Studio risk tier: High.** Paramount distributes it. The rulebook allows High-tier films only as older catalog with the strictest settings, and the shortlist marked it "High, recent". The film is about 8½ years old; the rulebook sets no age. **The user decides whether to go ahead.**
- **G0.3 Trailer inventory:** not done. The watch should note trailer shots in `WATCH.md`.
