# Project Brief: Gods of Egypt (2016), Short

**Status: CUT FIXED after Gemini's review, Gate 4 PASS (`out/final.mp4`, 140.0 s, 103 clips; [EDIT_PLAN.md](EDIT_PLAN.md) Revision 1); re-check with Gemini ([GEMINI_CUT_REVIEW_2.md](GEMINI_CUT_REVIEW_2.md)).** Music: take A1 ([BGM_NOTES.md](BGM_NOTES.md)). VO: [VO_NOTES.md](VO_NOTES.md). Script and Gate 1 in [SCRIPT_NOTES.md](SCRIPT_NOTES.md). Gate 0 complete; trailer inventory in [MEDIA_NOTES.md](MEDIA_NOTES.md).

## 1. Scope

- **Channel / format:** Ra Movie Recaps, Short (Yandou style). Spec: `movie-recaps-shorts` playbook + [brand/short-form.md](../../../brand/short-form.md).
- **Canvas:** 1:1 square 1080x1080, 30 fps.
- **Target runtime:** ~140 s (playbook default) unless the chosen segment needs less.
- **Segment (user pick, 2026-12-06):** the coronation coup, source 627–1093 s (10:27 → 18:13). Set crashes Horus's coronation, kills Osiris, beats Horus, tears out his eyes and spares him. Other candidates offered: Bek robs Set's vault (18:13–36:58), Set assembles the god parts (90:35–95:37), the Sphinx riddle (78:18–82:47).
- **Working title / description:** written after the script (playbook workflow step 3).

## 2. Source

- **`s1`:** `D:\Movies\Movies\Gods.of.Egypt.2016.1080p.10bit.BluRay.8CH.x265.HEVC-PSA.mkv`
- **Duration:** 7622.7 s (2h 07m 03s).
- **Video:** HEVC 10-bit, 1920x800 (~2.40:1, no letterbox bars in the stream), 23.976 fps. Square crops are 800x800 taken from the frame and scaled up to 1080.
- **Audio:** one AAC track, 8 channels (7.1), language untagged.
- **Subtitles (user-supplied):** [Gods.of.Egypt.2016.720p.BluRay.x264-DRONES-HI.srt](Gods.of.Egypt.2016.720p.BluRay.x264-DRONES-HI.srt), an SDH track from a 720p release. Its cue start times match the mkv's embedded English track (first cue 00:00:55,960 in both), so it lines up with `s1` without any shift.

## 3. Copyright Gate 0

| Item | Result | Notes |
|---|---|---|
| G0.1 Release window | PASS | US theatrical release 2016-02-26 (TMDB primary date 2016-02-25). Over 10 years old. |
| G0.2 Studio risk tier | PASS, **Moderate** | Summit Entertainment (Lionsgate), with Thunder Road, Pyramania, Mystery Clock Cinema. `discover_movies.py lookup` tiered it MODERATE. Confirmed by hand: Summit is a Lionsgate label, which the rulebook lists as Moderate / selective. |
| G0.3 Trailer inventory | PASS (Gemini, 2026-12-06) | Trailers A (cMVxECWC-vk) and B (tuVg_6UaQsU) matched frame by frame against the mkv. 28 trailer shots fall inside 627–1093 s, in 8 hot zones; two coup lines play in Trailer A ("Bow before me or die.", "It's my turn now."). Full list in [MEDIA_NOTES.md](MEDIA_NOTES.md) §1–3; how it feeds the script and edit is in SCRIPT_NOTES.md G1.7. Research files: `niches/movie-recaps/research/2026-12-06-goe-trailers/`. |

Lookup report: `niches/movie-recaps/research/discovery/2026-12-06-lookup-gods-of-egypt.md` (gitignored).
