# Shorts Visual Editing: Yandou Stories (烟斗侃故事)

**Channel:** https://www.youtube.com/@Yandou-stories
**Corpus:** 10 Shorts (top 5 by views + 5 most recent; no overlap) in `niches/movie-recaps/research/videos/yandou-stories/videos/`, plus their 10 YouTube thumbnails in `niches/movie-recaps/research/videos/yandou-stories/thumbnails/`.
**Audience:** Claude Code agents building Yandou-style recap Shorts in this workspace.
**Scope:** format, pacing, framing, inserts, captions and grade. Thumbnails are in [thumbnails.md](thumbnails.md), sound in [audio-bgm.md](audio-bgm.md), scripts in [scripts.md](scripts.md), titles in [titles.md](titles.md).

## How the numbers were measured

- Local files were downloaded at 360x360, 30 fps. The original upload is **1080x1080** (checked against the `oar2.jpg` frame for all 10). Pixel positions are given at 360p and as % of frame height so they scale.
- Cuts were found by frame differencing (hard cuts and gradual transitions classified separately). Shot statistics come from those cut lists.
- Audio was split into mid (L+R) and side (L−R). The narration is centered, so **mid ≈ voice** and **side ≈ the stereo music/SFX bed**. Loudness follows EBU R128 (ffmpeg `ebur128`).
- Thumbnails were matched back to video frames by mean absolute difference (MAD).
- Raw data (Gemini's run, 2026-12-02): `C:\Users\idris\.gemini\antigravity\brain\f5702641-5703-42c8-8f74-449c62470d3c\scratch\` (`forensics_report.json`, `deep_forensics_v2.json`, `forensics_deep_v3.json`, `forensics_deep_v4.json`, `aggregate_summary.json`, `thumbnails_audit.json`, `strips/`).
- **Confidence labels:** **[measured]** = numeric output from the scripts. **[observed]** = read off frame strips and contact sheets by eye. **[inferred]** = a reasonable interpretation that isn't directly proven.

### Per-video baseline [measured]

| ID | Views | Dur (s) | Cuts/min | Median shot (s) | Max shot (s) | % shots <1s | % shots ≥5s | Same-scene jump % | Luma mean | Sat mean | R−B (warmth) | LUFS | True peak (dBTP) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| zMpEnMNVpWY | 13.0M | 100 | 41.8 | 1.13 | 4.97 | 33.8 | 0.0 | 4.3 | 143 | 0.19 | +16 | −11.4 | +0.4 |
| Rb0eNLLTfHk | 5.3M | 147 | 29.4 | 1.63 | 8.70 | 26.0 | 8.2 | 12.5 | 126 | 0.27 | +23 | −10.1 | +0.3 |
| QZp6hNHhMUs | 4.9M | 90 | 46.9 | 1.03 | 9.33 | 46.5 | 1.4 | 14.3 | 109 | 0.29 | −27 | −7.3 | +0.7 |
| lXpsm9pUdS0 | 4.6M | 106 | 34.0 | 1.70 | 3.93 | 19.7 | 0.0 | 36.7 | 86 | 0.24 | +9 | −8.6 | +0.8 |
| rGx1H6Fm_6g | 4.6M | 155 | 24.0 | 1.77 | 12.40 | 11.1 | 11.1 | 32.3 | 84 | 0.38 | +37 | −7.5 | +1.7 |
| LhL9IULiNIU | 302 | 138 | 33.1 | 1.30 | 8.70 | 23.4 | 5.2 | 34.2 | 88 | 0.41 | +43 | −8.3 | +0.4 |
| lmNMlPZL30U | 301K | 179 | 23.7 | 1.85 | 17.02 | 12.5 | 8.3 | 21.1 | 108 | 0.31 | +2 | −10.6 | +0.3 |
| aqk1TZrTZjo | 2.6K | 146 | 30.4 | 1.66 | 5.63 | 16.0 | 4.0 | 10.8 | 126 | 0.27 | +13 | −8.3 | +0.5 |
| dA4uCvZeSP4 | 67K | 130 | 32.7 | 1.57 | 6.90 | 18.1 | 4.2 | 22.5 | 88 | 0.25 | +16 | −7.8 | +0.7 |
| xHmVO7kNM3E | 643K | 106 | 47.1 | 0.98 | 5.13 | 50.0 | 1.2 | 14.5 | 99 | 0.23 | +14 | −8.2 | +0.3 |
| **Median** | | **134** | **32.9** | **1.60** | | **21.6** | **4.1** | **17.8** | **104** | **0.27** | **+15** | **−8.3** | **+0.45** |

Same-scene jump % = share of cuts that jump forward within the same shot. R−B = mean red minus mean blue; positive means warm.

> Part of the `movie-recaps-shorts` playbook: Yandou's practice, measured. Ra copies it in full (user decision, 2026-12-13); the channel's brand file (Ra: `brand/short-form.md`) only adds what this can't decide.

---

### 1. Editing Style & Post-Production System

#### Format & canvas
- **Native 1:1 square, 1080x1080, 30 fps** in 10/10 videos [measured]. Film footage is cropped to a square, usually centred on the subject's face or the action. The Shorts player fills the rest of the 9:16 screen with its own blurred background. There is no letterbox, border, frame, or designed background [observed].
- Runtime: median 134 s, range 90–179 s [measured]. The top 5 by views are shorter (median 106 s) than the recent 5 (median 138 s).
- No channel logo, watermark, progress bar, subscribe animation, end card, or intro sting appears in any of the 10 videos [observed]. The first frame is already story footage.

#### Pacing & cut rhythm [measured unless noted]
- **Average shot length:** median 1.60 s (spread across videos 0.98–1.85 s); mean 1.82 s. **33 cuts/min** median (range 24–47).
- **Shot-length distribution, median video:** 22% under 1 s · 46% at 1–2 s · 18% at 2–3 s · **89% under 3 s** · 4% at 5 s or longer.
- **Percentiles, medians across the 10:** p10 0.77 s · p25 1.03 s · p75 2.14 s · p90 3.13 s.
- **Transitions:** 83% hard cuts and 17% gradual or motion transitions. Most of the gradual ones are directional motion-blur or smear transitions lasting about 2–6 frames [observed: blurred in-between frames in the contact sheets for zMpEn, Rb0e, and xHmV]. There are no dip-to-black or white-flash transitions anywhere (0 detected across all 10).
- **Jump cuts:** 18% of cuts (median) skip forward within the same shot instead of changing to a new one. This ranges from 4% to 37% and is heaviest in the slower, dialogue-scene stories (lXps 37%, LhL9 34%, rGx1 32%). The channel uses these to compress a long shot rather than holding it.
- **J-cuts/L-cuts:** in effect, the whole video is one continuous L-cut. Narration runs unbroken over the cuts, and picture cuts land mid-sentence, not on sentence boundaries [observed in caption strips: caption phrases continue across picture changes].
- **Pacing arc (cuts/min, medians):** 0–15 s: 40 · Q1: 36 · Q2: 32 · Q3: 31 · Q4: 33 · **last 15 s: 24**. The opening is fastest, the middle steadier, and the ending slows down. Action-climax videos are the exception and speed up at the end (xHmV Q4 66 cpm, zMpEn last 15 s 56 cpm).
- **Long shots exist but are rare:** the median video's longest shot is 6–9 s. They show up at the climax (rGx1 12.4 s) or the moral outro (lmNM ends on a single **17 s** globe shot under a closing message). Several "long shots" contain hidden micro-cuts or speed ramps (cut spikes inside QZp6 at 15.6 s and LhL9 at 91.5 s).

#### Camera & framing dynamics
- **No punch-in/punch-out zoom system.** A same-scene scale test (searching scales 0.94–1.06) found **zero** punch-in zooms in 10/10 videos [measured]. There are no keyframed zoom-on-beat effects.
- Motion comes from the source footage itself (handheld shots, action, VFX), from the square re-crop, and from the motion-blur transitions [observed]. Faint scale or position drift (±6%, ≤12 px at 360p) appeared on some shots but did not correlate reliably, so treat it as noise or very slight slow push-ins at most [measured, low confidence].
- **Framing:** subject-centred square crops. Medium close-ups and close-ups dominate character beats; wide establishing shots are used for creatures, armies, and landscapes [observed]. Faces sit in the upper-middle third, leaving the caption band (about 58–64% of frame height) over the chest or torso.
- There is no "A-roll": no presenter or face-cam. The film footage is the entire picture.

#### B-roll & visual inserts
- **100% source-film footage**, usually all from one film or franchise per video [observed]. No screen recordings, UI pop-ups, memes, stock clips, emoji, stickers, maps, or diagrams.
- Inserts don't slide or pop in; every change is a cut or motion-blur transition.
- **Censorship patches:** dA4uCvZeSP4 (the Noah film) uses **localized pixel mosaic** on nude figures, plus a soft-blurred rectangle at the bottom of frame (probably covering burned-in subtitles or a logo) [observed in `strips/censor_mosaic_dA4uCvZeSP4.png` and `strips/dA4uCvZeSP4_bw_samples.jpg`]. Censoring is local, never full-frame.
- **Monochrome segments:** dA4u (7 runs of 0.5–1.8 s) and xHmV (4 runs) contain near-greyscale stretches [measured]. These are the source footage's own colours (ash/volcanic landscapes, overcast skies), not a stylistic black-and-white grade [inferred].

#### On-screen typography & motion graphics [observed unless noted]
- **One caption track, nothing else.** No lower thirds, callout boxes, name tags, arrows, highlight boxes, or kinetic type beyond the caption itself.
- **Font: Futura Bold Oblique, ALL CAPS** [observed: splayed pointed M, circular O, spurless G, narrow E; measured: at the same cap height Futura Bold Oblique gives a 739 px line against Yandou's 737 px, Montserrat ~16% wider]. Jost ExtraBold Italic (free, OFL) is the closest free substitute, ~1–2% wider. Calibrated on 1080p frames, 2026-12-05 (`research/2026-12-05-yandou-caption-calibration/`).
- **Size: small.** Cap height is 23–24 px at 1080p (≈ 2.2% of frame height; Futura Bold Oblique at ≈ 31 px), with a 36 px line pitch [measured at 1080p; the 360p estimate was ~21 px]. A line is at most ~750 px wide (~30 characters). This is much smaller than typical "big word" Shorts captions.
- **Position:** horizontally centred. **Line 1 is fixed** at cap band y ≈ 627–650 (1080p), and a second line goes 36 px below it, so single-line captions sit where line 1 sits [measured at 1080p, all captions in 8.6–20.1 s of QZp6; 360p bands in 10/10 videos agree]. The position never moves. xHmV sits about 12 px (1080p) higher.
- **Layout:** at most 2 lines, about 18–32 characters per line. Each caption block is one spoken phrase (e.g. "SO HE IMMEDIATELY GRABBED A / STICK AND TRIED TO FISH IT OUT"). Two-line breaks are bottom-heavy: line 1 no longer than line 2 ("HE GRABBED A MACHETE AND / STARTED CHECKING THEM ONE BY ONE") [measured, one example].
- **Colour:** white with a soft dark drop shadow down-right (≈ `#000000` at ~40–60% opacity, small blur) for legibility on bright frames. Around the glyphs there is also a thin soft dark rim, and a faint dark haze around each line [observed: QZp6 1080p frames, 2026-12-05; not measured]. No stroke/outline, no coloured keyword highlights, no emoji.
- **Animation, in three parts** [measured at 60 fps unless noted]:
  - **Reveal:** each line has its own soft left-to-right front. Behind it the text is solid white. Ahead of it, the next words show as a ~50%-opacity "ghost" that fades to nothing over the stretch the front will cover in the next ~0.25 s (e.g. "SO HE IMME~~DIATELY~~"). Line 2's ghost appears as line 1 finishes. The front starts roughly in step with the voice (~350 px/s) and accelerates (~1300 px/s), so the caption is fully white about 70% of the way through, before the narrator finishes the phrase.
  - **Tracking:** while the caption is on screen its letter spacing widens linearly from ~0 to ~4 px, outward from the centre; the letters themselves don't scale.
  - **Erase:** at the end of the phrase the caption wipes **out** left to right with a soft edge, ~0.26 s per line, line 2 starting ~0.18 s after line 1. There's no hard swap. The next caption starts after a ~0.2 s gap.
  - There are no bounce, scale-pop, or per-word colour flips.
  - **Tooling:** `tools/captions/ae/ra_wipe_captions.jsx` builds all three parts as live text layers in After Effects 2023 from a `captions.json`. This is the default since 2026-12-08. The Remotion renderer in `tools/captions/` is the fallback. A channel's own departures from this caption go in its brand file. Ra's, for example, adds a grey glow, a slight grow and wider starting letter spacing (`brand/short-form.md`).
- Captions are present for essentially the full runtime. The only gaps are original-film-audio moments (see Audio).

#### Color grading & lighting [measured + observed]
- **Look:** a soft, slightly matte "edit grade" applied over the film's own grade. Blacks are lifted (median p5 luma 32/255; never crushed to 0) and highlights are bright but not clipped (median p95 221/255). The overall image is mid-bright (luma mean 104).
- **Saturation:** moderate to low (mean 0.27; p90 0.52). The channel doesn't push saturation; warm films stay warm, cold films stay cold.
- **Temperature:** slight warm bias overall (R−B median +15). The source decides the direction: desert, gold, and fire stories run warm (+37 to +43), while robot/sci-fi stories run cool or teal (QZp6 −27). Teal shadows with warm skin are common in action titles [observed: xHmV, aqk1].
- **Sharpening/"4K" enhancement:** visible over-sharpening and detail-enhancement halos on faces and hair (oar2 1080p frames), consistent with AI upscaling plus sharpening to justify the `#4k` hashtag [observed/inferred]. Combined with the lifted blacks, this gives a crisp but hazy look.
- **No vignette** (edge/centre luma ratio median 0.985, i.e. flat) [measured]. No film grain overlay, light leaks, or LUT-driven colour shifts across a video.
