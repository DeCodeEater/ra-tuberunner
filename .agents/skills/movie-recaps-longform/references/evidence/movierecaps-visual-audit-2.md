# Visual Editing & Thumbnail Forensic Audit, Part 2: Thumbnails, Signature Rules, Appendices

Split from [movierecaps-visual-audit.md](movierecaps-visual-audit.md) on 2026-12-12 so each file fits one Antigravity read (800 lines / 45 KiB). The status notes and corrections at the top of part 1 apply here too.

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
