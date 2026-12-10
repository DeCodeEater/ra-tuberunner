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

### 2. Thumbnail Design System

#### Composition & Grid Layout
Every thumbnail (`10/10`) is engineered to look like a **theatrical movie keyframe or streaming-platform hero banner** rather than a conventional YouTube graphic thumbnail. The corpus divides cleanly into **two composition archetypes**:

1. **Archetype A — Character-Anchored Foreground vs. Environmental Threat/Scale (`7/10` thumbnails: `#01, #02, #03, #06, #07, #08, #10`):**
   - **Center-Weighted Protagonist (`3/10` — `#02, #03, #06`):** Single protagonist placed dead-center on the vertical midline (chest-up in `#02, #06`; full-body walking straight toward camera in `#03`), framed symmetrically by overwhelming threat/context (`#02` massive peasant army filling upper two-thirds; `#03` yellow plane on left third + skeletons on lower-right third; `#06` symmetrical looming FBI guards on far-left and far-right thirds).
   - **Foreground Witness (Back-Turned / Prone) + Asymmetric Threat (`3/10` — `#01, #07, #08`):** Small, vulnerable human subject anchored in the lower-right/bottom-center foreground (`#01` two toddlers sitting on rugs looking forward; `#07` prone dirty survivor stretched horizontally across the bottom 35%; `#08` boy kneeling in a small boat at bottom-right third), creating a direct leading line into the gigantic anomaly dominating the middle/upper two-thirds (`#01` 5 zombies lining the floor-to-ceiling glass wall; `#07` diagonal mossy log + blurred sprinting predator overhead; `#08` massive 22°-tilted sinking house filling the left/center two-thirds).
   - **Rule-of-Thirds Dual Standoff (`1/10` — `#10`):** Accuser positioned on the left vertical third (`x ≈ 28%`), target on the right vertical third (`x ≈ 77%`), bridged across dead center by a rigid horizontal pointing arm/finger that forms an unmistakable visual vector.
2. **Archetype B — High-Angle Isometric / Aerial Scale Spectacle (`3/10` thumbnails: `#04, #05, #09`):**
   - **No close-up human face.** Uses a 35°-45° elevated bird's-eye angle showing an immediately readable macro-catastrophe: `#04` giant geometric glass dome centered in a dense city with three diagonal black smoke plumes cutting toward upper-right; `#05` diagonal sheer cliff cutting cleanly across a suburban street with a yellow school bus teetering off the upper-right precipice (`x ≈ 68%`); `#09` vast marina crowded with hundreds of boats leading the eye to a colossal cruise ship draped with a red `CUARENTENA` banner at the upper-right rule-of-thirds intersection (`x ≈ 70%, y ≈ 35%`).
- **Subject Scale:** Never extreme facial close-ups (0/10). Human subjects are framed **chest-up / waist-up (`#02, #06, #10`)**, **full-body / seated-body (`#01, #03, #08`)**, or **prone torso-and-head (`#07`)** so the surrounding world and threat remain legible even at 160px mobile feed width.
- **Visual Hierarchy (1st -> 2nd -> 3rd Eye Path):**
  - **1st hit (0.0-0.2s):** Single highest-luminance or highest-chroma focal anchor (`#03` bright yellow hazmat suit; `#05` yellow teetering bus + sheer cliff drop; `#06` brightly lit young face + red chest clips; `#08` bright yellow/white tilted house against bright clouds; `#10` vivid crimson gown + pointing arm; `#04` bright glowing faceted glass dome + dark smoke plumes).
  - **2nd hit (0.2-0.5s):** Immediate threat, scale contrast, or anomaly opposing the anchor (`#01` 5 zombies behind glass; `#02` endless peasant army behind protagonist; `#03` yellow plane on street + foreground skulls; `#06` dark looming `FBI` officers + vintage chrome mic; `#07` dark motion-blurred predator above log; `#08` tiny boy in foreground boat; `#09` `CUARENTENA` banner on ship; `#10` cult uniform/headband + accusing finger).
  - **3rd hit (0.5s+):** Contextual environmental textures that confirm setting/genre (`#01` sunlit pine woods + cracked glass; `#03` empty urban canyon; `#05` dollhouse-sliced suburban homes + giant prehistoric jungle tree trunk in mist; `#09` hundreds of distant ships across the horizon).
- **Canvas & Aspect Ratio:** **9/10** thumbnails are full-bleed `1280x720` (`16:9`, zero black bars, zero borders). Only `#01` (`lCD7leAyMYo`) is `640x480` with `60px` top/bottom black bars (YouTube `hqdefault` 4:3 fallback where no 1280x720 `maxresdefault` was available).

#### Subject & Cutout Treatment
- **Zero Sticker Cutouts (0/10):** No hard-masked subject cutouts, no white/neon strokes, no outer glows, no artificial Photoshop drop shadows behind people, no pasted-on floating heads. Every subject is **optically integrated into a single cohesive photorealistic scene** with matching directional lighting, lens focus, and ground shadows.
- **Facial Expressions:** Restrained, grounded, cinema-naturalistic tension — **zero YouTuber "shocked O-mouth", zero exaggerated screaming, zero smiling/winking**:
  - Tense/stoic furrow (`#02` furrowed brow, grim closed mouth; `#06` guarded sidelong distrust; `#10` stunned/defiant parted-lips confrontation).
  - Obscured, eyes-closed, or back-turned (`#01` & `#08` completely back-turned; `#03` grim bearded face dimly seen looking down inside hazmat visor; `#07` eyes tightly shut playing dead/hiding).
- **Eye-Line Direction:** **0/10 direct eye contact with the camera.** Every visible human looks off-camera (`#02` upper-left, `#06` hard right, `#03` downward), into the threat/scene away from the viewer (`#01, #08`), directly at another character in profile (`#10`), or has eyes shut (`#07`). This reinforces a voyeuristic "caught inside a movie scene" illusion.
- **Skin & Subject Retouching Style:**
  - **High micro-contrast / HDR local clarity** rather than beauty smoothing: grit, mud, sweat, stubble, scratches, woven wool fibers, moss, and wrinkled fabric are aggressively sharpened (`#02` cheek scar & rough wool; `#03` black grime smeared on yellow hazmat fabric; `#06` crisp pore/hair detail; `#07` smeared mud and blood on forearm & face).
  - Subtle **exposure lifting on subjects** compared to source film frames (e.g., `#07` survivor lifted ~2x brighter than the dark source frame at `@533s` so his face/arm separate crisply from dark soil).

#### Background & Depth
- **Background Style:** **100% environmental/cinematic worlds** (0/10 solid color backdrops, 0/10 custom graphic gradients, 0/10 studio lighting voids). Every background tells half the story (pine forest with zombies, medieval valley with army, ruined urban skyscraper canyon, sunlit city around a dome, prehistoric misty jungle gorge, cinderblock interrogation room, dark mossy woods, open stormy ocean, packed harbor, sterile cult hall).
- **Provenance / Scene Manipulation System (Verified via Video-Frame Matching Across All 10 Videos):**
  The channel uses a **3-tier photorealistic thumbnail production pipeline**, all unified to look like seamless cinema frames:
  1. **Tier 1 — Enhanced Direct Film / Publicity Still (`2/10`: `#04`, `#10`):** Exact shot from the film/publicity kit (`#04` matches video frame `@893s` dome+smoke exactly), expanded/cropped to full `16:9` (removing 2.35 bars), boosted heavily in luminance (+85% vs film), HDR clarity, and targeted accent color saturation.
  2. **Tier 2 — Film Scene + AI/Photoshop Danger Re-Staging (`4/10`: `#06`, `#07`, `#08`, `#09`):** Anchored on a real actor/shot/moment from the film (`#07` matches `@533s` prone log pose; `#08` matches `@32s` floating clapboard house; `#06` matches `@282s` actor + striped shirt/tie + vintage mic; `#09` matches `@47s` boat-filled sea), then aggressively re-composited or AI-reimagined to inject instant danger and readability (adding the sprinting motion-blurred beast in `#07`; tilting the house 22° into dark ocean with crisp foreground boat in `#08`; adding red polygraph clips and two looming `FBI` agents in `#06`; adding the massive sunlit `CUARENTENA` cruise ship in `#09`).
  3. **Tier 3 — 100% AI-Generated Hyper-Literal Concept Still (`4/10`: `#01`, `#02`, `#03`, `#05`):** Entirely synthesized photorealistic film-still scenes depicting the hook's core visual anomaly when the actual movie lacks a single high-contrast daylight shot summarizing the premise (`#01` sunlit pine forest vs winter-snow film; `#03` bright yellow hazmat + yellow street Cessna + skeletons vs dark green bush-airstrip film; `#05` dollhouse-sliced neighborhood perched on a sheer prehistoric cliff with teetering school bus; `#02` heroic medieval protagonist before a million-strong hillside army).
- **Foreground-to-Background Separation Techniques (All Optical, Never Graphic):**
  1. **Shallow depth-of-field bokeh** (`#02, #03, #06, #10`) softening distant crowds/buildings behind crisp foreground subjects.
  2. **Directional motion blur contrast** (`#07` razor-sharp static log/man vs extreme horizontal streak-blur on background beast; `#05` motion-blurred running residents vs sharp cliff/bus).
  3. **Atmospheric haze / aerial perspective** (`#02` misty valley army, `#05` misty jungle chasm below cliff, `#08` pale overcast coastal fog, `#09` bright blown-out horizon haze).
  4. **Luminance silhouette / backlighting** (`#01` bright forest window silhouetting dark foreground kids + dark window mullions; `#06` blown-out `#F5FAFC` interrogation window behind dark-navy FBI uniform; `#08` bright `#E8E9DA` sky framing the dark tilted roofline).
  5. **Chromatic isolation** (`#03` `#E1B631` yellow suit against cool `#728185` grey city; `#10` `#B01C22` crimson gown against `#728D9C` steel-teal hall).

#### Color Palette & Contrast
- **Master Channel Palette Architecture ("Cool Desaturated Cinematic Base + One High-Chroma Focal Anchor"):**
  - **Luminance Boost vs. Video Footage:** Thumbnails run **~2.1x brighter** than the actual videos (thumbnail `luma_mean` median **107.5**, range **75.3-151.5** vs. video `luma_mean` median **50.5**). Even bleak horror titles (`#07` video luma `35.1`) are lifted to `75.3` so dark scenes never turn muddy in YouTube dark mode.
  - **Contrast Ratios (WCAG Relative Luminance P95/P05):** High theatrical punch across all 10 thumbnails — median **`15.05:1`**, range **`7.99:1` to `20.19:1`** (`8/10` exceed `13.4:1`). RMS luminance contrast (`luma_std`) spans `49.3-79.2` (median `62.7`).
  - **Cool Environmental Base (`7/10` cool-biased `R - B < 0`, median `-4.65`):**
    - Deep shadows / charcoal teal: `#070A08`, `#071613`, `#152428`, `#172D3B`, `#1E2728`
    - Slate / overcast steel / muted sage: `#3B4644`, `#425954`, `#4B5E64`, `#5F7279`, `#728185`, `#80979E`
    - Overcast highlights / misty whites: `#C3C9C0`, `#D8DAE0`, `#E8E9DA`, `#F0F2F7`, `#F5FAFC`
  - **Single-Hue Saturated Focal Accents (used sparingly — `0.5-9.5%` of pixels at `sat > 0.65`):**
    - **Hazard Yellow / Warm Ochre (`3/10` — `#03, #05, #08`):** `#E1B631`, `#C19C29`, `#B38D12`, `#D39542` (hazmat suit, Cessna, school bus, tilted house lower siding)
    - **Signal / Crimson Red (`3/10` — `#06, #09, #10`):** `#D8393A`, `#B01C22`, `#A93433`, `#811318`, `#84291F` (evening gown, headband, polygraph alligator clips, `CUARENTENA` banner)
    - **Glacial / Glass Cyan-Teal (`2/10` — `#04, #08`):** `#0B6F8A`, `#17839D`, `#23788D`, `#08486D` (crystal dome, deep ocean water)
    - **Moss / Forest Emerald (`2/10` — `#02, #07`):** `#197248`, `#1F6862`, `#414832` (mossy log, medieval foliage)
- **Rim-Lighting & Vignetting:**
  - **Rim lighting:** Strictly **naturalistic/diegetic** (cool overcast sky/window edge light `#D8DAE0` / `#F5FAFC` in `#02, #03, #06, #10`; warm natural sunlight rim `#F4ECCA` in `#04, #05`). **Zero colored neon/cyan/magenta studio rim-light fakes (0/10).**
  - **Vignetting:** Minimal to none (`corner/center luma` median **`0.92`**, range `0.66-1.47` excluding `#01`'s 4:3 black bars). Bright skies and bright edges are frequently left open (`corner/center >= 0.99` in `#02, #06, #08, #09`) to maximize mobile feed brightness.

#### Thumbnail Typography & Graphic Elements
- **Overlaid Graphic Typography:** **0 words across 10/10 thumbnails (100% strictly text-free).**
  - Font styles: N/A (no overlaid fonts).
  - Max overlaid word count: **0**.
  - Text effects (3D extrusion, heavy stroke, gradients, glow): **None (0/10)**.
- **Diegetic In-World Text Exception (`3/10` thumbnails — `#06, #09, #10`):**
  - Only natural, in-scene physical lettering that belongs to the photographed/generated world is permitted: `FBI` stenciled on officers' jackets (`#06`), distressed red hand-painted `CUARENTENA` stretched across the cruise ship hull (`#09`), and an out-of-focus neon sign `AT...` on the rear wall (`#10`). All diegetic text obeys scene perspective, lighting, and depth of field.
- **Recurring Graphic Elements:** **Zero (0/10).** No arrows, no red circles, no highlight rings, no emojis, no channel logo/badge, no progress bars, no split-screen divider lines, no UI screenshots, no reaction bubbles.

---

### 3. Signature Rules & Visual Anti-Patterns

#### Signature Rules (Verified in >= 75% of Inspected Files)

**Video Editing & Post-Production (>= 8/10 to 10/10 Videos):**
1. **100% Movie Footage / 0% A-Roll (`10/10` — 100%):** Full-canvas narrative movie/TV clips from `0:00` to the outro end card.
2. **Sub-2-Second Median Shot Rhythm (`10/10` — 100%):** Median shot length `1.33-1.67s`, mean `1.46-2.05s`, `29.3-41.1 cuts/min`, with `93-95%` of all shots `< 3.0s` and `~99%+` of real shots strictly `< 5.0s`.
3. **Hard-Cut Dominance (`10/10` — 100%):** `87-100%` (median `98%`) crisp 1-frame hard cuts; micro cross-dissolves (`0.20-0.40s`) used only sparingly (`0-13%`) as scene bridges. **[superseded: 76.3% / 22.6%, 2026-12-09 study]**
4. **High-Frequency Same-Scene Jump Trims (`10/10` — 100%):** `22-67%` (median `38%`) of cuts are same-scene trims condensing dialogue/action and preventing continuous clips from crossing Content ID duration thresholds. **[superseded: ~6% same-angle cuts, 2026-12-09 study]**
5. **Cold Open with Bottom-Bar Movie Title + Year (`10/10` — 100%):** Starts from `#000000` black fade-in (`0.3-1.5s`) with `Movie Title (YYYY)` in centered Bold Italic white sans-serif inside the bottom letterbox bar (`y ≈ 94%`), fading in around `0.5s` and fading out around `4.0s`.
6. **Zero Artificial Zooms / Zero Horizontal Flip / Native `1.00x` Speed (`10/10` — 100%):** `0` punch-in jump zooms, `0` artificial Ken Burns zoom keyframes, `0` global mirroring, and native `1.00x` playback speed.
7. **Native CinemaScope `2.35:1` Letterboxing Preserved (`8/10` — 80%; `9/10` letterboxed including `2.16:1`):** Original scope framing kept intact with pure `#000000` top/bottom bars rather than cropping or zooming to fill 16:9.
8. **Selective Full-Frame B&W Desaturation for Violence/Gore (`10/10` — 100%):** Graphic shots drop cleanly to `0%` saturation (`3-41` segments, `5-112s` per video), cutting straight back to color on safe shots.
9. **Delayed Low-Opacity Corner Watermark (`10/10` — 100%):** `© Movie Recaps` in `~15-22%` opacity regular serif anchored bottom-right inside the active frame, withheld during the opening hook (~first 1-2 minutes) and kept on until the outro end card.
10. **Identical Pre-Rendered `9.40s` Black Outro End Card (`10/10` — 100%):** Solid `#000000` frame, `THANKS FOR WATCHING` (top regular serif ALL-CAPS) + `SUBSCRIBE FOR MORE` (bottom bold serif ALL-CAPS), empty middle `57.5%` safe zone, paired with the identical pre-recorded audio CTA (`r = 0.945-0.998`). (8/10 fade the final film clip to black into it.)
11. **Stripped Original Movie Audio (`10/10` — 100%):** Zero original film dialogue, foley, or movie soundtrack leaks into the mix. **[corrected: one 0.55 s exception in `peGehvK_AaM`, see Audio §3]**
12. **Single Shared Continuous Dark-Ambient Drone Bed at `-24 dB` Static Separation (`10/10` — 100%):** Identical looping non-percussive dark-ambient synth pad (`r = 0.87-0.96` across all 45/45 video pairs at `lag = 0.00s`, `316.1s` loop) sitting statically `-24.2 dB` below voice (`~-43.1 dBFS` vs `-18.9 dBFS` VO) with negligible sidechain lift (`+0.4-0.6 dB`) and zero energy shifts across acts.
13. **Brick-Wall Flat Mastering & Tight Voice Cadence (`9/10` — 90% exact LUFS; `10/10` — 100% LRA & pause rules):** `-17.8` to `-18.0 LUFS`, `LRA = 1.6-1.7 LU`, `-5.8` to `-6.0 dBFS` True Peak, `62-65%` speech duty cycle, median pause `0.48-0.50s`, zero pauses `>= 1.0s`.
14. **Faster Hook Pacing (`8/10` — 80%):** First 30 seconds cut faster than the overall video average (median `41.0` vs `36.8 cuts/min`).

**Thumbnail Design System (>= 8/10 to 10/10 Thumbnails):**
1. **Strictly Zero Overlaid Text (`10/10` — 100%):** No words, captions, numbers, or banners added in post (only occasional diegetic in-scene lettering).
2. **Strictly Zero Graphic Overlays or Cutout Effects (`10/10` — 100%):** No arrows, circles, borders, strokes, outer glows, sticker cutouts, emojis, or channel logos.
3. **Full-Bleed `1280x720` Photorealistic Cinema-Still Aesthetic (`9/10` — 90% full-bleed 16:9; `10/10` cinema-still look):** Looks like a single high-budget theatrical frame, never a graphic collage.
4. **Zero Camera Eye-Contact & Zero Exaggerated Expressions (`10/10` — 100%):** Subjects look off-camera, into the threat, are back-turned, have eyes closed, or are absent in aerial spectacle shots.
5. **High-Key Exposure Lift + High Theatrical Contrast (`9/10` — 90% `luma_mean >= 88`; `8/10` — 80% WCAG contrast `>= 13.4:1`):** Thumbnails are lifted ~2.1x brighter than the dark video footage (`luma_mean` median `107.5`, WCAG P95/P05 median `15.05:1`) with crisp micro-contrast/clarity.
6. **Cool/Neutral Desaturated Base + Single Saturated Focal Accent (`8/10` — 80%):** Overcast slate/teal/charcoal environment anchored by one punchy focal color (hazard yellow `#E1B631`, crimson red `#B01C22`, cyan glass `#0B6F8A`, or rich moss green `#197248`).
7. **Optical-Only Depth Separation (`10/10` — 100%):** Separation achieved purely through bokeh, motion-blur contrast, atmospheric haze, backlighting, and scale contrast.
8. **Single-Frame Visual Anomaly / Asymmetric Danger (`10/10` — 100%):** Every thumbnail visually depicts an impossible catastrophe or extreme power asymmetry readable in `< 0.5s` at mobile scale.

#### Anti-Patterns (Techniques, Transitions, Colors, & Layouts This Creator *Never* Uses — 0/10)

**Editing & Motion Anti-Patterns:**
- **Never** uses an on-camera host, A-roll talking head, or facecam overlay.
- **Never** uses a branded channel intro logo animation, bumper, or cold-open "subscribe" ask.
- **Never** uses punch-in/punch-out jump zooms, artificial Ken Burns slow zooms, or digital camera-shake presets.
- **Never** uses whip-pans, zoom-blur transitions, glitch transitions, light leaks, film burns, directional slides/wipes, or slow `>= 1.0s` dissolves.
- **Never** uses word-by-word captions, TikTok/Alex Hormozi-style animated subtitles, yellow/green keyword highlights, lower-third rectangular bars, or callout boxes.
- **Never** uses animated subscribe/bell/like pop-up overlays during the video.
- **Never** uses stock B-roll, memes, reaction GIFs, green-screen inserts, UI pop-ups, or screen recordings.
- **Never** uses blurred pillarbox/letterbox sidebars to pad aspect ratios (always pure `#000000`).
- **Never** uses pixelated mosaic censoring (always full-frame B&W desaturation or soft feathered Gaussian spot-blur).
- **Never** globally flips/mirrors footage horizontally or applies noticeable global speed-ups (`1.1x-1.25x`).
- **Never** retains original movie dialogue, film foley, or original movie soundtrack. **[corrected: almost never; one 0.55 s line in `peGehvK_AaM`]**
- **Never** uses editorial sound effects (zero whooshes, risers, bass booms, impacts, clicks, pops, or cut-synced SFX).
- **Never** uses percussive/upbeat/hip-hop/trailer-braam background music, track-switching between acts, or aggressive sidechain ducking/pumping.
- **Never** leaves dead silence (`>= 1.0s` gaps) in the narration track.

**Thumbnail Anti-Patterns:**
- **Never** adds overlaid text of any kind (0 words, no "100% IMPOSSIBLE", no "EXPLAINED", no timestamps).
- **Never** uses red arrows, glowing circles, dashed outlines, magnifying-glass zoom callouts, or VS split-screen divider bars.
- **Never** uses cutout subjects with white/colored strokes, neon outer glows, or fake Photoshop drop shadows.
- **Never** uses extreme facial close-ups, direct-to-camera eye contact, shocked O-mouths, raised eyebrows, or artificial smile/scream composites.
- **Never** uses neon/cyberpunk magenta/lime/electric-purple rim-lighting, artificial radial burst backgrounds, or flat gradient studio backdrops.
- **Never** embeds the channel logo, "RECAP" badges, or graphic borders/frames around the thumbnail.

---

### Appendix A: Machine-Actionable Production Spec for Claude Code

Use these exact parameters to replicate or adapt this visual and audio post-production system programmatically (FFmpeg / Python / NLE templates):

> **[superseded]** The `shot_duration_s` ceilings, `same_scene_jump_trim_share` and `transitions` shares below predate the 2026-12-09 study. Use the playbook's visual-editing.md §2.1–2.2 instead.

```yaml
video_master:
  canvas: "1920x1080"                # 16:9 container (preserve source scope bars as pure #000000)
  fps: 29.97                         # Or match native 23.976 / 25.00; no optical flow, 1.00x speed
  active_aspect_default: "2.35:1"    # 132px top & bottom #000000 bars at 1080p (12.22% each)
  a_roll_ratio: 0.0
  horizontal_flip: false
  artificial_zoom_keyframes: false
  global_lut: false                  # Preserve native movie color grade

pacing_and_cuts:
  target_cuts_per_min:
    hook_0_30s: [40, 48]             # Fastest density
    body_q1_q3: [35, 39]
    climax_75_95pct: [37, 42]
  shot_duration_s:
    median: 1.50
    target_band_p25_p75: [1.00, 2.00]
    soft_max: 3.50
    hard_ceiling: 4.50               # Strictly < 5.0s continuous source clip
  same_scene_jump_trim_share: 0.38   # Trim >= 1.0s out when condensing continuous source shots
  transitions:
    hard_cut_share: 0.96
    micro_dissolve_share: 0.03       # 0.25-0.35s linear crossfade (8-10 frames @30fps)
    fade_black:
      intro_fade_in_s: 0.75
      pre_outro_fade_out_s: 0.50

censorship_fx:
  graphic_violence_full_shot:
    filter: "hue=s=0"                # Instant 0% saturation monochrome on cut boundaries
  localized_gore_in_color_shot:
    filter: "feathered_oval_gaussian_blur"  # Never mosaic/pixelate

on_screen_typography_1080p:
  intro_movie_title:
    format: "{Movie Title} ({Year})"
    font_class: "Bold Italic Sans-Serif (Arial/Helvetica/Open Sans Bold Italic)"
    color: "#FFFFFF"
    font_size_px: 54                 # ~6.1% frame height total glyph box
    position: "x=center, y=93.8% (centered inside bottom 2.35:1 black bar)"
    timing_s: { fade_in_start: 0.50, fade_in_dur: 0.40, hold_until: 3.60, fade_out_dur: 0.40 }
  character_name_tag:
    format: "{FirstName}"            # Title Case, single name, first appearance only
    font_class: "SemiBold/Bold Upright Sans-Serif (Montserrat/Inter/Open Sans Bold)"
    color: "#FFFFFF"
    outline_and_shadow: "2-3px #000000 stroke + soft black drop shadow (no box/pill)"
    font_size_px: 52                 # ~5.7% frame height glyph box
    position: "spatially anchored near subject torso/shoulder/chin; multi-tag staggered"
    animation: "0.25s opacity fade-in synced to spoken name; hard exit on shot cut"
  corner_watermark:
    text: "© Movie Recaps"
    font_class: "Regular Serif (Georgia/Times)"
    color: "#FFFFFF"
    opacity: 0.18
    position: "bottom-right inside active video, 2% right inset, 1% above bottom letterbox edge"
    onset_s: 75                      # Withheld during opening 1-2 minute hook
  outro_end_card:
    duration_s: 9.40                 # Pre-rendered fixed asset
    background: "#000000"
    top_text:
      content: "THANKS FOR WATCHING"
      font_class: "Regular Classic Serif (Georgia/Times New Roman)"
      casing: "UPPERCASE"
      color: "#FFFFFF"
      y_center_pct: 16.8
      height_pct: 8.3                # ~90px @1080p
    bottom_text:
      content: "SUBSCRIBE FOR MORE"
      font_class: "Bold Classic Serif (Georgia Bold/Times Bold)"
      casing: "UPPERCASE"
      color: "#FFFFFF"
      y_center_pct: 82.6
      height_pct: 8.3                # ~90px @1080p
    center_safe_zone_pct: [21.0, 78.0]  # Empty black for YouTube native end-screen cards

audio_master:
  original_movie_audio: "muted (0%)"
  editorial_sfx: "none (0 whooshes/risers/hits/clicks)"
  voiceover:
    channels: "center mono"
    speech_duty_cycle: 0.635
    inter_sentence_pause_s: { median: 0.49, max: 0.85 }
    rms_target_dbfs: -18.9
  background_music:
    genre: "dark ambient non-percussive cinematic synth drone"
    midrange_eq_scoop: "attenuate 800-3000Hz so <= 3% of bed energy sits in vocal band"
    loop_length_s: 316.1
    level_dbfs: -43.1                # Static -24.2 dB below narrator voice
    sidechain_ducking: "none (<= 0.5 dB bus glue release only)"
    energy_shifts: "none (flat +-0.15 dB across all 4 quarters)"
  master_bus:
    integrated_lufs: -17.9
    loudness_range_lu: 1.7
    true_peak_dbtp: -6.0             # Brick-wall limiter ceiling at -6.0 dBFS

thumbnail_spec:
  dimensions: "1280x720"             # Full-bleed 16:9, zero black bars
  overlaid_text_words: 0
  overlaid_graphics: "none"
  cutout_strokes_glows: "none"
  target_luma_mean: [95, 135]        # ~2x brighter than dark video frames
  target_wcag_contrast_p95_p05: [13.0, 20.0]
  color_strategy: "cool desaturated cinematic base (#152428 / #425954 / #728185) + 1 focal accent (#E1B631 yellow OR #B01C22 red OR #0B6F8A cyan)"
  provenance_options:
    - "Tier 1: High-drama film still expanded to 16:9 + exposure/clarity/accent boost"
    - "Tier 2: Film still/actor re-staged with added optical threat (motion-blurred beast, looming guards, tilted catastrophe)"
    - "Tier 3: Photorealistic AI-generated film-still visualizing the premise's single most impossible/asymmetric moment"
```

---

### Appendix B: Per-Video Quantitative Telemetry Matrix (All 10 MP4s)

| Video ID | Film (Intro Card) | Dur (s) | FPS | Aspect | Cuts/Min | Mean / Med Shot (s) | `<3s` Shots | Same-Scene Jumps | Hook `0-30s` c/m | B&W Gore (s / segs) | Vid Luma / Sat / R-B | LUFS / LRA / TP | VO-Bed / SideDuck | EndCard (s) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `lCD7leAyMYo` | *Uncontained (2025)* | 772.1 | 29.97 | 2.35 | 34.04 | 1.76 / 1.50 | 93.2% | 38.8% | 44.0 | 26s / 11 | 55.5 / 0.34 / -10.2 | -18.0 / 1.7 / -6.0 | +24.3 / +0.50 dB | 9.40 |
| `SnAufo-cIao` | *The Uprising (2026)* | 931.0 | 29.97 | 1.82 | 29.26 | 2.05 / 1.50 | 84.6% | 21.6% | 20.0 | 38s / 15 | 43.6 / 0.40 / +10.3 | -18.0 / 1.7 / -5.9 | +24.2 / +0.53 dB | 9.40 |
| `lzp2qvAGVBc` | *The Dog Stars (2026)* | 833.2 | 29.97 | 2.35 | 37.95 | 1.58 / 1.33 | 96.0% | 34.2% | 54.0 | 62s / 23 | 56.0 / 0.44 / +3.2 | -17.9 / 1.6 / -6.0 | +24.2 / +0.42 dB | 9.40 |
| `b-Gt83Ve1S0` | *City Of Blood (2025)* | 1743.4 | 25.00 | 2.35 | 38.13 | 1.57 / 1.50 | 95.4% | 43.5% | 34.0 | 51s / 25 | 62.3 / 0.35 / +12.2 | -23.9 / 1.7 / -10.5 | +24.5 / +0.50 dB | 9.38 |
| `peGehvK_AaM` | *The End of Oak Street (2026)* | 866.7 | 29.97 | 2.35 | 32.68 | 1.83 / 1.50 | 92.7% | 36.4% | 40.0 | 33s / 16 | 49.1 / 0.43 / +11.3 | -17.9 / 1.7 / -6.0 | +23.8 / +0.52 dB | 9.40 |
| `o4LGkWO0JtY` | *Unabomber (2026)* | 823.3 | 29.97 | 2.35 | 36.22 | 1.65 / 1.50 | 95.6% | 60.2% | 42.0 | 5s / 3 | 49.7 / 0.28 / +9.3 | -17.9 / 1.7 / -5.8 | +24.2 / +0.42 dB | 9.40 |
| `kFk3cAn06Jc` | *Year 10 (2024)* | 671.1 | 23.98 | 2.35 | 31.65 | 1.89 / 1.67 | 87.6% | 66.7% | 40.0 | 89s / 40 | 35.1 / 0.22 / -1.0 | -18.0 / 1.6 / -6.0 | +24.2 / +0.59 dB | 9.46 |
| `D3tG1bOAKag` | *Below (2026)* | 1693.2 | 29.97 | 2.16 | 39.12 | 1.53 / 1.33 | 96.6% | 32.4% | 56.0 | 35s / 16 | 64.5 / 0.39 / -2.3 | -17.9 / 1.7 / -6.0 | +24.2 / +0.46 dB | 9.40 |
| `ozGXHBgCL34` | *Apocalypse Z New World (2026)* | 938.2 | 29.97 | 2.35 | 41.06 | 1.46 / 1.33 | 94.6% | 29.3% | 48.0 | 112s / 41 | 51.3 / 0.36 / +14.0 | -17.8 / 1.7 / -6.0 | +24.3 / +0.49 dB | 9.40 |
| `iASeZzV67JI` | *Sacrifice (2025)* | 882.2 | 29.97 | 2.35 | 37.47 | 1.60 / 1.33 | 95.1% | 45.7% | 36.0 | 22s / 16 | 49.3 / 0.27 / -1.3 | -17.9 / 1.7 / -5.9 | +24.2 / +0.50 dB | 9.40 |
| **Channel Median** | **N = 10** | **874.5** | **29.97** | **2.35** | **36.84** | **1.62 / 1.50** | **94.9%** | **37.6%** | **41.0** | **36.5s / 16** | **50.5 / 0.35 / +6.3** | **-17.9 / 1.7 / -6.0** | **+24.2 / +0.50 dB** | **9.40** |

---

### Appendix C: Per-Thumbnail Forensic Matrix & Provenance Classification (All 10 JPGs)

| # | Video ID | Res | Provenance Tier | Archetype & Grid | Luma / RMS | WCAG P95/P05 | Sat / R-B | Dominant Base Hex | Focal Accent Hex | 1st -> 2nd -> 3rd Visual Hierarchy |
| :-: | :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- | :--- | :--- |
| 01 | `lCD7leAyMYo` | 640x480 (LB) | **Tier 3:** 100% AI Concept Still | A: Foreground back-turned kids + wide window threat | 88.3 / 79.2 | 17.09 | 0.26 / -3.8 | `#22322B`, `#738271`, `#94A69C`, `#E8F4EF` | None (high-contrast silhouette) | 1. Bright backlit glass wall & 2 small kids -> 2. 5 blue-grey zombies outside glass -> 3. Woven rugs & pine woods |
| 02 | `SnAufo-cIao` | 1280x720 | **Tier 3:** AI Character/Army Key Art | A: Dead-center chest-up hero + vast uphill horde | 100.7 / 49.3 | 7.99 | 0.38 / -8.9 | `#1A4342`, `#425954`, `#66756C`, `#938872` | `#1F6862`, `#7F4921` | 1. Center bearded face (off-camera gaze) -> 2. Vast medieval peasant horde across hill -> 3. Armed foreground pursuers & lake |
| 03 | `lzp2qvAGVBc` | 1280x720 | **Tier 3:** 100% AI Concept Still | A: Dead-center full-body yellow suit + left plane / right skulls | 119.6 / 61.3 | 13.44 | 0.34 / -1.9 | `#243B32`, `#515E50`, `#728185`, `#9DA5AE` | `#E1B631`, `#C19C29`, `#B38D12` | 1. Bright yellow hazmat walker -> 2. Yellow Cessna on city street -> 3. Foreground skulls/skeletons & urban ruins |
| 04 | `b-Gt83Ve1S0` | 1280x720 | **Tier 1:** Enhanced Film Still (`@893s`) | B: 45° aerial centered glass mega-dome + diagonal smoke | 115.8 / 66.4 | 15.36 | 0.32 / +3.2 | `#152428`, `#3B4644`, `#93927F`, `#F4ECCA` | `#0B6F8A`, `#17839D`, `#23788D` | 1. Glowing faceted cyan glass dome -> 2. Three dark diagonal smoke plumes -> 3. Surrounding sunlit dense city blocks |
| 05 | `peGehvK_AaM` | 1280x720 | **Tier 3:** 100% AI Concept Still | B: High-angle cutaway cliff + teetering bus (upper-right) | 104.2 / 62.5 | 14.75 | 0.41 / +11.8 | `#152013`, `#414832`, `#847752`, `#BEB97D` | `#206469`, `#2C748C`, `#724723` | 1. Yellow school bus tipping off cliff -> 2. Sheer earth cliff & sliced houses -> 3. Running people & giant misty jungle trunk |
| 06 | `o4LGkWO0JtY` | 1280x720 | **Tier 2:** Film Actor + AI/PS Re-Stage | A: Dead-center wired student + symmetrical `FBI` guards | 88.6 / 77.7 | 20.19 | 0.45 / -10.3 | `#071613`, `#323A34`, `#4B5E64`, `#F5FAFC` | `#A93433`, `#762718`, `#195072` | 1. Bright-lit young face (sidelong eyes) -> 2. Red polygraph clips & wires across chest -> 3. Symmetrical `FBI` uniforms & chrome mic |
| 07 | `kFk3cAn06Jc` | 1280x720 | **Tier 2:** Film Still (`@533s`) + Added Threat | A: Prone bottom survivor + diagonal moss log + blurred beast | 75.3 / 55.6 | 10.00 | 0.40 / -11.6 | `#070A08`, `#173843`, `#465555`, `#697474` | `#197248`, `#279977` | 1. Muddy/bloody face eyes-closed under log -> 2. Crisp mossy diagonal log barrier -> 3. Massive motion-blurred dark predator sprinting past |
| 08 | `D3tG1bOAKag` | 1280x720 | **Tier 2:** Film Scene (`@32s`) AI Re-Rendered | A: Bottom-right back-turned boy + 22°-tilted sinking house | 143.2 / 75.3 | 17.12 | 0.25 / -5.5 | `#172D3B`, `#404E58`, `#C3C9C0`, `#E8E9DA` | `#D39542`, `#08486D`, `#095F82` | 1. Huge tilted grey/yellow house sinking -> 2. Boy kneeling in small boat (bottom-right) -> 3. Dark choppy ocean & bright storm clouds |
| 09 | `ozGXHBgCL34` | 1280x720 | **Tier 2:** Film Scene (`@47s`) AI/VFX Upgrade | B: Aerial harbor crowd + `CUARENTENA` ship (upper-right) | 151.5 / 67.0 | 13.67 | 0.24 / -21.5 | `#354F59`, `#5F7279`, `#A5B7BA`, `#FCFEFD` | `#84291F`, `#185E74`, `#247A97` | 1. Giant cruise ship with red `CUARENTENA` banner -> 2. Hundreds of packed escape boats -> 3. Horizon filled with cargo vessels |
| 10 | `iASeZzV67JI` | 1280x720 | **Tier 1:** Enhanced Publicity/Film Still | A: Rule-of-thirds confrontation bridged by pointing arm | 110.8 / 62.8 | 15.82 | 0.33 / +4.1 | `#1E2728`, `#4E5857`, `#728D9C`, `#F0F2F7` | `#B01C22`, `#D8393A`, `#811318` | 1. Crimson red gown + pointing arm across center -> 2. Blonde cult leader in red headband -> 3. Applauding formal crowd & bright ceiling |

---

### Appendix D: Copyright-Safety & Monetization-Safety Visual Engineering Observed

Because this channel publishes high-view recaps of recent 2024-2026 theatrical and streaming releases, its post-production rules double as an industrial Content ID and AdSense compliance system:

1. **Video Content ID Avoidance (Relies on Temporal Fragmentation, Not Visual Distortion):**
   - **Used:** Rapid shot cadence (`median 1.50s`, `94.9% < 3.0s`), heavy same-scene jump trimming (`median 37.6%` of cuts) to break continuous takes below Content ID's ~5s matching threshold, and occasional `0.25-0.35s` micro-dissolves.
   - **Not Used:** Does **not** distort visual fidelity with horizontal flips (`0/10`), artificial zoom-crops (`0/10`), fake borders/frames (`0/10`), speed ramps (`0/10`), or heavy color-shifting LUTs (`0/10`). Retaining clean native cinema quality is prioritized over crude visual obfuscation.
2. **Audio Content ID Avoidance (Total Replacement):**
   - **Used:** `100%` mute of original movie audio across all 10 videos, replaced entirely by mono narrator voiceover + one channel-owned looping dark-ambient synth drone (`-24.2 dB` below VO).
3. **AdSense / Demonetization Gore Compliance (Visual Sanitization):**
   - **Used:** Systematic `0%`-saturation B&W conversion on graphic violence/blood/corpse shots (`10/10` videos, up to 112s / 41 segments in zombie/cannibal titles) plus soft feathered Gaussian spot-blurs when keeping blood-adjacent scenes in color.
4. **Anti-Scraping / Re-Upload Brand Protection:**
   - **Used:** Persistent low-opacity `© Movie Recaps` serif watermark placed inside the active image (just above the bottom letterbox bar so naive letterbox-croppers cannot strip it) starting after the opening hook (`~1-2 min`), paired with an identical pre-rendered `9.40s` outro block.
