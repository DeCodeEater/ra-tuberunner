# Shorts Audio & BGM: Yandou Stories (烟斗侃故事)

**Corpus:** the 10 Shorts audited in [visual-editing.md](visual-editing.md) (method notes are there).

> Part of the `movie-recaps-shorts` playbook. Precedence: copyright rules (the 5-second rule applies to Shorts) > the channel's brand file (Ra: `brand/short-form.md`) > this file.

---

## Audio & sound design (Gemini audit, 2026-12-02) [measured unless noted]
- **Loud, heavily compressed master:** integrated **−8.3 LUFS** median (range −11.4 to −7.3); loudness range only **1.25 LU** (heavily compressed, so level barely moves); **true peak +0.45 dBTP** median, up to +1.7, meaning inter-sample overs and no true-peak limiting. The audio is mastered loud and flat.
- **Voice-dominant mix:** narration (mid) sits about **18 dB above** the stereo bed (side). Stereo correlation is 0.97, so the mix is nearly mono. Speech fills **87%** of runtime.
- **Narration:** single voice, no gaps. The median pause between phrases is **0.15 s** (most pauses are 0.10–0.15 s; the longest pause is usually ≤0.4 s), so silences are cut out. Speaking rate is about **185–235 wpm overall** and **205–300 wpm** during speech (Rb0e is the fastest at ~297). This flat, fast, evenly paced delivery suggests TTS or a heavily edited read [inferred].
- **Music bed:** quiet and constant, at about −29 to −35 dB on the side channel, with a dark cinematic/ambient character [observed by ear in Gemini's run; genre not proven by measurement]. **Little or no ducking:** side level during speech vs pauses differs by only +0.7 dB median (range −4.2 to +5.9). The bed is mixed low enough that ducking isn't needed. BPM could not be determined; the estimator just returned its upper bound.
- **SFX on cuts: sparse, not systematic.** Only **27%** of cuts coincide with a side-channel transient (a whoosh, impact, or film effect), ranging 8–54%. Sub-bass hits are rare (0–21 per video, and only 0–5 land near a cut). Action videos use more (QZp6 54%, xHmV 52%) than dialogue stories (lXps 8%). Most of these transients are probably the film's own effects, not added SFX [inferred: they are low-level and don't recur identically across videos; cross-video side-envelope correlation median −0.03].
- **Original film audio:** short bursts of the source film's dialogue or sound appear in about **4/10** videos (transcripts contain `>>` speaker-change markers: xHmV ×7, zMpEn, QZp6, and lXps ×1 each). zMpEn has 1–1.75 s non-narration gaps at 82–100 s. lXps ends on a film line ("Sonics, sit down."). Gemini also flagged cold-open film-audio hooks in 3/10 videos. Each burst is short, about 1–2 s.
- **Endings:** no outro music swell or sting. The narration ends and the video stops, sometimes on a held hero shot or a moral line over a slow wide (lmNM).

---

## Re-measured music bed (`analyze_audio_bgm.py`, 2026-12-03, same 10 Shorts)

Method: MID (L+R)/2 = voice, SIDE (L−R)/2 = stereo bed, corrected for the bed's mono part using music-only moments. Limits are listed in the tool's docstring and in every JSON result.

| Metric | Median (range) | Reading |
|---|---|---|
| Voice share of runtime | 80% (71–88%) | Agrees with the audit's ~87% speech fill (different detector) [measured] |
| Music share of runtime | 99% | One bed under the whole Short [measured] |
| Overall stereo width (SIDE vs MID) | −17.9 dB (−12.9 to −21.4) | This is the audit's "18 dB": an overall MID-vs-SIDE figure [measured] |
| Raw MID−SIDE gap under voice | 21.1 dB (16.4–24.4) | Upper bound before correction [measured] |
| **Bed under voice (corrected)** | **12.6 dB** (10.1–14.8) | The bed is louder than the raw split suggests, because most of it sits in MID too [measured] |
| **Music-only vs under-voice** | **+6.7 dB** (3.3–11.3) | The bed is clearly louder in non-narrated stretches (cold opens, film-audio moments, outros) [measured] |
| Tempo | ~80–140 BPM, varies by Short | Low-confidence on ambient beds; don't rely on it [measured, low confidence] |

**How this fits the audit:** the audit compared short pauses *inside* narration with speech and found no ducking (+0.7 dB). Both are true. The bed doesn't pump on every pause, but it sits ~6–7 dB higher whenever narration stops for a stretch. **Practical target:** bed ~12–14 dB under the voice while narrating, raised ~6 dB for non-narrated beats, with no fast sidechain pumping.

Raw results: `niches/movie-recaps/research/videos/yandou-stories/audio_bgm_summary.md` and `analysis/<id>/audio_bgm.json|png` (gitignored).
