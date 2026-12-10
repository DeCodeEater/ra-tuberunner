# Evidence: Movie Recaps transitions, camera angles and shot order (2026-12-09)

Summary of two studies whose raw data lives in the gitignored research folder:

- `niches/movie-recaps/research/2026-12-09-mr-transitions-angles/` (Gemini; `TRANSITIONS.md`, `cuts.csv`, 1,161 cuts)
- `niches/movie-recaps/research/2026-12-09-intouchables-movierecaps/` (Gemini; `EDIT_MAPPING.md`, `mr_shots_mapped.csv`, 514 shots mapped to the film)

Claude checked them on 2026-12-09. It recomputed every count below from the CSVs and confirmed the dissolves on one 12-frame strip sheet (the frames show clear double images). It also computed the shot-length figures from `cuts.csv`.

## Corpus

| Video | Era | Coverage | Cuts |
|---|---|---|---:|
| `ZD8J5FBbYIE` (*The Intouchables*) | 2021 | full 14:27 | 536 |
| `lCD7leAyMYo` (zombie horror) | recent, top-10 #1 | 3 × 2 min (hook, middle, end) | 231 |
| `SnAufo-cIao` (historical action) | recent, top-10 #2 | 3 × 2 min | 182 |
| `o4LGkWO0JtY` (crime thriller) | recent, top-10 #6 | 3 × 2 min | 212 |

Measured on disk at the native 29.97 fps. A dissolve counts only where the middle frames fit a linear blend of the outgoing and incoming shots.

## Transitions [measured]

| | 2021 | Recent (625 cuts) |
|---|---:|---:|
| One-frame hard cuts | 98.9% | 76.3% (69.3–85.2% per video) |
| Cross-dissolves | 0% | 22.6% (13.7–29.9%) |
| Dip to black / fade | 1.1% | 1.2% |
| Wipes, zooms, flips, speed ramps | 0 | 0 |

*Updated 2026-12-10: one cut (`lCD7leAyMYo` 12.329 s) relabelled from hard to a 5-frame dissolve after Gemini Flash and Gemini Neon both called it a dissolve and the ffmpeg frame scores agreed (`niches/movie-recaps/research/2026-12-10-gemini-youtube-check/`). Figures above include it; before: 76.5% / 22.4%, lCD7 69.7% / 29.4%, 140 dissolves.*

- **Dissolve length (n = 141):** median 5 frames (0.17 s; 4.5 frames before the 2026-12-10 relabel below). 96% are 3–5 frames (0.10–0.17 s); the longest is 11 frames (0.37 s).
- **Where dissolves fall:** 89% mid-sentence, 11% in narrator pauses. Hard cuts in recent videos: 72% mid-sentence. In the 2021 video, 53% of cuts land in pauses.
- **Scene context [observed, hand-checked sample of 53 dissolves]:** 76% mid-scene (68% a new angle in the same scene, 8% the same angle), 24% a new scene or a time jump.
- **Same-angle jumps [measured]:** in recent videos, 17 of 23 near-identical consecutive frames (NCC ≥ 0.65) are joined by a 3–6 frame dissolve. The 2021 video leaves all 28 of its as raw hard cuts. The sample is small.

## Camera angles [observed, hand-checked random sample of 108 cuts]

| Transition | Same angle | New angle, same scene | New scene |
|---|---:|---:|---:|
| Hard (55) | 2 | 32 | 21 |
| Dissolve (53) | 4 | 36 | 13 |

- **94% of cuts change camera angle or scene**, whichever join is used. Same-angle cuts are about 6% of cuts.
- **Gemini's full-corpus angle table is not used here.** It labels angles with colour histograms, and those agreed with the hand checks only 64% of the time.

## Shot lengths [measured from `cuts.csv`, recent windows, 610 shots]

| Metric | Value |
|---|---|
| Median | 1.52 s |
| P25–P75 | 1.17–1.97 s |
| P10 / P90 / P95 | 0.90 / 2.53 / 3.22 s |
| Under 1 s / under 2 s / under 3 s | 13.4% / 75.6% / 94.3% |
| Longest per video | 5.8 / 8.6 / 8.3 s |
| Cuts per minute, per window | 25.0–40.0 (median 34.5) |

The 2021 video measures almost the same: median 1.50 s, 81.6% under 2 s, 96.4% under 3 s, longest 7.7 s, 36.9 cuts/min.

## Shot order and forward skips (2021 *Intouchables* only; the recent films weren't mapped)

- **[measured]** 457 of 514 shots were matched to the film, giving 419 adjacent pairs:
  - **288 forward steps.** Skips: 6 overlap or join, 19 of 0–1 s, 18 of 1–3 s, 44 of 3–10 s, 201 of 10 s or more. The median skip is about 17 s; 15% skip less than 3 s. Accuracy is ±1 s, because the film index is 1 fps.
  - **128 backward steps (30.5%).** 73% of them are within 15 s.
  - **Forward runs:** median 2 clips, longest 13.
  - **Splits of one film shot:** 13 pairs, a few with gaps of 0.1–0.9 s.
- **[observed]** **Travel, arrivals, multi-step actions and cause → effect always move forward in film time.** Backward steps fall in three places:
  - shot/reverse-shot dialogue in one fixed room (~75% of same-scene backsteps)
  - brief reaction inserts in a room already shown
  - parallel storylines grouped together
- **[observed]** **In dialogue scenes they alternate speaker A → speaker B → two-shot.** They never stack 3 or more close-ups of the same person.
