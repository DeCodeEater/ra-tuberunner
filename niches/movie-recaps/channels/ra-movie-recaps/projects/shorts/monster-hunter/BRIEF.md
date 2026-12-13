# Project Brief: Monster Hunter (2020), Short

**Status: new script D written (2026-12-13), waiting for the user's approval ([SCRIPT.md](SCRIPT.md)).** The user found script A flat after its rough cut (136.5 s once the holds came out; [EDIT_PLAN.md](EDIT_PLAN.md)) and asked for a canyon hook, one flashback and two names. Next: approval, then new voice lines, Gemini's shot picks for the hook and backstory, and a rebuild in a copy of the ChatCut project. The film watch is done (`WATCH.md`, all 19 parts watched and checked). The user deleted the first drafts.

## 1. Scope

- **Channel / format:** Ra Movie Recaps, Short (Yandou style), 1:1 1080x1080, 30 fps. Spec: `movie-recaps-shorts` playbook + [brand/short-form.md](../../../brand/short-form.md).
- **Film pick:** user, 2026-12-11 (from the [Yandou shortlist](../../../../../research/2026-12-08-yandou-film-selection/SHORTLIST.md)).
- **Format:** filed as a Short because the film came from the Shorts shortlist.
- **Segment (user's pick, 2026-12-13):** the spider cave, `s1` 1321–1975 s, one continuous stretch. The user turned down a whole-film spine as too jumpy.
- **Script and runtime:** [SCRIPT.md](SCRIPT.md) D, "Left for dead", about 2:36 (written 2026-12-13 at the user's request, replacing A). Its flashback adds footage from 437–1357 s to the cave stretch. Titles in [PROMO.md](PROMO.md) were written for A and need a check against D.
- **Test:** none. Named tests were retired on 2026-12-13 (Shorts copy Yandou); judge this Short against John Carter in the post-mortem. The first frame is a night canyon: open on the flare or muzzle flashes.

## 2. Source

- **`s1`:** `D:\Movies\Movies\[CC].Monster.Hunter.2020.1080p.BluRay.10bit.x265.PSA.mkv`
- **Length:** 6188.2 s. The main film ends at the title card at about 5604 s. The credits follow, with a short mid-credits scene at about 5710–5738 s, then the crawl [measured: blackdetect + spot frames]. The watch covers 0–5745 s.
- **Video:** HEVC 10-bit, 1920x808 (2.38:1, no letterbox bars), 23.976 fps.
- **Audio:** one track, stream 0:1, English AAC 5.1 (`-map 0:a:0`).
- **Subtitles:** `media/transcript.srt`, copied from the sidecar `.srt` next to the film (474 cues). Ignore the "Provided by explosiveskull" cues at 76 s and in the credits. Sync not checked yet: the watcher's `setup` stage does that.

## 3. Watch proxies

`media/watch/part_01.mp4` to `part_19.mp4` (gitignored): 854x480, 15 fps, H.264 crf 31, English audio at 64k stereo, 8–15 MB each (214 MB in all). The picture is 854x360 under a black bar. The bar shows the film time as a clock (left) and in seconds (right, yellow). Log that time. Exact ranges are also in `media/watch/parts.json`.

| Part | Start (s) | End (s) | Length |
|---|---|---|---|
| 01 | 0.0 | 299.424 | 4:59 |
| 02 | 299.424 | 600.683 | 5:01 |
| 03 | 600.683 | 900.358 | 5:00 |
| 04 | 900.358 | 1201.158 | 5:01 |
| 05 | 1201.158 | 1500.874 | 5:00 |
| 06 | 1500.874 | 1800.424 | 5:00 |
| 07 | 1800.424 | 2101.141 | 5:01 |
| 08 | 2101.141 | 2398.688 | 4:58 |
| 09 | 2398.688 | 2698.988 | 5:00 |
| 10 | 2698.988 | 3000.456 | 5:01 |
| 11 | 3000.456 | 3300.172 | 5:00 |
| 12 | 3300.172 | 3602.265 | 5:02 |
| 13 | 3602.265 | 3899.395 | 4:57 |
| 14 | 3899.395 | 4200.571 | 5:01 |
| 15 | 4200.571 | 4495.41 | 4:55 |
| 16 | 4495.41 | 4800.337 | 5:05 |
| 17 | 4800.337 | 5099.428 | 4:59 |
| 18 | 5099.428 | 5400.77 | 5:01 |
| 19 | 5400.77 | 5745.0 | 5:44 (includes credits title cards 5604–5710, mid-credits scene) |

- **Use these parts as they are** (the user asked for 5-minute parts). One watcher per part.
- Every boundary is a shot cut that doesn't split a subtitle line.
- **Shot sheets:** `part_NN_shots_*.jpg` and `part_NN_shots.tsv` in the same folder, made from the 1080p film with `shots.py`. They're for the `part N check` stage. All 19 parts are done: 3,010 shots on 125 sheets.
- **Where the shot lists may miss cuts** [measured]. `shots.py` flagged fast motion or fades at 589–591 s (part 02) and 3859–3861 s (part 13). These "shots" run 20 s or longer: 0–113 s (three, opening logos and titles, part 01), 1355–1380 (05), 1634–1659, 1691–1739 and 1740–1775 (06), 1882–1906 (07), 3579–3602 (12), 3752–3780 (13), 3919–3939 (14), 4314–4341 (15), and 5595–5716 (19, the title card and credits cards). Some may be real long takes. The sheets still show a picture about every 3 s there, so take shot changes in these stretches from the video, not from the `.tsv`.

## 4. Copyright gates

**Skipped by user decision (2026-12-11):** "go ahead, skip all copyright gates". This applies to this Short only, and covers the trailer inventory (G0.3), so the watch doesn't need one. The shortlist rated the film "Extreme" (TOHO among the production companies; Capcom owns the game).
