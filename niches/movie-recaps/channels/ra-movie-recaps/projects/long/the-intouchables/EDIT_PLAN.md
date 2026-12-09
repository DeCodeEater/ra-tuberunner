# Edit Plan: The Intouchables (2011), long-form cut v2.1 and the Movie Recaps-style cut

**Two cuts (BRIEF §7):** this video follows Movie Recaps' current editing style 100%. That cut is in §5. Cut v2.1 (§1–§4) is built to our own rules and is the control for the Content ID test.

**Built by:** Claude, 2026-12-09, from [build_timeline.py](build_timeline.py) (cut list) and [build_bed.py](build_bed.py) (music bed). **Status:** cut v2.1 placed in ChatCut (2026-12-09), built only from Gemini's shot picks ([media/shot_picks.tsv](media/shot_picks.tsv), brief [GEMINI_SHOT_MATCH.md](GEMINI_SHOT_MATCH.md)). v2.1 = v2 with **no narration over the chapter cards** (user, 2026-12-09): each card plays alone for 2.5 s and its chapter's first line starts on the card's last frame, so the video is 7.5 s longer. Awaiting Gemini's re-watch of the rows listed in §2a, the name tags, and the user's G2.4 decision.

**Why v2:** the user watched cut v1 and found many clips that didn't match the narration. v1 chose shots by their position inside each line's film range (median 34 s wide), blind to what they showed. v2 takes candidates only from moments Gemini watched and matched to each line (CHANNEL.md long-form step 5).

## 1. Where the cut lives

- **ChatCut project:** "Paralyzed French Millionaire Hires a Thief to Take Care of Him", projectId `6b2ebf29-3de5-4eb0-88b4-5c71dd262586`, timeline `c335d0c8-4a58-4d6b-8473-b6bcda132037` ("Timeline"). 1920x1080, 30 fps, 23,387 frames = **779.57 s (12:59.6)**.
- **Tracks:**

| Track | Contents |
|---|---|
| V1 | 493 film clips, **picture only** (no film audio anywhere); end card `end_card.png` 769.57–779.57 s. The film is 1920x1040, so it sits with 20 px ink bars top and bottom. |
| V2 | Watermark `watermark.png` (18% opacity baked in), 75.0 s → end-card start, 0.5 s fade-in. Hidden during the hook. |
| A1 "Narration" | 132 VO segments + CTA (`media/vo/*.wav`), +3.8 dB. **Ducking anchor.** |
| A2 "Music bed" | `media/bgm/bed_loop_780s.wav`, one clip 0–779.57 s, −12.9 dB (build_bed.py now writes a new file per length, so the old `bed_loop.wav` the editor linked was never overwritten). **Follower**, ducks 3 dB under A1 (attack 150 ms, release 400 ms). |

- **Chapter cards (no narration over them, user 2026-12-09):** II "No Pity" 126.83–129.33 s · III "The Letters" 387.00–389.50 s · IV "End of the Road" 539.80–542.30 s. The user's cards sit on **V3** with their stings linked on A3 ("Chapter SFX", −12 dB); Claude moved III and IV (stings followed) to the new slots. Before each card: the last line ends ~0.87 s earlier (the brand's big-moment pause); after it: the next line starts on the card's last frame. V1 is empty under the cards.
- **No title card and no film name anywhere** in the video (user, 2026-12-09).
- **Placement check (cut v2.1, 2026-12-09):** the 488 v2 clips were deleted and v2.1 placed; narration, cards III–IV, end card, watermark and bed were moved or lengthened. The timeline file was read back and compared with the cut list: all 493 clips match on start frame, duration and source-in; 0 film-audio items; the 133 narration clips start on their planned frames; 0 narration clips overlap a chapter card; each sting starts with its card. Source-ins are snapped to the film's exact 24 fps frames (+2 ms), so no clip opens a frame early.

## 2. Gate 2: copyright cut safety (build_timeline.py report, 2026-12-09)

| Check | Result |
|---|---|
| Longest clip (2.0 s ceiling) | **1.97 s** (59 frames); min 1.00 s, median 1.53 s |
| Forward skips in the same source (≥ 3.0 s) | pass; smallest after frame snapping **3.06 s** |
| Duplicate footage / same-shot rewinds within 3 clips | 0 / 0 |
| G2.3: longest run of rising clips (≤ 6) | 6 |
| G2.6: two trailer shots back to back | 0; trailer-matched footage 30.5 s in 20 clips |
| G2.7: forbidden ranges 0–26, 315–462, 6455+ s | 0 clips inside |
| **G2.4: raw footage ≤ ~70% of runtime** | **97.8% (762.1 s). FAIL against target.** The film is Moderate tier, so shipping this needs the user's written acceptance, or a reduction (more chapter-card time, stills, or cuts to narration-only black). |
| Picture gaps | only the three chapter-card slots |
| Fails / warnings | **0 / 0** |

**Pacing:** hook 46.4 cuts/min (target 40–48), body 37.6 (target 35–39). Narration pauses: median 0.50 s, max 0.86 s, plus the three silent 2.5 s chapter cards.

### 2a. Shot matching (cut v2.1)

- **Source of every clip:** Gemini's 778 picks (711 `match`, 67 `close`, 3 `none`). An independent check confirmed all 493 clips lie inside a pick for their row. **470 clips `match`, 23 `close`.** (v2.1 gave each chapter's first line 2.5 s more footage, which re-ran the search from card II on: 441 clips are v2's, shifted; 52 are new.) No range widening: a row that can't fill legally stops the build.
- **Hand fixes in build_timeline.py** (Gemini's file left as delivered):
  - n40 had no picks: n39's last two (Driss meeting Philippe's eye, then "I didn't do it", subtitle 2920.5 s) moved to n40, plus shot #619 (2922.4–2925.2 s, Philippe at the café, "What kind of egg is that?") because both n39 picks share one shot.
  - n41 had none: it uses the unused café picks of n35–n40 (same scene), all `close`.
  - l10 had none: l09's three envelope shots (photo into the envelope, sealing it, putting the other photo away) moved to l10, which they fit better.
- **Rows with `close` clips (Gemini re-watches these first):** n40, n41, l09, l11, l12, l24, e09, e10, e11, e12, e14, e16, f10.
- **Order inside a line:** the copyright rules (3 s forward skips, runs of at most 6 rising clips) sometimes force a line's shots out of film order, e.g. n40 shows Philippe listening before Driss's denial. Gemini flags any that read wrong.

**Darkness:** 37 clips have shot-mean luma under 40 (dark rows allowed down to 18).

## 3. Gate 3: audio

- **Narration:** Fish TTS, 132 segments + CTA, 692.3 s of speech at 233 wpm; Gemini's 13 fixes are in (see [VO_NOTES.md](VO_NOTES.md)).
- **Music:** "Warm Horizon (D Major Loop)", Google Flow / Lyria take from prompt B ([BGM_PROMPT.md](BGM_PROMPT.md)). **Brand exception:** prompt B is a warm major-key pad, and the take has a soft 60 BPM kick and shaker from ~0:20. The brand bed is non-percussive. Open question for the user: keep or regenerate.
- **Bed processing ([build_bed.py](build_bed.py)):** uses 1.0–176.0 s of the take; −4 dB two-octave cut centred on 1.5 kHz (~750–3000 Hz, out of the voice band); dynaudnorm levels the swells (LRA 7.3 → 5.0 LU); 5 copies joined with 4 s equal-power crossfades; 0.5 s fade-in, 4 s fade-out; normalised to −23 LUFS.
- **Measured mix (ChatCut export engine, 0–120 s):** **−14.0 LUFS, peak −2.5 dBFS.** Narration RMS −16.2 dBFS, bed −38.3, so the bed sits ~22 dB under the voice (brand: 20–24).

## 4. Open items

1. **User:** G2.4 written acceptance for 97.8% raw footage, or a direction to cut it down.
2. **Chapter cards and SFX:** made by the user (V3 cards, A3 stings at −12 dB); brand §4.4 and §7 record the stings and the no-narration rule.
3. **User:** keep or regenerate the music (soft pulse vs the non-percussive brand bed).
4. **Gemini:** re-watch cut v2.1, `close` rows first (§2a; list in [GEMINI_SHOT_MATCH.md](GEMINI_SHOT_MATCH.md) round 2). Fixes come back as edits to the picks file or `PINS`, then a re-run of the gate and a re-placement.
5. **Name tags** (Remotion, ProRes 4444) beside the faces Gemini marked in the picks file (`face` column).
6. **Before public:** the full-length export must clear YouTube's Checks as a Private upload.
7. **Movie Recaps-style cut:** its own open items are in §5.

## 5. Movie Recaps-style cut (Content ID test, 2026-12-09)

**Same as v2.1:** the script, narration, music bed, chapter cards and stings, watermark and end card. **Different:** only the film clips on V1, which follow Movie Recaps' style ([visual-editing.md](../../../../../../../.agents/skills/movie-recaps-longform/references/visual-editing.md), brand `long-form.md` §5).

- **Builder:** [build_timeline_mr.py](build_timeline_mr.py) (uses the helpers in build_timeline.py; `--write` writes [timeline_mr.json](timeline_mr.json), `media/cutlist_mr.json` and `media/cut_rows_mr.tsv`). Like v2.1, it takes clips only from Gemini's shot picks. The camera-setup labels it uses to change angle at each cut are in [GEMINI_ANGLES.md](GEMINI_ANGLES.md); Gemini started them and Claude finished them when Gemini's quota ran out.
- **ChatCut:** same project, timeline `b8c35ce8-1cf1-4d43-8753-127406b5f556` ("Cut MR style (Content ID test)"). It is a duplicate of v2.1's "Timeline" with V1 replaced.
- **Placement check:** the timeline file was read back:
  - all 490 V1 clips match the cut list on start frame, duration and source-in;
  - picture only, with 0 film-audio items;
  - 108 cross dissolves sit on the planned cuts;
  - every other track is identical to v2.1, over the same 0–779.57 s span and the same card slots.

| Measure | This cut | Movie Recaps |
|---|---|---|
| Clip length | median 1.47 s (P25–P75 1.13–1.90 s, max 3.20 s) | median 1.52 s |
| Under 1 s / 2 s / 3 s | 12% / 76% / 99% | 13% / 76% / 94% |
| Cuts per minute | hook 47.2, body 37.2 | — |
| Cut changes camera setup or scene | 97.8% (11 same-setup cuts, one run of 3) | ~94% |
| Cross dissolves | 108 = 22.1% of cuts (51 × 5 f, 33 × 4 f, 24 × 3 f), 107 mid-sentence; the rest are hard cuts | ~22%, 3–5 f, 89% mid-sentence |
| Steps back in film time | 52 (11%), 38 inside one scene, longest 87.1 s | ~30%, mostly under 15 s |

The cut steps back in film time less often than Movie Recaps does. The builder keeps film order unless a line's picks need otherwise.

**Copyright record (measured, not enforced on this video, BRIEF §7).** Source: `check.py`'s timeline checks, run on timeline_mr.json with the film's shot cuts.

| Check | Result |
|---|---|
| Longest clip | 3.20 s |
| Clips ≥ 2.0 s | 118 |
| Same-source runs ≥ 2.0 s | 39 |
| Forward skips < 3.0 s | 121 |
| Longest run of rising clips | 34 |
| Raw footage share | 97.8% (762.1 s), same as v2.1 |
| Duplicate source clips | 0 |
| Same-shot rewinds | 0 |

The rest of `check.py` (decode, geometry, sync, loudness) needs the exported file.

**Builder notes (Gemini checks these rows first):**

- **Previous line re-cut so the next one opens in film order:** h11 (for h12), l11 (for l12), f09 (for f10).
- **n30** opens with a step back in film time (2783.7 → 2696.6 s), because the script tells the café scene out of film order.
- **Borrowed picks from earlier rows in the same scene:** h07, n41.
- **n44:** 3 clips in a row from one camera setup; the picks offer no other angle.
- **Rows with `close` clips:**
  - h07 (1 of 5), n06 (1 of 4), n08 (1 of 3), n41 (4 of 4);
  - l11 (1 of 5), e16 (2 of 4), e17 (1 of 3);
  - f10 (4 of 4: the epilogue, cutting between the winter montage and the seaside).

**Review fixes (2026-12-09):** the ChatCut Claude checked segment 1 (h01–h22). Five rows were re-cut by hand: h01, h04, h07, h18 and h21. The fixes are pinned in `ROW_PINS`, rebuilt with 0 fails and placed in ChatCut, and the timeline file was read back with all 490 clips matching. The findings and verdicts are in [CUT_REVIEW_MR.md](CUT_REVIEW_MR.md). The numbers above are after the fixes.

**Transitions changed in ChatCut (found 2026-12-09, 17:56):** every cut now has a 6-frame transition: 330 cross dissolves, 63 luma blends, 63 optical blurs and 31 light-leak dissolves. The builder's 108 dissolves (3–5 frames, ~22% of cuts) are what Movie Recaps measured. timeline_mr.json still records the 108. **User:** keep the ChatCut transitions, or go back to Movie Recaps' 22%?

**Open items (this cut):**

1. **Gemini:** watch the cut, starting with the rows above.
2. **Name tags,** as for v2.1 (§4 item 5).
3. **User:** export both cuts and upload them as Private, run Checks on both, and log the claims, matched segments and claimants in BRIEF §7.
