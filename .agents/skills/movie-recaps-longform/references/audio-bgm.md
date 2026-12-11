# Long-Form Audio & BGM: Movie Recaps Niche

**Measured from:** the same Movie Recaps corpus (loudness by ffmpeg `ebur128`; music bed by `tools/research/analyze_audio_bgm.py`).

> Part of the `movie-recaps-longform` playbook. Precedence: copyright rules > the channel's brand file (Ra: `brand/long-form.md`) > this file. "Our target / our rule" = the copyright-safe default for any channel in this niche. Section numbers follow the original style guide.

---

## 4. Audio Rules

| Item | Competitor | Our rule |
|---|---|---|
| Original movie audio | ~0%: muted, with one 0.55 s actor line found in 9 videos checked (`peGehvK_AaM` 168 s) [observed + measured, 2026-12-10] | **0%**: no `orig` clips; all film audio muted (rulebook H5) |
| Narration | Center mono, 62–65% speech duty cycle | Same. Pauses ~0.5 s median, **never a silence ≥ 1.0 s** |
| Music | One dark-ambient, non-percussive synth drone, looped for the whole video | One **owned/licensed** dark-ambient bed per video (log license, G3.3). No drums, no melody hooks, no track swaps between acts |
| Bed level | Static ~24 dB under the voice, ~0.5 dB ducking | Static **20–24 dB under the voice**, little or no ducking. Scoop the bed's 800–3000 Hz band so it never masks speech |
| SFX | None | **None**: no whooshes, risers, hits, or clicks |
| Loudness | −18 LUFS, LRA 1.7 LU, −6 dBTP | **brand/long-form.md §7** (we master to −14 LUFS; see why there) |

Narration pacing (chain ~0.25 s when a thought continues, ~0.85 s pause after big moments) is set in the brand file (Ra: `brand/long-form.md` §7).

---

## Measured music bed (`analyze_audio_bgm.py`, 2026-12-03, same 10 videos)

Method: MID (L+R)/2 = voice, SIDE (L−R)/2 = stereo bed, corrected for the bed's mono part using music-only moments. Limits are listed in the tool's docstring and in every JSON result.

| Metric | Median (all 10 within) | Reading |
|---|---|---|
| Voice share of runtime | 87% (86–88%) | Wall-to-wall narration [measured] |
| Music share of runtime | 100% | One bed under the whole video [measured] |
| Music segments per video | 1 | No track changes, no music drop-outs [measured] |
| Bed under voice (corrected) | **22.1 dB** (21.7–22.4) | Matches "static ~24 dB under the voice" above [measured] |
| Raw MID−SIDE gap | 26.1 dB | Upper bound before correction [measured] |
| Ducking | **0.5 dB** (0.4–0.7) | No ducking [measured] |
| Tempo | 159 BPM in 10/10 (confidence 2.3–2.9) | Identical in every video, so it is almost certainly **the same loop reused** [inferred] |

**Takeaway:** a static, unducked, single-loop bed ~22 dB under the voice is the niche norm for long-form. Use your own licensed loop (G3.3); never the competitor's.

Raw results: `niches/movie-recaps/research/videos/movierecapsofficial-recent-top-10/audio_bgm_summary.md` and `analysis/<id>/audio_bgm.json|png` (gitignored).
