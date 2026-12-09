# Project Brief: The Intouchables (2011), long-form recap

**Status:** Gate 0 passed, working title and thumbnail concept planned (2026-12-08). Source file and aligned English subtitles ready (2026-12-09). Trailer inventory, `WATCH.md` and thumbnail frames done (Gemini, 2026-12-09); facts checked (Claude). Script v1 written (Claude, 2026-12-09): `SCRIPT.md`, Gate 1 log in `SCRIPT_NOTES.md`. Script approved (2026-12-09). Final title chosen (2026-12-09): *Paralyzed Millionaire Hires a Thief Who Only Came to the Interview to Get Rejected* (`PROMO.md`). Next: record the narration, then the edit plan.

## 1. Why this film

- **Proven demand.** Movie Recaps' all-time #1 long-form video: *"Real Story!! Paralyzed French Millionaire Hires a Young Immigrant to Take Care of Him"* (`ZD8J5FBbYIE`, 2021-11-16, 16.2M views as of 2026-12-08) [measured, vidIQ]. Study: `niches/movie-recaps/research/competitor-film-picks/2026-12-08-movierecaps-alltime-top50.md`.
- **Picked by the user** on 2026-12-08, over Voyagers, Breeder (failed G0.1) and Chronicle (Extreme tier).
- **Footage is mostly daylight** (Paris apartment, streets, the seaside, an Alpine paragliding flight) [observed from memory of the film, not yet measured]. Measure keyframe luma once the source is in.
- **French-language film.** That doesn't matter here: long-form recaps are fully narrated and use no film audio.

## 2. Film facts

| Item | Value |
|---|---|
| Title | *The Intouchables* (*Intouchables*), 2011, 113 min (TMDB) |
| Directors | Olivier Nakache, Éric Toledano |
| Production | Quad Productions, Gaumont, TF1 Films Production, Chaocorp, Ten Films |
| Based on | The true story of Philippe Pozzo di Borgo and Abdel Sellou |
| Premise | A rich Parisian, paralyzed from the neck down after a paragliding accident, hires a young man from the projects as his live-in caregiver. The man is just out of prison and only applied so he could get the form signed that keeps his benefits |

## 3. Copyright Gate 0

| Item | Result | Notes |
|---|---|---|
| G0.1 Release window | **PASS** | France 2011-11-02; US (The Weinstein Company) 2012-05-25. About 15 years old |
| G0.2 Studio risk tier | **PASS: Moderate** (confirmed by hand, 2026-12-08) | Worldwide: Gaumont (independent French studio) with TF1. US: The Weinstein Company bought the rights from Gaumont. After TWC's 2018 bankruptcy its library went to Lantern Entertainment, then Spyglass Media Group, and most of it came under Lionsgate in 2021. I couldn't confirm which side holds this exact title, but every possible US holder is Moderate tier. No Disney, Warner, Universal, Sony, Paramount or CODA connection. `discover_movies.py` agrees (`niches/movie-recaps/research/discovery/2026-12-08-lookup-the-intouchables-voyagers-daybreakers.md`) |
| G0.3 Trailer inventory | **PASS** (Gemini, 2026-12-09) | Three trailers logged shot by shot in `MEDIA_NOTES.md` §2: dvdJ--DV0Uo and 34WIbmXkewU (the same English cut) and the French Gaumont trailer 0RqDiYnFxTk. Trailer-heavy scenes are listed in §2.1; never put two trailer shots back to back |

**Watch-out [observed]:** Movie Recaps' 16.2M-view video of this film has been up since 2021, so the rights holders haven't taken it down. That doesn't tell us whether it's being claimed. Our Gate 2 rules (2-second clips, ≥ 3 s skips, ≤ ~70% raw footage) still apply in full.

## 4. Working title and thumbnail (order of work, step 2)

Planned together so the thumbnail shows what the title doesn't say (brand/long-form.md §8). The final title gets picked and scored after the script (step 4).

**Working title (premise twist, 84 characters, 14 words):**
> Thief Shows Up Hoping to Get Rejected But the Paralyzed Millionaire Hires Him Anyway

The promise the video has to keep: a man who wants to fail the interview gets the job, and the rich man picks him *because* he's the only one who doesn't pity him. The hook (first 30–60 s) has to pay that off: the interview scene, the benefits form, and Philippe choosing him.

Backup candidates (all original wording, none reuse the competitor's "immigrant / take care of him" angle):

| Title | Words / chars | Archetype |
|---|---|---|
| Paralyzed Millionaire Hires a Thief Who Only Showed Up to Get His Welfare Form Signed | 15 / 85 | high-concept hook |
| Thief Applies for a Job Hoping to Be Rejected Only to Become a Millionaire's Caregiver | 15 / 86 | premise twist |
| Paralyzed Millionaire Hires a Thief as His Caregiver After Every Other Applicant Pities Him | 14 / 91 | escalating consequence (1 char over 90) |

**Thumbnail concepts** (Tier 1 enhanced film still; frames picked once the source is in):

1. **Aerial spectacle (archetype B), the lead pick.** The tandem paragliding flight over the snowy Alps: two small figures under the canopy, bright sky, a cool white and slate base, with the canopy as the single accent colour (check its real colour on the frame). The title says "paralyzed", and the thumbnail shows him flying: that clash is the hook. No faces needed, and the luma is naturally in range.
2. **Character vs. world (archetype A).** Driss behind the wheelchair in the grand Paris apartment or at the opera, the young man from the projects among the gilded rooms. Grounded expressions only, nobody looking at the camera.
3. **Speed and anomaly (archetype A).** Philippe in the passenger seat of the Maserati at speed. Probably too dark (the car scenes are at night), so it's a fallback only if a bright frame exists.

Anti-redundancy check: the title says *thief / rejected / paralyzed / hired*. Concept 1 shows *flight and freedom*, which the title doesn't say. PASS.

## 5. Source footage

Found by the user on 2026-12-09.

- **File (`s1`):** `D:\Movies\Movies\The Intouchables 2011 1080p 10bit BluRay x265 HEVC Hindi.mkv`
- **Container / size / length:** Matroska, 2,135,986,379 bytes (~1.99 GiB), 6722.0 s (1:52:02), credits included.
- **Video:** HEVC 10-bit (`yuv420p10le`), **1920×1040**, **24 fps** (24/1, not 23.976). The 1040-line frame means the bars are already cropped; `viewport.fit = "cover"` will crop about 20 px from each side. Check on frames that there are no burned-in subtitles or corner watermarks (Gemini contact sheet).
- **Audio:** stream 1 Hindi E-AC3 2.0, stream 2 French AC3 5.1. Neither is used, because the recap is fully narrated.
- **Subtitles:**
  - Stream 3 (`subrip`, "English") is **not real subtitles**: a single release-group tag cue. Stream 4 is English PGS (image-based), used only as a timing reference.
  - **Main transcript: `media/transcript.srt`**, copied unchanged from `D:\Movies\Movies\Intouchables.2011.BluRay.1080p.DTS.x264-CHD.eng.srt` (user, 2026-12-09). 1,503 cues, the same count as the PGS track's display events, and every block lines up with the PGS packet times (median difference 0.001 s, 100% within 0.06 s) [measured]. It's a text version of this release's own English subtitles, so no shift is needed. Use it for all film timestamps.
  - **Backup: `media/transcript_sdh_nodlabs_aligned.srt`**, from `The.Intouchables.2011.720p.BluRay.x264-NODLABS.srt` (1,651 cues, a different English translation, with sound-effect tags). It was made for 23.976 fps, so it was shifted with `t' = t × (23.976/24) − 10.00 s`; after that its lines land on the same times as the main transcript (for example the burn test at 28:17 in both). Use it only to compare wording when a line is unclear.
- **Brightness [measured, 2026-12-09]:** keyframes sampled every 30 s (224 samples, 8-bit grey, `media/luma.txt`). Median luma **62**, **29%** of keyframes under 40. That's brighter than the references in the dark-footage note (Gods of Egypt 45 / 45%, Pitch Black's second half 15 / 84%). This used a quick ffmpeg sample, not `lumamap.py`. Darkest 10-minute stretches: 0–10 min (median 30, the night car chase), 40–50 min (38, the night walk and café), 80–90 min (34), and the last block (10, mostly end credits). The paragliding and seaside scenes sit in brighter blocks.

## 6. Format targets (from brand/long-form.md and the movie-recaps-longform playbook)

- 16:9, 1920×1080, fully narrated, no film audio, no captions.
- Script voice: Movie Recaps' (scripts reference), 2,600–3,700 story words at 210–230 WPM. Competitor runtime for this film: 14:28.
- Gate 1 thesis plus about one commentary beat every 60 s. A possible thesis: *the film works because Driss treats Philippe as a man, not a patient; pity is the real disability in the story.*
- Gate 2: every clip < 2.0 s, same-source forward skips ≥ 3.0 s, ≤ ~70% raw footage (chapter cards and end card count toward the rest), no logos or credits.
