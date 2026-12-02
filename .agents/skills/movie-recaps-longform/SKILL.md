---
name: ra-longform-visual-style
description: Plan, edit, package, QC, or review long-form 16:9 movie/TV recap videos and their thumbnails in the minimalist cinematic style measured from Movie Recaps (@movierecapsofficial). Use for cut rhythm and transitions, on-screen text (intro title card, character name tags, watermark, end card), gore censorship FX, narration/music mix, and for designing, briefing, generating, or reviewing text-free cinema-still thumbnails. Replaces the old Next Prime Recap thumbnail guide.
---

# Movie Recaps Visual Style (Editing + Thumbnails)

A post-production and thumbnail system measured from **Movie Recaps** (`@movierecapsofficial`): the 10 most-viewed of its 50 most recent uploads, i.e. 10 MP4s (2.82 h total, median 14m 35s) and their 10 thumbnails, analyzed frame by frame, by histogram, by loudness meter, and by eye.

- **Evidence:** [references/visual-editing-audit.md](references/visual-editing-audit.md) is the full forensic audit (per-video tables, hex values, methodology). Open it when you need a number this file doesn't give, or need to justify a choice.
- **Source corpus:** `niches/movie-recaps/research/videos/movierecapsofficial-recent-top-10/` (gitignored; refetch with `uv run python tools/research/fetch_competitor_videos.py https://www.youtube.com/@movierecapsofficial --top-n 10 --recent-n 0 --max-scan 50 --include-all-assets --out-dir "niches/movie-recaps/research/videos/movierecapsofficial-recent-top-10"`).
- **Companion skills:** titles come from `.agents/skills/ra-longform-title-style/`; the edit itself is built with `.agents/skills/video-recap/`.

## 0. Precedence (read first)

This file describes **what the competitor does**. What we ship is decided in this order:

1. **[COPYRIGHT_SAFETY.md](../../../niches/movie-recaps/COPYRIGHT_SAFETY.md), [policies/copyright-core.md](../../../policies/copyright-core.md) and [AGENTS.md](../../../AGENTS.md)**: always win. The competitor runs ~100% raw footage in near-chronological order; our rulebook still requires G2.3 (shuffled shot order), G2.4 (footage density) and H7/G1 (commentary). Run the gates as usual.
2. **[brand/long-form.md](../../../niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md)**: our channel's own identity (name, watermark, end card, fonts, accent, loudness). Never copy the competitor's watermark text, end card asset, or music bed.
3. **This skill**: everything else (rhythm, transitions, text behavior, censorship FX, thumbnail look).

Scope: long-form 16:9 recaps. Vertical Shorts keep the `ra-shorts-scriptwriter` + `video-recap` packaging styles.

---

## 1. The Style in One Paragraph

Fast, invisible editing that never looks "edited": **hard cuts every ~1.5 s**, native film framing and color left untouched, **no captions, no zooms, no SFX, no graphics**, a single calm narrator over one quiet dark-ambient bed, graphic violence turned **black-and-white**, four tiny text elements (title card, name tags, watermark, end card), and **text-free thumbnails that look like one bright, impossible frame from a big-budget film**.

---

## 2. Editing Rules

### 2.1 Cut rhythm

| Metric | Competitor (median, range) | Our target |
|---|---|---|
| Cuts per minute | 36.8 (29.3–41.1) | **35–39** body; **40–48** in the first 30 s |
| Median shot | 1.50 s (1.33–1.67) | **1.5 s** |
| P25–P75 band | ~1.0–2.0 s | **1.0–2.0 s** for ~60% of shots |
| Shots `< 3.0 s` | 94.9% | **≥ 93%** |
| Longest real shot | ~4.0–4.5 s | **≤ 4.5 s** (rulebook H1 hard ceiling `< 5.0 s`) |
| Same-scene jump trims | 37.6% of cuts | **~35–40%**; each trim removes **≥ 1.0 s** (H2) |

- **Arc:** hook fastest (~41 c/m) → slight settle through Q2–Q3 (~35–37) → mild re-acceleration into the climax (~37–42). Never slow below ~30 c/m except over the end card.
- **Cut placement:** about half of cuts land in the narrator's ~0.5 s inter-sentence pauses, the rest mid-sentence. The voice always bridges the cut; never wait for a sentence to finish just to cut.
- **Dark scenes still cut.** Night sequences that look like long holds are actually cut every 1–2 s; don't let a dark shot run because cuts are hard to see.

### 2.2 Transitions

- **~96–98% one-frame hard cuts.**
- **Micro cross-dissolve** (`0.25–0.35 s`, linear) only for time passing or a montage bridge, ≤ 3% of transitions.
- **Fade from black** at 0:00 (~0.75 s), **dip to black** at major act breaks, **fade to black** into the end card (~0.5 s).
- **Never:** whip pans, zoom blurs, glitches, light leaks, film burns, slides, wipes, flash-to-white, or dissolves `≥ 1.0 s`.

### 2.3 Framing, color, speed

- **No A-roll, no facecam, no stock B-roll, no memes, no UI pop-ups.** The canvas is film footage plus the brand text elements.
- **Keep the native aspect ratio.** Scope films keep their `2.35:1` pure `#000000` bars (132 px top and bottom at 1080p). Never crop scope to fill 16:9 and never use blurred sidebars.
- **No global LUT, no added grain or vignette.** Leave each film's grade alone.
- **No artificial zoom keyframes, no mirroring, native `1.00×` speed.** (Rulebook G2.5 allows moving zooms for polish; the brand look doesn't use them. Mirroring is allowed only for eyeline continuity.)
- **No freeze frames** as filler (the user rejected them; see memory). Density breaks come from the brand-approved devices in brand/long-form.md §6.

### 2.4 Censorship FX (monetization safety)

- **Graphic violence, blood, corpses:** convert the whole shot to **0% saturation black-and-white** for exactly that shot (`hue=s=0`), cutting back to color on the next safe shot. Expect ~16 segments / ~3–4% of runtime on a typical thriller, up to ~12% on zombie/gore titles.
- **Gore you want to keep in color:** a **soft feathered Gaussian spot blur** (oval or freeform mask) over the wound or body. **Never pixelate/mosaic.**
- **Tooling gap:** `render.py` has no per-clip color or blur filter yet. Apply these in the CapCut/JianYing draft (`export_jianying.py`) or pre-render the affected clip with ffmpeg (`-vf hue=s=0`) and point the timeline at that file. Log every censored window in `EDIT_PLAN.md`.

---

## 3. On-Screen Text System (only 4 elements)

No captions, no word-by-word subtitles, no lower-third bars, no callout boxes, no subscribe pop-ups. (Our brand adds one fifth element, **chapter cards** at act transitions; see brand/long-form.md §4.4.) For long-form, leave `timeline.json` `subtitles` empty (don't pass `--sync-subtitles` to `tts.py`). Exact fonts, colors and wording live in **brand/long-form.md §3–5**; the behavior is:

| Element | Content | Position (1080p) | Timing |
|---|---|---|---|
| **1. Intro title card** | `Movie Title (YYYY)`, Title Case | Centered inside the bottom letterbox bar (`y ≈ 93.8%`); ~54 px | Fade in from 0.5 s over 0.4 s, hold, fade out by ~4.0 s. No motion. |
| **2. Character name tags** | First name only, first appearance only | **Anchored next to that character** (shoulder/torso/chin), not a fixed subtitle line; two characters get two tags at their own positions | 0.25 s opacity fade-in **on the exact word** the narrator says the name; exit on the shot cut. |
| **3. Corner watermark** | Brand watermark (brand/long-form.md) | Bottom-right **inside the picture** (just above the bottom bar, ~2% right inset) | **Withheld for the hook**; appears ~60–90 s in and stays until the end card. |
| **4. End card** | Brand end card (brand/long-form.md) | Solid black; middle 21–78% of the height left empty for YouTube end-screen elements | ~9–10 s; the final clip fades to black into it. |

Implement name tags and the title card as `overlays[]` PNGs with a `rect` (see `video-recap/references/timeline-schema.md`) or directly in CapCut. Verify placement on a `frames.py` contact sheet: tags must not cover faces.

---

## 4. Audio Rules

| Item | Competitor | Our rule |
|---|---|---|
| Original movie audio | 0% (fully muted) | **0%**: no `orig` clips; all film audio muted (rulebook H5, memory) |
| Narration | Center mono, 62–65% speech duty cycle | Same. Pauses ~0.5 s median, **never a silence ≥ 1.0 s** |
| Music | One dark-ambient, non-percussive synth drone, looped for the whole video | One **owned/licensed** dark-ambient bed per video (log license, G3.3). No drums, no melody hooks, no track swaps between acts |
| Bed level | Static ~24 dB under the voice, ~0.5 dB ducking | Static **20–24 dB under the voice**, little or no ducking. Scoop the bed's 800–3000 Hz band so it never masks speech |
| SFX | None | **None**: no whooshes, risers, hits, or clicks |
| Loudness | −18 LUFS, LRA 1.7 LU, −6 dBTP | **brand/long-form.md §7** (we master to −14 LUFS; see why there) |

Narration pacing (chain ~0.25 s when a thought continues, ~0.85 s pause after big moments) follows the user's existing recap rules.

---

## 5. Thumbnail System

### 5.1 Non-negotiables (10/10 of the corpus)

1. **Zero overlaid text.** No words, numbers, badges, "EXPLAINED", or film title. Only diegetic in-scene lettering (a jacket stencil, a banner on a ship) that obeys the scene's perspective and focus.
2. **Zero graphics.** No arrows, circles, emojis, borders, split-screen lines, logos, sticker cutouts, white strokes, or outer glows.
3. **One photorealistic cinema still**, full-bleed `1280×720` (export `1920×1080`), no black bars, under 2 MB.
4. **Nobody looks at the camera; nobody pulls a YouTuber face.** Off-camera gaze, back turned, eyes shut, or looking at the threat. Expressions are grounded: tense, stoic, stunned. Never shocked O-mouth, screaming, or smiling.
5. **One visual anomaly or power imbalance readable in under 0.5 s** at mobile size.

### 5.2 Composition archetypes

- **A. Character vs. overwhelming threat (7/10).** Variants:
  - *Centered protagonist* framed by a huge threat (a hero before an endless army; a wired suspect between two looming agents).
  - *Small foreground witness* (back turned or prone, lower third) with a leading line into a giant anomaly filling the upper two-thirds (kids watching zombies through glass; a boy in a boat before a sinking house).
  - *Rule-of-thirds standoff* bridged by a strong vector (an accusing arm across the center).
- **B. High-angle aerial spectacle (3/10).** No face: a 35–45° bird's-eye view of a macro-catastrophe with the key object on an upper-right thirds point (a city under a glass dome; a street sheared off by a cliff with a bus teetering).

Subjects are framed **chest-up, waist-up, or full-body, never an extreme face close-up**, so the world and the threat stay readable at 160 px.

**Eye path:** 1st, the single brightest or most saturated anchor; 2nd, the opposing threat or anomaly; 3rd, setting textures that confirm genre.

### 5.3 Color and exposure

| Metric | Target |
|---|---|
| Mean luminance (0–255) | **95–135** (≈2× brighter than the video; lift dark films hard) |
| Contrast (P95/P05 WCAG ratio) | **13:1–20:1**; crisp micro-contrast (grit, stubble, fabric) |
| Palette | **Cool, desaturated cinematic base** (`#152428`, `#425954`, `#728185`, misty whites `#D8DAE0`) + **exactly one saturated focal accent**, 0.5–9.5% of pixels |
| Accent options | Hazard yellow `#E1B631` · signal crimson `#B01C22` · glacial cyan `#0B6F8A` · moss green `#197248` |
| Lighting | Naturalistic rim light only (overcast sky, window, sun). **No neon/magenta/cyan studio rims, no radial bursts, no gradient backdrops** |
| Vignette | Little or none; keep bright edges open for the feed |

**Depth is optical, never graphic:** shallow depth of field, motion-blur contrast (sharp subject vs. streaked threat), atmospheric haze, backlit silhouettes, chromatic isolation (one yellow suit in a grey city).

### 5.4 Production paths

- **Tier 1: Enhanced film still.** Pick the strongest real frame (`frames.py media/source.mp4 --grid 4x4 --out media/thumb_candidates.jpg`, then `ffmpeg -ss <t> -i media/source.mp4 -frames:v 1 -q:v 2 media/raw_frame.png`). Extend or crop to full 16:9 (remove scope bars), lift exposure into range, add clarity, boost only the accent hue.
- **Tier 2: Film still + re-staged danger.** Start from a real actor/moment, then composite or img2img in the threat that makes it instant (a motion-blurred creature, looming guards, a 22° tilt into the sea).
- **Tier 3: AI concept still.** When the film has no bright, readable frame of its premise, generate a photorealistic film still of the premise's single most impossible moment. It must depict something that **actually happens or is literally true in the film** (no misleading thumbnails).

Prompt skeleton (16:9, 1920×1080):

```text
Photorealistic 35mm theatrical film still, [archetype framing: e.g. small back-turned figure in lower-right foreground],
[anchor subject: age, wardrobe, grounded tense expression, looking away from camera],
[anomaly/threat filling the upper two-thirds],
[setting], cool desaturated slate-teal palette with one [hazard yellow / crimson / glacial cyan / moss green] focal accent,
naturalistic overcast or window rim light, bright exposure, high micro-contrast, shallow depth of field or atmospheric haze.
Negative: text, letters, caption, watermark, logo, arrow, circle, border, split screen, letterbox bars, neon rim light,
looking at camera, shocked face, open mouth, cartoon, anime shading, dark muddy shadows.
```

Never copy, trace, or re-upload a competitor thumbnail.

### 5.5 Thumbnail deliverable format

When asked for thumbnails, give **3 concepts across at least 2 archetype variants**:

```text
PAIRED TITLE: <from ra-longform-title-style; the thumbnail must not repeat it>

CONCEPT 1 (Archetype A: foreground witness)
- Anchor -> anomaly -> setting (eye path):
- Framing & thirds placement:
- Base palette + single accent (hex):
- Production tier & recipe / prompt:
- 160px check: what reads at a glance
```

### 5.6 Thumbnail checklist

- [ ] Full-bleed 16:9, `1920×1080` export, < 2 MB, no bars
- [ ] 0 overlaid words, 0 graphics, 0 logos
- [ ] Nobody looks at the camera; no exaggerated expression
- [ ] One anomaly readable in < 0.5 s; passes the 160 px squint test (also check the 120 px mobile size)
- [ ] Mean luma 95–135, high contrast, cool base + one accent
- [ ] Key subject clear of the bottom-right timestamp and bottom-left progress corners
- [ ] Depicts something true to the film; original asset

---

## 6. Editing QC Checklist (add to the Gate 2 / Gate 4 logs)

- [ ] Median shot ~1.5 s; ≥ 93% of shots < 3 s; no clip ≥ 4.5 s (`check.py` `copyright_cut_safety` passes)
- [ ] Hook (0–30 s) cut faster than the body
- [ ] ≥ 96% hard cuts; dissolves ≤ 0.35 s; fades only at open, act breaks, end card
- [ ] Native aspect and grade kept; no zoom keyframes, mirroring, speed change, LUT, or grain
- [ ] Every graphic-violence shot B&W or spot-blurred; windows logged
- [ ] Only the 4 text elements plus brand chapter cards; no subtitles; name tags synced to the spoken name and clear of faces
- [ ] Watermark absent during the hook, present after
- [ ] No original movie audio; one licensed bed 20–24 dB under the voice; no SFX; no silence ≥ 1.0 s
- [ ] Loudness per brand/long-form.md §7
- [ ] COPYRIGHT_SAFETY Gates 2–4 logged (G2.3 shot order and G2.4 density still apply)

## 7. Anti-Patterns (the competitor never does these)

Host/facecam · intro logo bumper · early "subscribe" ask · punch-in or Ken Burns zooms · camera-shake presets · flashy transitions · animated captions or keyword highlights · lower thirds · subscribe pop-ups · stock B-roll or memes · blurred sidebars · mosaic censoring · mirroring or speed-ups · original film audio · SFX · percussive or trailer music · music swaps between acts · pumping sidechain · dead air. On thumbnails: text · arrows/circles · cutout strokes and glows · face close-ups · eye contact · shocked faces · neon rims · gradient or burst backdrops · logos or "RECAP" badges · borders.
