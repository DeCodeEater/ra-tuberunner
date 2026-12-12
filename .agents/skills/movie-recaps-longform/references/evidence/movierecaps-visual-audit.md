# Visual Editing & Thumbnail Forensic Audit: Movie Recaps (`@movierecapsofficial`)

- **Source Corpus:** `niches/movie-recaps/research/videos/movierecapsofficial-recent-top-10/`
- **Sample Size:** 10 MP4 videos (10,153s / 2.82 hours total runtime; duration range 671.1s to 1,743.4s, median 874.5s) and 10 JPG thumbnails (`9` native `1280x720`, `1` letterboxed `640x480` fallback)
- **Audit Scope:** 100% visual craft, pacing, framing, transitions, typography, motion graphics, color grading, censorship FX, sound design, audio mastering, and thumbnail graphic architecture. Script structure, copywriting, and title formulas are intentionally excluded.
- **Measurement Methodology & Bounds:** Every video was analyzed quantitatively (frame-by-frame pixel MAD, RGB/HSV histograms, native-FPS transition and scale/zoom tests, duplicate-frame cadence, full-video B&W saturation scanning, ITU-R BS.1770 / EBU R128 loudness, Mid/Side `(L-R)` stereo separation, spectral Welch PSD, and cross-video audio correlation) and verified qualitatively via native-resolution frame strips, side-by-side thumbnail-to-video frame matching, and direct audio listening (including `+26 dB` side-channel isolation). Because local video copies are `360p` (`640x360`, 98.9-172.5 kbps H.264), sub-pixel font hinting and native film grain cannot be separated from 360p H.264 compression; all typography measurements are reported as verified `360p` pixels, `% of frame height/width`, and proportional `1080p` (`3x`) equivalents.

> **Status of this audit (Claude, 2026-12-09).** Gemini ran this audit and it had no cross-check. Since then:
>
> **Superseded by the 2026-12-09 transitions study** ([movierecaps-transitions-angles-2026-12-09.md](movierecaps-transitions-angles-2026-12-09.md)), which measured cuts at native fps and was checked by Claude. Wherever this file disagrees with it, that study wins. Each superseded line below is marked **[superseded]**.
>
> - Transitions: this audit says ~98% hard cuts and 2–3% dissolves of 6–12 frames. The study measured 76.3% hard cuts and 22.6% dissolves of a median 5 frames (updated 2026-12-10).
> - Cut placement: this audit says 52% of cuts land in pauses. The study found ~75% land mid-sentence.
> - Same-scene jump trims: this audit says 37.6% of cuts. The study found ~6% same-angle cuts. The 37.6% counted every same-scene cut, new angles included.
> - Longest shot: this audit says real shots stay under ~4.0–4.5 s. The study found the longest shots run 5.8–8.6 s per video.
>
> **Rechecked by Claude with ffmpeg** (`niches/movie-recaps/research/2026-12-09-mr-audit-recheck/`, gitignored):
>
> - **Confirmed:**
>   - loudness: −17.8 to −18.0 LUFS in 9/10, LRA 1.6–1.7 LU, true peak −5.8 to −6.0
>   - narration: no pause of 1.0 s or more in 10/10; median pause 0.40–0.53 s
>   - black-and-white on graphic shots in 10/10, median 3.3% of runtime in a median 18.5 stretches (corrected 2026-12-10 from 3.9%: the first recheck's test missed dark black-and-white shots and counted low-saturation colour shots; see `niches/movie-recaps/research/2026-12-10-gemini-youtube-check/`)
>   - native aspect ratio kept, bars constant through each video. 7 of the 8 scope films measure 2.39:1 (138 px bars at 1080p), not 2.35
>   - an identical dark end card of about 9.7 s, fade included
> - **Not rechecked:** cut counts across all 10 videos. ffmpeg scene detection matched the study's verified cuts with F1 of only 0.64, so the study's numbers stand.
>
> **Rechecked by Gemini Flash watching each video on YouTube, 2026-12-10** (9 of 10 videos; `o4LGkWO0JtY` was refused by Gemini's safety filter). Gemini's black-and-white and end-card answers matched the ffmpeg measurements, as a control. Results are [observed] unless noted (`niches/movie-recaps/research/2026-12-10-gemini-youtube-check/`):
>
> - **Agrees:** no editorial SFX (9/9); a music bed throughout (9/9); no mirroring (9/9); normal speed (9/9; one flagged shot rechecked at 10 fps and found natural); name tags next to the character (8/9; `SnAufo-cIao` uses a fixed lower position).
> - **Agrees, with a correction:** the `© Movie Recaps` watermark, bottom right, absent during the hook, on until the end card (9/9). It first appears at 65–97 s in videos up to ~15 min and at ~170 s in the two ~28 min videos, so "~1–2 min" holds only for the shorter ones.
> - **Contradicted once:** film audio. `peGehvK_AaM` keeps a 0.55 s actor line at 167.9–168.45 s, with a scream at ~166.5 s [measured: side channel +9 dB there]. None heard in the other 8.
> - **Not settled:** zooms. None found in 9/9, but watching at 1 fps and low resolution cannot rule out slow push-ins.
> - **New, not in this audit:** the film title and year on screen at the start (9/9); censorship blurs (`D3tG1bOAKag`, `ozGXHBgCL34`); a "ONE YEAR LATER" card (`SnAufo-cIao`).

---

### 1. Editing Style & Post-Production System

#### Pacing & Cut Rhythm
- **Average & Median Shot Duration (10/10 videos):**
  - **Cuts per minute:** Median **36.84 cuts/min** (mean **35.76**, range **29.26-41.06 cuts/min**).
  - **Mean shot duration:** Median **1.62s** (mean **1.69s**, range **1.46-2.05s**).
  - **Median shot duration:** **1.50s** across the channel (range **1.33-1.67s**).
  - **Interquartile shot spread (P25-P75):** **1.00-1.17s** (P25) to **1.67-2.17s** (P75); P10 sits at **0.67-1.00s** and P90 sits at **2.17-3.83s** (median P90: **2.42s**).
- **Shot Duration Distribution:**
  - `< 1.0s`: 9.3-24.6% (median **15.3%**)
  - `1.0-2.0s`: 54.5-63.6% (median **59.4%**) — the dominant pulse of the channel
  - `2.0-3.0s`: 11.5-23.9% (median **18.4%**)
  - `3.0-4.0s`: 1.5-6.5% (median **2.9%**)
  - `4.0-5.0s`: 0.3-3.9% (median **1.2%**)
  - **Cumulative `< 3.0s`:** **93.1% mean / 94.9% median** (range 84.6-96.6%).
  - **Cumulative `< 5.0s`:** **98.2% mean / 98.7% median** on coarse 6 fps detection. Native-FPS verification of the longest apparent `>= 5.0s` segments confirmed that every apparent 6-35s segment in the movie body was an ultra-dark night sequence (`meanLuma = 6.5-26.3`) containing **2 to 28 hidden dark cuts**, and the only true static `> 5s` hold in any video is the **9.40s** black outro end card. In practice, uninterrupted film clips are strictly capped under ~4.0-4.5s. **[superseded: longest shots run 5.8–8.6 s per video in the 2026-12-09 study]**
- **Jump-Cut Frequency & Mechanics:**
  - **Same-scene jump cuts** (adjacent shots sharing high RGB/HSV histogram correlation `r > 0.82` with sharp spatial pixel jump — i.e., micro-trimming 1-2s out of a continuous movie shot or rapid shot/reverse-shot condensation) account for **21.6-66.7%** of all cuts (median **37.6%**, mean **40.9%**). **[superseded: this counts new-angle cuts too; same-angle jump trims are ~6% of cuts, 2026-12-09 study]**
  - They function as **invisible narrative compression + Content ID fragmentation**, keeping scenes chronologically legible while preventing any source shot from running continuously long enough to trigger fingerprint matching.
- **Transition Mix (Native-FPS Verified on 0-120s of All 10 Videos):**
  - **1-frame hard cuts:** **87.3-100.0%** (median **98.0%**) of all transitions. **[superseded: 76.3% hard / 22.6% dissolves in the 2026-12-09 study]**
  - **Micro cross-dissolves (`6-12 frames` / `0.20-0.40s` linear blend):** Present in **6/10 videos** within the first 2 minutes (`1.4-12.7%` of transitions) and visually confirmed across multiple acts (`peGehvK_AaM`, `iASeZzV67JI`, `D3tG1bOAKag`, `b-Gt83Ve1S0`, `lCD7leAyMYo`, `ozGXHBgCL34`). Used exclusively as fast time-passage or montage bridges — never slow 1.0s+ cinematic dissolves. **[superseded: dissolves are a median 5 frames (0.17 s), mostly on angle changes mid-scene, 2026-12-09 study]**
  - **Dip-to-black / fades:** **1.2-7.4%** of transitions (median **3.0%**), concentrated at the opening fade-in (`0.28-1.46s` from pure `#000000`, 10/10 videos), major act transitions, and the closing fade into the black end card (8/10 videos).
  - **Flash-to-white:** Effectively absent (`0.0-0.2%`, incidental source-film flashes only).
- **J-Cuts & L-Cuts Usage:**
  - Traditional film-audio J/L-cuts do **not** exist because original film audio is stripped/muted. **[corrected: ~0%, one short exception, see Audio §3]**
  - Instead, the channel runs a **continuous voiceover-over-cuts** architecture: **34.7-51.6%** (median **41.7%**) of visual cuts occur mid-sentence during active narration, while **43.7-60.9%** (median **52.2%**) land during the narrator's tight **0.48-0.50s** inter-sentence micro-pauses. **[superseded: ~75% of cuts land mid-sentence in the 2026-12-09 study]** Voiceover audio bridges effortlessly across shot boundaries with zero dead air.
- **Pacing Acceleration / Deceleration Across the Video Arc:**
  - **Hook (`0-30s`):** Fastest segment of the video in **8/10** uploads — median **41.0 cuts/min** (mean **41.4**, peaking at **56.0 c/m** in `D3tG1bOAKag`, **54.0 c/m** in `lzp2qvAGVBc`, **48.0 c/m** in `ozGXHBgCL34`; median shot **1.00-1.58s**).
  - **Q1 (`0-25%`):** Median **39.1 cuts/min** (sustained high opening density).
  - **Q2 (`25-50%`):** Median **37.2 cuts/min** (slight stabilization).
  - **Q3 (`50-75%`):** Median **35.2 cuts/min** (mild mid-act breathing room; drops sharpest in slower suspense stretches like `peGehvK_AaM` at 20.2 c/m).
  - **Climax (`75-95%`):** Median **36.9 cuts/min** (modest re-acceleration into finale action; sharp surges in `peGehvK_AaM` `20.2 -> 39.5 c/m` and `SnAufo-cIao` `27.6 -> 39.0 c/m`).
  - **Outro (`last 30s`):** Drops to median **27.0 cuts/min** because the final **9.40s** is a completely static black end card.

#### Camera & Framing Dynamics
- **A-Roll Framing:** **0% A-roll.** There is no on-camera host, studio talking head, or picture-in-picture facecam in any video (0/10). The entire canvas is 100% source film/TV footage plus minimal text overlays and the static end card.
- **Punch-In / Punch-Out Zoom Patterns:** **0% artificial punch-in or punch-out zooms.**
  - Automated scale-correlation testing across all 10 videos (86 low-motion shots + every hard cut in 90s native-FPS windows) detected **0 punch-in jump cuts (0/10 videos)** and **0 artificial Ken Burns zoom-in / zoom-out keyframes (0/86 shots)**.
  - Camera motion is strictly the source film's native cinematography (`intra-shot MAD median = 2.97-9.52`, with near-static locked-off shots representing 7.7-30.7% of frames and high-motion handheld/action frames representing 20.7-55.8%).
- **Aspect Ratio & Letterboxing Geometry:**
  - All 10 videos are delivered in `16:9` (`640x360` local copies; `1920x1080` native YouTube canvas).
  - **8/10 videos** preserve native **`2.35:1` CinemaScope letterboxing** (`top = 12.22%`, `bottom = 12.22%` pure `#000000` bars — `44px` top/bottom at 360p, `132px` top/bottom at 1080p, `active_aspect = 2.353`).
  - **1/10 (`D3tG1bOAKag`)** uses **`2.16:1` / `2.20:1`** letterboxing (`8.89%` top/bottom bars).
  - **1/10 (`SnAufo-cIao`)** is nearly full-bleed **`1.82:1` / `16:9`** (`1.11%` top/bottom border).
  - Letterbox height is rock-steady across the entire duration of each video (`p10 == p50 == p90` in 8/10 videos), confirming the editor leaves the source film's native aspect ratio untouched rather than cropping scope films to 16:9 or adding blurred sidebars.
  - Occasional source archival/flashback 4:3 inserts (`o4LGkWO0JtY` crime footage, `iASeZzV67JI` home-video clip) retain their native pillarboxed black borders untouched.
- **Orientation & Speed Integrity:**
  - **No horizontal mirroring (0/10 videos globally):** Diegetic text inside movie frames (`NEW JERSEY 1994`, `LINCOLN, MONTANA`, `RIDLEY SCOTT`, `STREITTHEMA: KLIMA-DOME`, `JL Robles`, `THE END OF OAK STREET`, `COSTUME DESIGNER`) reads left-to-right across all inspected films.
  - **No global playback speed-up:** Frame-duplication cadence analysis on active motion shows exact `1.00x` native playback: `8/10` videos are `29.97 fps` timelines displaying standard 4-unique + 1-duplicate (`....D....D`, ~18-21% duplicate frames) 23.976->29.97 pulldown; `b-Gt83Ve1S0` (European PAL series) stays native `25.00 fps` (`3.9%` dupes); `kFk3cAn06Jc` stays native `23.976 fps`.

#### B-Roll & Visual Inserts
- **A-Roll to B-Roll Ratio:** **0:100** (100% edited narrative movie/TV footage; zero studio A-roll, zero stock B-roll, zero external meme clips, zero screen recordings, zero UI pop-ups, zero subscribe-button animations).
- **Asset Entry/Exit Style:**
  - Source film clips enter/exit via **hard cuts (~98%)**, selective **0.20-0.40s linear micro-dissolves (~2%)**, and opening/closing **fades from/to black** **[superseded: 76.3% / 22.6%, 2026-12-09 study]**. No slides, directional wipes, whip-pans, scale pops, light leaks, or glitch transitions exist anywhere.
- **Selective Censorship Visual Overlays (10/10 Videos — Major Post-Production Signature):**
  - **Full-Frame Black-and-White Desaturation on Violence/Gore (10/10 videos):** Every single video converts bloody, violent, or corpse-heavy shots to pure monochrome (`chroma < 7 / 255`) for the exact duration of the graphic shot, cutting cleanly back to full color on the next non-graphic cut. Measured volume ranges from **5s (3 segments, 0.6%)** in low-gore drama (`o4LGkWO0JtY`) up to **89s (40 segments, 13.3%)** in `kFk3cAn06Jc` and **112s (41 segments, 11.9%)** in `ozGXHBgCL34` (channel median: **36.5s / 3.6% of runtime across 16 distinct B&W segments per video**).
  - **Localized Gaussian Spot-Blur (Observed in >= 4/10 videos):** Applied selectively over localized gore, wounds, corpses, or weapons when the editor keeps the shot in color (`lCD7leAyMYo` bloody face blur, `lzp2qvAGVBc` burning corpse spot-blur, `o4LGkWO0JtY` crime-scene body blur, `peGehvK_AaM` lower-left weapon/gore blur). Soft feathered oval/freeform mask with heavy Gaussian radius, zero pixelation/mosaic blocks.

#### On-Screen Typography & Motion Graphics
There are **no word-by-word captions, no full subtitles, no animated lower-third bars, no callout boxes, and no animated subscribe/like pop-ups** anywhere in the channel's post-production system. Instead, the channel operates a disciplined **4-element minimalist text system**:

1. **Intro Movie Title + Release Year (`10/10` videos):**
   - **Content format:** `Movie Title (YYYY)` (e.g., `City Of Blood (2025)`, `Below (2026)`, `Uncontained (2025)`, `The Dog Stars (2026)`).
   - **Typography:** Clean geometric/humanist **Bold Italic Sans-Serif** (Arial Bold Italic / Helvetica Bold Italic / Open Sans Bold Italic class), pure white `#FFFFFF`, Title Case.
   - **Size & Position:** Horizontally centered; vertically centered **inside the bottom 2.35:1 black letterbox bar** (`y_center = 93.8%` of 16:9 height; measured glyph height `22px` at 360p = `6.1%` frame height -> `~66px` box / `~46-48px` cap height at 1080p). In non-letterboxed `SnAufo-cIao`, placed at the same bottom-center anchor with subtle dark shadow.
   - **Timing & Animation:** Smooth linear opacity fade-in starting at **`0.44-0.67s`** (~0.4s ramp), static hold (~2.7-3.0s), smooth opacity fade-out completing at **`3.73-4.07s`** (total visible window `~3.4-3.6s`). Zero slide, scale, or kinetic motion.
2. **Spatially-Anchored Character Name Tags (`Verified across corpus — e.g. Phoebe, Bea, Joan, Denise, Greg, Ted, David, Hugo, Maggie, Yang, Tae`):**
   - **Purpose:** Identifies main/supporting characters on their first appearance — never repeats as ongoing captions.
   - **Typography:** Upright **SemiBold / Bold Sans-Serif** (Montserrat SemiBold / Inter Bold / Open Sans Bold class), Title Case, pure white `#FFFFFF` fill with a crisp **dark outline + soft black outer drop-shadow** (`~2-3px` at 360p -> `~6-9px` at 1080p) so text floats cleanly over bright or dark footage with zero background box/pill.
   - **Size:** Measured glyph height `20-21px` at 360p (**`5.6-5.8%`** of frame height -> `~60-63px` at 1080p).
   - **Placement:** **Spatially positioned near or directly over the specific character's torso/shoulder/lower face** — NOT fixed to a single bottom-center subtitle line. When two characters share a frame (`Phoebe` + `Bea`, `Denise` + `Greg`), both labels appear in distinct `(x, y)` coordinates anchored to each person.
   - **Animation & Timing:** **Staggered smooth opacity fade-in (`~0.20-0.30s`)** synced precisely to the millisecond the narrator speaks each character's name (confirmed frame-by-frame in `b-Gt83Ve1S0`: `Bea` appears at `1.70s`, `Phoebe` appears at `2.05s`; in `peGehvK_AaM @15.0s`: `Denise` is at 100% while `Greg` is mid-fade). Exits cleanly on the outgoing shot cut or rapid ~0.25s fade-out.
3. **Corner Copyright Watermark (`10/10` videos):**
   - **Text:** `© Movie Recaps`
   - **Typography:** Classic **Regular Serif** (Georgia / Times class), low-opacity light grey/white (**~15-22% opacity**), no box or stroke.
   - **Position:** Bottom-right corner of the **active picture area**, sitting flush just above the bottom letterbox bar (~2% inset from right edge; `x ≈ 82-98%`, `y ≈ 82-87%` on 2.35:1 videos; `y ≈ 93-97%` on 16:9 videos).
   - **Onset behavior:** Consistently absent during the opening hook (verified visually absent at `0-60s` across sampled videos, appearing after the first ~1-2 minutes, e.g., between `60-75s` in `lCD7leAyMYo` and `75-90s` in `o4LGkWO0JtY`) and remains persistent until the cut to the black outro end card.
4. **Outro End-Screen Card (`10/10` videos — Literally Identical Pre-Rendered Asset):**
   - **Duration:** **`9.40s`** (`9.38-9.46s` across all 10 videos).
   - **Canvas:** Pure solid `#000000` black. Zero graphics, zero video boxes drawn into the file, zero borders, zero background motion.
   - **Top Line:** `THANKS FOR WATCHING` — ALL-CAPS **Regular-weight classic serif** (Georgia / Times New Roman / Cambria), pure white `#FFFFFF`, centered horizontally (`w = 79.1%` of frame width), `y_center = 16.8%`, height `8.3%` of frame (`30px` @360p -> `90px` @1080p).
   - **Bottom Line:** `SUBSCRIBE FOR MORE` — ALL-CAPS **Bold-weight sibling serif**, pure white `#FFFFFF`, centered horizontally (`w = 71.6%` of frame width), `y_center = 82.6%`, height `8.3%` of frame (`30px` @360p -> `90px` @1080p).
   - **Center Safe Zone:** `y = 21%` to `y = 78%` (**57.5% of frame height**) left 100% empty `#000000` for YouTube's native 2-video + circular subscribe end-screen overlays.

#### Color Grading & Lighting
- **No Global Channel LUT / Preserves Native Film Grade:**
  - Across the 10 videos, color temperature (`R - B`) spans from cold winter blue **`-10.20`** (`lCD7leAyMYo`) to warm sepia/daylight **`+13.96`** (`ozGXHBgCL34`) and **`+12.20`** (`b-Gt83Ve1S0`), while green tint (`G - (R+B)/2`) spans **`-0.48`** (`kFk3cAn06Jc`) to **`+12.57`** (`D3tG1bOAKag` maritime teal-green). This wide dispersion proves the channel does **not** force a uniform global LUT or color shift onto movies.
- **Overall Luminance & Contrast Profile:**
  - Low-key cinematic baseline inherited from thriller/sci-fi/horror source material: **median active-frame `luma_mean = 50.5`** (range `35.1-64.5`), shadow floor `p5 = 5.8-15.1` (median `11.8`), highlight `p95 = 88.7-139.2` (median `119.7`), dynamic range `p95 - p5 = 82.9-125.6` (median `106.5`).
  - Saturation stays restrained/naturalistic: **`sat_mean = 0.215-0.439`** (median **0.353**), `sat_p90 = 0.424-0.710`.
- **Vignettes & Film Grain:**
  - **Vignette ratio (corner/center luma):** Median **0.87** (range `0.65-0.92`). No artificial heavy post-production vignette is added (most videos sit at `0.81-0.92`, matching standard cinema lens falloff; lower `0.65` readings in `b-Gt83Ve1S0` and `o4LGkWO0JtY` reflect dark indoor/interrogation source cinematography).
  - **Film grain:** No artificial grain overlay is applied; fine native grain is largely smoothed by YouTube's 360p H.264 transcode.
- **Deliberate Color Override Exception:** Only the selective **0%-saturation B&W desaturation** applied to graphic violence/gore segments (`10/10` videos).

#### Audio & Sound Design
Forensic DSP + Mid/Side separation + direct listening revealed an extraordinarily standardized, industrial-grade audio pipeline locked identically across the entire channel:

- **Audio Track Architecture (Strictly 2 Stems — 0% Original Movie Audio):**
  1. **Stem 1 — Solo Male Narrator Voiceover (Dead-Center Mono):** Occupies **62.0-64.8%** active speech duty cycle across every video. Edited tightly to remove all long silences: **21.7-25.9** micro-pauses per minute, median pause **`0.48-0.50s`**, absolute maximum pause **`0.73-0.90s`** across all 10 videos (zero silent gaps `>= 1.0s`).
  2. **Stem 2 — Single Shared Looping Dark-Ambient Music Bed (Subtle Stereo):** Cross-video Side-channel `(L-R)` envelope correlation across **all 45/45 video pairs** is **`r = 0.874-0.957` at `lag = 0.00s`**. Every single video uses the **exact same dark-ambient / minimalist cinematic synth-pad drone track**, anchored at `t = 0.00s` on Track A2 and looped continuously for the entire video duration (measured loop period: **`316.1s` / `5m 16s`**, with internal 8-bar harmonic phrase cycles every **`23.4s`** -> **`~82 BPM` / `41 BPM` half-time** non-percussive pulse, repeating in `93.7s` / `187.3s` macro-sections).
  3. **Original Film Audio (Dialogue, Foley, Film Score):** **~0% retained**: none in 8 of the 9 videos checked, one 0.55 s line in the ninth. [corrected 2026-12-10: one exception found, `peGehvK_AaM` 167.9–168.45 s, a 0.55 s actor line ("What the hell was that?") with a scream at ~166.5 s; heard twice by Gemini, side channel +9 dB peak there (`niches/movie-recaps/research/2026-12-10-gemini-youtube-check/`). 8 other videos checked: none heard; `o4LGkWO0JtY` not checked]
     *Original claim: 0% retained across all 10 videos.* Completely muted to eliminate Content ID audio claims and keep narrator intelligibility at 100%.
- **Music Genre, BPM & Energy Shifts:**
  - **Genre:** Dark ambient / brooding low-key cinematic synth pad & sub-bass drone with soft atmospheric shimmer. Zero drums, zero percussion, zero melodic lead hooks, zero tempo ramps.
  - **Spectral Carving of the BGM Bed (Measured on Isolated Pause Segments Across 10/10 Videos):** Naturally or EQ-scooped out of the vocal presence band: **`38.6-47.1%`** sub-bass (`20-100 Hz`), **`9.4-11.3%`** bass (`100-250 Hz`), **`30.8-41.8%`** soft high air (`3-10 kHz`), and only **`2.3-3.4%`** in the critical vocal midrange (`800-3,000 Hz`).
  - **Energy Shifts:** **Zero energy shifts across the entire runtime.** Quarter-by-quarter Side-channel BGM level across Q1, Q2, Q3, and Q4 varies by less than **`±0.15 dB`** (`-46.11` to `-46.39 dB` across all 9 standard-gain videos!). No climax music swap, no tension track swap, no BPM change.
- **Mastering Chain, Loudness & Ducking Levels:**
  - **Integrated Loudness:** **`-17.8` to `-18.0 LUFS`** in **9/10 videos** (1 outlier, `b-Gt83Ve1S0`, sits exactly 6 dB lower at `-23.9 LUFS` with identical ratios and dynamics).
  - **Loudness Range (LRA):** **`1.6-1.7 LU`** across **10/10 videos** — ultra-compressed, flat, broadcast-consistent dynamics (`crest factor = 14.3-15.5 dB`).
  - **True Peak Ceiling:** Hard-limited at **`-5.8` to `-6.0 dBFS`** in **9/10 videos** (`-10.5 dBFS` on the -6 dB outlier).
  - **Voice-to-BGM Ratio & Ducking:**
    - Active speech Mid RMS: **`-18.9 to -19.0 dBFS`** (9/10 videos).
    - Pause-gap BGM Mid RMS: **`-42.9 to -43.2 dBFS`** (9/10 videos).
    - **Voice-over-Bed Separation:** Rock-steady **`+23.8 to +24.5 dB`** (median **`+24.2 dB`**) across **10/10 videos**!
    - **Dynamic Sidechain Ducking:** Virtually **none** — Side-channel BGM lifts by only **`+0.42 to +0.59 dB`** during narrator pauses (10/10 videos), reflecting gentle master-bus glue compression release rather than aggressive sidechain pumping. The bed is simply set statically ~24 dB under the voice.
    - **Stereo Width:** Overall `L/R correlation = 0.9941-0.9951` (`Side/Mid = -24.6 to -25.1 dB`), giving a tightly focused mono narrator resting on a whisper-quiet wide ambient floor.
- **Sound Effects (SFX) Paired with Visual Cuts:**
  - **Zero editorial SFX across 10/10 videos:** No whooshes, no risers, no bass drops/booms, no hits/impacts, no clicks, no pops, no typewriter ticks, no camera shutters.
  - Side-channel transient spikes: **`0.00/min`** in **7/10 videos** (and `0.07-0.14/min` = 1-2 incidental samples in the remaining 3). Apparent low-frequency peaks (`13-17/min`) occur purely from narrator baritone plosives with random-chance visual-cut alignment (`6.7-10.8%` within `±250ms`), confirming zero SFX cut-syncing.
- **Canned Outro Audio Asset (`10/10` videos):**
  - Cross-correlation of the final **`9.40s`** audio across all 10 videos yields **`r = 0.945-0.998` at `lag = 0.00s`**. Every video drops in the exact same pre-recorded audio+video outro block: narrator CTA finishes ~4.0s before EOF, leaving the `-43 dBFS` dark ambient drone to play solo and fade out over the final ~4 seconds.

---


**Continued in [movierecaps-visual-audit-2.md](movierecaps-visual-audit-2.md):** §2 thumbnail design system, §3 signature rules and anti-patterns, Appendices A–D.
