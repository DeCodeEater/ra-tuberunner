# Long-Form Thumbnails: Movie Recaps Niche

**Measured from:** the 10 thumbnails of the same Movie Recaps corpus. Full evidence: [evidence/movierecaps-visual-audit-2.md](evidence/movierecaps-visual-audit-2.md) §2 and Appendix C.

> Part of the `movie-recaps-longform` playbook. Precedence: copyright rules > the channel's brand file (Ra: `brand/long-form.md`) > this file. "Our target / our rule" = the copyright-safe default for any channel in this niche. Section numbers follow the original style guide.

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
PAIRED TITLE: <from movie-recaps-longform titles reference; the thumbnail must not repeat it>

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
