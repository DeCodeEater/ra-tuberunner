# Visual Editing & Thumbnail Audit: Yandou Stories (烟斗侃故事)

**Channel:** https://www.youtube.com/@Yandou-stories
**Corpus:** 10 Shorts (top 5 by views + 5 most recent; no overlap) in `channels/ra-movie-recaps/research/videos/yandou-stories/videos/`, plus their 10 YouTube thumbnails in `channels/ra-movie-recaps/research/videos/yandou-stories/thumbnails/`.
**Audience:** Claude Code agents building Yandou-style recap Shorts in this workspace.
**Scope:** visual craft, motion, pacing, sound, and thumbnail layout only. Script, copy, and title analysis are out of scope.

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
- **Font:** bold to extra-bold **geometric sans, italic, ALL CAPS**, with slightly open tracking. It looks closest to Gilroy ExtraBold Italic or Montserrat ExtraBold Italic.
- **Size: small.** Cap height is about 7 px at 360p (≈ 2% of frame height; ~21 px at 1080p), with a 12 px line pitch at 360p (≈ 3.3%) [measured]. Text block width is roughly 45–65% of frame width. This is much smaller than typical "big word" Shorts captions.
- **Position:** horizontally centred. Line 1 sits at y ≈ 209–215 px and line 2 at 221–227 px (at 360p) in 10/10 videos [measured], so the block's centre is at about **60–64% of frame height**, just below centre. xHmV sits 4 px higher. The position never moves.
- **Layout:** at most 2 lines, about 18–30 characters per line. Each caption block is one spoken phrase (e.g. "SO HE IMMEDIATELY GRABBED A / STICK AND TRIED TO FISH IT OUT").
- **Colour:** white (≈ `#F5F5F5`) with a soft dark drop shadow or glow (≈ `#000000` at ~40–60% opacity, small blur) for legibility on bright frames. No stroke/outline, no coloured keyword highlights, no emoji.
- **Animation:** each phrase is revealed by a **feathered left-to-right wipe** synced to the voice. Words not yet spoken are invisible or semi-transparent, so mid-reveal frames show a soft gradient edge (e.g. "SO HE IMME~~DIATELY~~"). The block stays fully visible once complete, then swaps hard to the next phrase. Reveal speed follows speech rate (~3–4 words/s). There are no bounce, scale-pop, or per-word colour flips.
- Captions are present for essentially the full runtime. The only gaps are original-film-audio moments (see Audio).

#### Color grading & lighting [measured + observed]
- **Look:** a soft, slightly matte "edit grade" applied over the film's own grade. Blacks are lifted (median p5 luma 32/255; never crushed to 0) and highlights are bright but not clipped (median p95 221/255). The overall image is mid-bright (luma mean 104).
- **Saturation:** moderate to low (mean 0.27; p90 0.52). The channel doesn't push saturation; warm films stay warm, cold films stay cold.
- **Temperature:** slight warm bias overall (R−B median +15). The source decides the direction: desert, gold, and fire stories run warm (+37 to +43), while robot/sci-fi stories run cool or teal (QZp6 −27). Teal shadows with warm skin are common in action titles [observed: xHmV, aqk1].
- **Sharpening/"4K" enhancement:** visible over-sharpening and detail-enhancement halos on faces and hair (oar2 1080p frames), consistent with AI upscaling plus sharpening to justify the `#4k` hashtag [observed/inferred]. Combined with the lifted blacks, this gives a crisp but hazy look.
- **No vignette** (edge/centre luma ratio median 0.985, i.e. flat) [measured]. No film grain overlay, light leaks, or LUT-driven colour shifts across a video.

#### Audio & sound design [measured unless noted]
- **Loud, heavily compressed master:** integrated **−8.3 LUFS** median (range −11.4 to −7.3); loudness range only **1.25 LU** (heavily compressed, so level barely moves); **true peak +0.45 dBTP** median, up to +1.7, meaning inter-sample overs and no true-peak limiting. The audio is mastered loud and flat.
- **Voice-dominant mix:** narration (mid) sits about **18 dB above** the stereo bed (side). Stereo correlation is 0.97, so the mix is nearly mono. Speech fills **87%** of runtime.
- **Narration:** single voice, no gaps. The median pause between phrases is **0.15 s** (most pauses are 0.10–0.15 s; the longest pause is usually ≤0.4 s), so silences are cut out. Speaking rate is about **185–235 wpm overall** and **205–300 wpm** during speech (Rb0e is the fastest at ~297). This flat, fast, evenly paced delivery suggests TTS or a heavily edited read [inferred].
- **Music bed:** quiet and constant, at about −29 to −35 dB on the side channel, with a dark cinematic/ambient character [observed by ear in Gemini's run; genre not proven by measurement]. **Little or no ducking:** side level during speech vs pauses differs by only +0.7 dB median (range −4.2 to +5.9). The bed is mixed low enough that ducking isn't needed. BPM could not be determined; the estimator just returned its upper bound.
- **SFX on cuts: sparse, not systematic.** Only **27%** of cuts coincide with a side-channel transient (a whoosh, impact, or film effect), ranging 8–54%. Sub-bass hits are rare (0–21 per video, and only 0–5 land near a cut). Action videos use more (QZp6 54%, xHmV 52%) than dialogue stories (lXps 8%). Most of these transients are probably the film's own effects, not added SFX [inferred: they are low-level and don't recur identically across videos; cross-video side-envelope correlation median −0.03].
- **Original film audio:** short bursts of the source film's dialogue or sound appear in about **4/10** videos (transcripts contain `>>` speaker-change markers: xHmV ×7, zMpEn, QZp6, and lXps ×1 each). zMpEn has 1–1.75 s non-narration gaps at 82–100 s. lXps ends on a film line ("Sonics, sit down."). Gemini also flagged cold-open film-audio hooks in 3/10 videos. Each burst is short, about 1–2 s.
- **Endings:** no outro music swell or sting. The narration ends and the video stops, sometimes on a held hero shot or a moral line over a slow wide (lmNM).

---

### 2. Thumbnail Design System

**Key finding: there is no designed thumbnail.** All 10 are single raw frames from the video, with no added text, graphics, cutouts, or retouching [measured + observed]. The `maxresdefault` (1280x720) files show a 9:16 portrait crop centred over a blurred, enlarged copy of itself (9/10); zMpEn is the exception, showing the full 1:1 square on black. That pillarbox is **YouTube's own rendering** of a Shorts frame, not a design choice: centre-to-sidebar brightness ratio is ~3.1x with a clean seam at x = 437/841 px [measured].

#### Composition & grid layout [observed]
- Composition is whatever the frame was. The chosen frame is usually **centre-weighted** with one dominant subject.
- **Subject scale:** 6/10 are tight close-ups or medium close-ups of a face (Rb0e, lXps, lmNM, xHmV strongly; zMpEn waist-up; aqk1 chest-up). 4/10 are spectacle frames: robot army (QZp6), golden goddess (rGx1), armoured god (LhL9), lone figure before a wall of fire (dA4u).
- **Where the frame comes from:** from 1% to 84% into the video, median 35% [measured]. Usually a mid-story reveal or reaction, not the opening frame.
- **Eye path:** (1) the face or eyes, or the glowing focal object; (2) the burned-in caption if present; (3) the environment.

#### Subject & cutout treatment [observed]
- **Expressions:** shock, alarm, or fear: wide eyes, open mouths, brows up (Rb0e, lmNM, aqk1, xHmV), plus one menacing or knowing look (lXps). Eye-lines go off-camera, slightly to frame-left or frame-right, toward an unseen threat.
- **No cutouts:** no strokes, outer glows, drop shadows, background removal, or face retouching beyond the video's sharpening and grade.

#### Background & depth [observed]
- The real film background, with natural depth of field. Separation comes from the film's own lighting: warm key light against a darker background, or backlit glow (rGx1's halo, dA4u's fire wall). Nothing is composited or manipulated.

#### Color palette & contrast [measured]
- **Warm-dominant:** active-area R−B median **+51** (7/10 warm, 1 neutral, 2 cool). Mean saturation 0.35, luma 112.
- **Recurring hues:** browns and ambers `#654128`, `#935A35`, `#A8714A`, `#CD8F6C`; fire orange `#E69942`, `#C06A16`; skin highlights `#DEA576`, `#E2B491`; deep shadow `#282516`, `#392418`, `#24201C`.
- **Cool outliers:** QZp6 steel blue (`#83A8BF`, `#2C3335`, `#BAD4E7`), aqk1 teal/rose (`#7E989E`, `#C5A9A2`).
- **Contrast:** p5/p95 luma within the active area is about 27–67 / 171–236, so roughly mid-contrast. Rim light only appears when the film frame already has it (rGx1 gold halo, dA4u fire backlight, xHmV warm edge light).

#### Typography & graphic elements [observed]
- 6/10 thumbnails have **no text**. 4/10 (zMpEn, lXps, rGx1, aqk1) show the **burned-in caption** because the chosen frame had one: small white italic caps, 3–6 words, e.g. "TURNS OUT BEATING THIS / THING IS EASIER THAN IT LOOKS".
- No thumbnail-specific type, 3D text, stroke, gradient, arrows, circles, emoji, icons, progress bars, or UI screenshots.

---

### 3. Signature Rules & Visual Anti-Patterns

#### Signature rules (present in ≥75% of files)
1. **1:1 square 1080x1080 at 30 fps**, filled edge to edge with subject-centred film crops (10/10).
2. **About 1.6 s median shot length, ~33 cuts/min, ~89% of shots under 3 s** (10/10 have a median shot of 0.98–1.85 s).
3. **Hard cuts dominate (73–95% of cuts)**. The rest are short directional motion-blur transitions. No fades to black, no flashes (10/10).
4. **No zoom or punch-in keyframing.** Motion comes from the footage itself (10/10).
5. **One caption style:** small, white, bold italic, all-caps geometric sans with a soft shadow; 2 lines max; centred at 60–64% of frame height; revealed by a feathered left-to-right wipe synced to the voice (10/10).
6. **Wall-to-wall single narration:** pauses cut to ~0.10–0.15 s, speech fills ~76–92% of runtime, fast ~200+ wpm delivery (10/10).
7. **Loud, flat master:** about −8 LUFS, LRA ≤2 LU (9/10; zMpEn is −11.4 LUFS with LRA 6.7), true peak above 0 dBTP (10/10).
8. **Quiet, unducked music bed** about 18 dB below the voice; near-mono mix (10/10).
9. **Soft "edit grade":** lifted blacks (p5 > 20), no vignette, moderate saturation, AI-style sharpening (10/10).
10. **Fastest cutting in the first 15–30 s**, steadier through the middle (8/10).
11. **Thumbnail = raw in-video frame**, centre-weighted, no added design (10/10). It is usually a shocked close-up or a glowing spectacle shot with a warm palette (8/10).
12. **No branding:** no logo, watermark, intro, end card, or subscribe prompt (10/10).

#### Anti-patterns (never seen in any of the 10)
- Vertical 9:16 canvas, letterbox or "blurred top/bottom" frames, split screens, picture-in-picture.
- Presenter or face-cam, A-roll, screen recordings, memes, stock footage, emoji, stickers, maps.
- Punch-in zooms on beats, shake effects, glitch, RGB split, light leaks, film grain overlays, vignettes.
- Dip-to-black, white flashes, spin or zoom transitions, slide-in graphics.
- Large word-by-word captions, coloured keyword highlights, outlined or stroked text, captions in the top or bottom thirds, lower thirds, callout boxes, on-screen titles or chapter cards.
- Loud whoosh-on-every-cut SFX packs, risers into every beat, bass drops, obvious sidechain pumping.
- Designed thumbnails: big text, arrows, circles, cutout subjects with strokes or glows, composite backgrounds, face retouching.
- Channel branding of any kind.

---

### 4. Notes for using this in this workspace

**Scope (user decisions, 2026-12-02 and 2026-12-03):** for **Shorts**, this guide is the complete spec, and Yandou's practice wins over the long-form house rules (full narration with no `orig` audio, long-form.md). **One exception: the 5-second rule applies to Shorts too.** Every clip must be under 5.0 s, same-shot forward jumps need a ≥ 1.0 s source skip, and `check.py copyright_cut_safety` must pass.

For Shorts, that means:

- **Shot length:** match Yandou's distribution: median about 1.6 s, ~89% under 3 s. Where Yandou would hold for 5 s or longer (about 4% of their shots, plus climax and outro holds of up to ~17 s), split the hold into pieces under 5 s. Use a ≥ 1.0 s trim or a cutaway between pieces. A Yandou-style forward jump within the same shot (~18% of cuts) needs at least a 1.0 s skip.
- **Original film audio:** allowed, Yandou-style. Use short 1–2 s film lines or effects in roughly 4/10 videos, usually as a cold-open hook or a closing line, with narration everywhere else. Each film-audio clip must be under 5.0 s.
- **Freeze frames:** not used. Yandou doesn't use them.
- **Visuals and timing:** 1:1 square 1080x1080 export; the small italic all-caps wipe caption at ~62% of frame height; pauses tightened to ~0.15 s; no punch-zooms; motion-blur transitions on about 1 in 6 cuts; a faster first 15 s.
- **Audio mix:** a quiet, unducked bed ~18 dB under the voice.
- **Thumbnail:** a raw shocked close-up or glowing spectacle frame from ~1/3 of the way in.
- **Loudness:** match about −8 to −9 LUFS integrated. Capping true peak at −1 dBTP is a technical fix, not a style departure: their positive true peaks clip on some players.
- **Caption implementation hint:** at 1080x1080, use roughly 21 px cap height (font size ≈ 30 px) and a 36 px line pitch, centred at y ≈ 650–690 px. Apply a feathered left-to-right alpha wipe per phrase (soft edge about 15–20% of text width), with a soft black shadow (offset about 2 px, blur about 4 px, ~50% opacity).
- **Risk note:** film-audio lines add some Content ID risk, and the user accepts that for Shorts. Holds of 5 s or longer are the bigger risk, so they stay banned.
