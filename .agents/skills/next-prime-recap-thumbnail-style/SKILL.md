---
name: next-prime-recap-thumbnail-style
description: Design, brief, generate, composite, or review 16:9 movie-recap YouTube thumbnails in the proven style of Next Prime Recap (@Nextprimerecap). Use when asked to create thumbnails in Next Prime Recap style, replicate this competitor's visual hook formula, or build high-CTR text-free movie/anime recap cover art.
---

# Next Prime Recap Thumbnail Style

A visual style blueprint reverse-engineered from the 50 most-viewed videos on **Next Prime Recap** (`https://www.youtube.com/@Nextprimerecap/videos`), spanning **265,000 to 2,400,000 views** (median **472,500**, mean **555,580**; top 10 account for 38.2% of top-50 views) across long-form movie, TV, and anime recaps (16m 27s to 52m 04s, median 23m 11s).

Source dataset: `competitor thumbnails/nextprimerecap/` in the Youtube Script Researcher repository (gitignored; regenerate with `uv run python fetch_competitor_thumbnails.py`).

Use this skill to reproduce the **visual hook formula, framing, lighting, color palette, and title-to-image pairing** of the channel. Never copy or re-upload a competitor's thumbnail; always create original artwork or composited frames from the target film/story. For general YouTube safe zones and the 120px mobile readability test, pair this guide with `.agents/skills/youtube-thumbnail-design/SKILL.md`.

---

## 1. The Style at a Glance

The single biggest discovery across all 50 top thumbnails: **Next Prime Recap uses 0% overlay text and 0% graphic callouts (no arrows, no circles, no borders, no split-screen bars).** Instead of explaining the premise with words, every thumbnail is a **text-free, full-bleed 16:9 custom cinematic key-art image** (mostly AI-generated or heavily VFX-composited photorealistic scenes) that visualizes one impossible moment in 0.5 seconds.

| Property | Measured Competitor Pattern (Top 50) | Target for Our Thumbnails |
|---|---|---|
| Aspect ratio & size | 16:9 (`1280x720` in 43/50; `640x480` letterboxed in 7/50) | `1280x720` minimum (`1920x1080` preferred), full-bleed 16:9, no black bars |
| Overlay text | **0 of 50 (0%)** added text | **Zero text** (let the title carry the words) |
| Arrows, circles, borders, split lines | **0 of 50 (0%)** | **Zero** graphic callouts or collage dividers |
| Creation style | Hyper-real AI key art or VFX-enhanced photorealistic composites (even for anime/cartoons) | Photorealistic, razor-sharp 35mm cinema still look with exaggerated VFX/scale |
| Human presence | **45 of 50 (90%)** feature a live human character; 5/50 focus on monster/object/building | Default to 1–2 human characters reacting or transforming |
| Mean luminance (0–255) | 54.4 to 159.0 (median **115.2**, mean **115.3**) | Bright-to-mid exposure (~105–130 mean); never muddy or crushed black |
| Contrast (luminance std dev) | 44.7 to 79.6 (median **60.6**, mean **61.1**) | Punchy contrast (std dev ~55–70) separating subject from background |
| Saturation (HSV S, 0–255) | 50.9 to 193.7 (median **108.2**, mean **113.2**) | Rich color (~105–135 mean) with localized neon/fire/lightning peaks |
| Dominant hue split | **68%** warm (`32` red/orange + `2` yellow/gold), **32%** cool (`12` cyan/blue + `4` green) | Warm orange/red or electric cyan/blue focal glow against contrasting backdrop |

---

## 2. Layout Archetypes

Every thumbnail in the top 50 falls into one of four clean visual structures. Choose one per video based on what makes the premise visually instant.

### Archetype 1: Power / VFX Glow Awakening — 23 of 50 (46%)

A single protagonist (medium close-up or waist-up) displaying an unmistakable supernatural effect: glowing eyes, crackling energy hands, an energy aura, or holding a luminous artifact.

```
+-------------------------------------------+
|            [Shallow-DOF Setting]          |
|         (Classroom / Street / Room)       |
|                                           |
|        (O  O)  <-- Glowing Eyes           |
|         \__/                              |
|      *  [HANDS / ARTIFACT]  *  <-- Glow   |
|     / \  (Fire / Lightning / Plasma)      |
+-------------------------------------------+
```

- **Corpus examples:** `#02` (glowing orange eyes + fiery puma claw), `#03` (red glowing eyes + electric blue hand behind chain-link fence), `#04` (golden energy aura), `#07` (fiery orange ki blast), `#12` (blue lightning sneakers), `#13` (glowing red sigil palm), `#16` (blue electric hands), `#27` / `#31` (lightning basketball/soccer ball), `#38` (ripping shirt to reveal golden glowing chest), `#43` (red eyes + rainbow space rock + blue lightning), `#49` (red eyes + glowing green mask).
- **When to use:** Superhero awakenings, hidden powers, cursed artifacts, sports/skill powers, and anime/comic adaptations rendered in live-action style.

### Archetype 2: Surreal Anomaly in a Mundane World — 16 of 50 (32%)

An impossible creature, body-horror distortion, or monstrous object placed inside an ordinary, brightly lit everyday setting (classroom, suburban backyard, supermarket, racetrack, zoo) with zero explanation.

```
+-------------------------------------------+
|   [Bright Ordinary Setting:               |
|    Classroom / Backyard / Supermarket]    |
|                                           |
|    [Normal Person]   [IMPOSSIBLE THING]   |
|    (small / calm     (giant teeth /       |
|     or shocked)       stretched limb /    |
|                       monster / fire)     |
+-------------------------------------------+
```

- **Corpus examples:** `#01` (flaming tiger in zoo cage next to small boy and filming crowd — #1 most viewed at 2.4M), `#05` (VW Beetle with bloody shark teeth on racetrack), `#06` (girl with absurdly elongated rubber neck in classroom), `#15` (extreme close-up of boy stretching rubber cheek 2 feet wide), `#17` (giant menacing Daruma doll in classroom), `#19` (suburban house with swimming pool ringed in giant bloody teeth), `#26` (giant puppet monkey reaching over bright yellow suburban fence), `#34` (man's head splitting open into toothed flower-parasite in kitchen), `#35` (tall Ryuk shinigami standing in bright supermarket aisle).
- **When to use:** Horror-comedy, monster premises, cursed objects, body transformations, or bizarre sci-fi rules where visual contrast alone creates an immediate "wait, what?" reaction.

### Archetype 3: Confrontation / Mirror Reveal / Scale Clash — 8 of 50 (16%)

Two figures or two versions of the same character framed in opposition — weak vs. overwhelming force, human vs. giant threat, or normal self looking at a transformed reflection.

```
+-------------------------------------------+
|   [Normal / Weak]   |   [Giant / Hero /   |
|    Protagonist      |    Mirror Self /    |
|    (Left Third)     |    Overwhelming     |
|                     |    Threat (Right)]  |
+-------------------------------------------+
```

- **Corpus examples:**
  - **Mirror Reveal:** `#21` (teen looking in bathroom mirror at flayed muscular reflection), `#50` (backpack kid looking into ornate gold mirror at glowing Shazam hero).
  - **Scale / Power Clash:** `#08` (janitor holding a mop facing towering red exo-suit), `#20` (Aquaman flanked by giant humanoid sharks), `#39` (three kids on bicycles in front of two towering Pacific-Rim-scale mechs), `#41` (lone red-robed figure centered in a classroom surrounded by fallen bodies).
- **When to use:** Transformation/secret-identity stories, underdog vs. tyrant premises, or lone-survivor / killer-reveal thrillers.

### Archetype 4: High-Concept Literal Spectacle — 3 of 50 (6%)

A clean, dramatic camera angle capturing an absurd or iconic non-VFX premise without glowing energy or monsters.

- **Corpus examples:** `#09` (wet shirtless man holding hands up on city bridge), `#10` (top-down bird's-eye view of boy lying on mattress buried in stacks of cash behind a red Ferrari), `#29` (strict teacher in black suit tossing papers across a bright green chalkboard classroom).
- **When to use:** Wealth/genius/survival/strict-authority premises where props, body language, or camera angle (e.g., top-down overhead shot) sell the story cleanly without magic.

---

## 3. Subject Selection & Visual Hook Formula

Next Prime Recap never picks a generic "hero portrait" or a wide establishing shot. Every winning frame combines **two elements** inside one uncluttered composition:

1. **The Anchor (Who to care about):** A relatable young lead (teen/kid/ordinary adult) or iconic lead character rendered with photorealistic skin texture, clear eyes, and strong emotional or physical tension (shock, fear, focus, defiance, or eerie calm).
2. **The Anomaly (Why you must click):** One exaggerated visual disruption that cannot exist in real life — flaming fur, glowing red/orange/blue irises, cracking skin, stretched anatomy, giant monster teeth around a pool, an armored giant next to a mop, or a mirror showing the wrong body.

### Framing Rules Observed Across the Top 50

- **Keep focal count to 1–2 subjects** (plus optional out-of-focus background crowd like `#01` or `#36` to amplify scale/reaction).
- **Fill 45–75% of the frame** with the primary subject + anomaly so the silhouette reads cleanly at 120px wide on mobile.
- **Avoid raw anime/2D cel-shaded stills:** Even when recapping anime/animated source material (`#07` Dragon Ball, `#15` One Piece, `#35` Death Note, `#36` Saiki K, `#37` Terra Formars), Next Prime Recap translates the characters into **photorealistic live-action film aesthetics** (real fabric weave, skin pores, real lighting, realistic VFX). That live-action translation of recognizable anime/cartoon icons is a major channel differentiator.
- **Show the consequence, not the setup:** Don't show someone finding a normal box; show the glowing green mask shooting lightning into their face (`#49`) or the tiger already engulfed in flames (`#01`).

---

## 4. Color Grading, Lighting & Contrast Blueprint

Quantitative Pillow measurements across all 50 thumbnails establish concrete visual targets:

| Metric | Corpus Median | Corpus Range (Middle 80%) | Rule |
|---|---|---|---|
| Mean Luminance (0–255) | 115.2 | ~85 – 145 | Avoid dark murky thumbnails under ~75; keep daytime/indoor scenes well lit |
| Luminance Contrast (Std Dev) | 60.6 | ~50 – 72 | Boost local contrast/clarity so edges pop cleanly at 120px |
| Mean HSV Saturation (0–255) | 108.2 | ~75 – 155 | Elevate color richness above raw film footage; push VFX accents near 220–255 |
| Center vs. Border Delta | +4.2 | ~-25 – +30 | Do NOT slap a heavy black vignette over edges; light the scene naturally and let focal glow draw the eye |

### Signature Color Playbook

1. **Warm-Dominant Energy (68% of top 50):** Fiery amber/orange (`#FF6A00`–`#FFB800`), blood/crimson red (`#D91E18`–`#FF2E2E`), and warm sunlit skin tones against neutral browns, concrete grays, or classroom greens (`#01`, `#04`, `#05`, `#07`, `#13`, `#14`, `#19`, `#25`, `#38`, `#41`, `#50`).
2. **Electric Cyan/Blue Accent (24% of top 50):** High-luminance electric cyan (`#00D4FF`–`#2E86FF`) for lightning, telekinesis, water orbs, and energy shields (`#03`, `#12`, `#16`, `#28`, `#32`, `#46`, `#48`).
3. **Dual-Temperature Complementary Contrast (High Performers):** Pair **two opposing temperatures** inside one frame — most famously **glowing red/orange eyes + electric cyan/blue energy** (`#03`, `#43`), **warm fiery tiger + cool gray/teal crowd** (`#01`), or **warm indoor bulbs + cool blue window light** (`#21`).
4. **Toxic/Supernatural Green (8% of top 50):** Reserved for specific iconic props/auras (`#23` green magic, `#45` green fist, `#47` Green Lantern, `#49` The Mask).

---

## 5. Text & Graphic Callout Rules

- **Added Thumbnail Text:** **FORBIDDEN by default (0 of 50).** Never add big yellow words, episode numbers, movie titles, or "PART 1" badges. Rely 100% on visual storytelling + the video title.
- **Arrows, Circles, Emojis, Checkmarks:** **FORBIDDEN (0 of 50).** Never point at the anomaly with a red arrow — make the anomaly itself bright, large, and unmistakable.
- **Borders & Split-Screen Divider Lines:** **FORBIDDEN (0 of 50).** When showing two contrasting states (human vs. monster, before vs. after), blend them inside a **single continuous physical space** (a bathroom mirror `#21`, a gold picture-frame mirror `#50`, a chain-link fence `#03`, or a side-by-side room shot `#08`, `#34`) instead of cutting the canvas in half with a white line.
- **Letterbox Bars:** Avoid uploading `4:3` (`640x480`) letterboxed thumbnails. Although 7 of the 50 thumbnails appeared as `640x480` via YouTube's `sddefault.jpg` fallback, 43 of 50 are clean full-bleed `1280x720` (`maxresdefault.jpg`). Always export full-bleed `1280x720` or `1920x1080`.

---

## 6. Title-to-Thumbnail Pairing

Next Prime Recap's titles and thumbnails operate as a **two-part curiosity gap**:

- **Title stats (top 50):** 8 to 17 words (median **12 words**). Uses em-dashes `—` (32%), ellipsis `...` (30%), `"Until"` (16%), `"But"` (14%), and occasional ALL-CAPS emphasis words (16%, e.g. `PUMA`, `DEAD`, `REAL WORLD`, `WEAK BOY`).
- **Division of labor:**
  - The **thumbnail** shows the *impossible image* (no words, no film title).
  - The **title** names the *premise + twist* without naming the movie (never put the movie title in the thumbnail or the video title unless it's a household character hook like Henry Danger / Death Note).
- **Pairing rule:** Never make the thumbnail redundant with the title, and never contradict it. If the title says *"Two Bullied Students Free a Caged Tiger — It Becomes Their Protector"*, the thumbnail shows the flaming tiger standing gently over the terrified kid in front of a shocked zoo crowd (`#01`) — instantly answering "how intense is this?" while leaving "how did it happen?" unanswered.

---

## 7. Production Workflow ("How to Get This Style")

Follow one of two production paths depending on whether you are compositing real source footage or generating custom key art.

### Path A: Movie-Frame Extraction & VFX Compositing (No External AI Required)

Use this when you have the source movie file locally (e.g., `projects/<name>/media/source.mp4`):

1. **Extract peak candidate frames** around your script's hook, transformation, or climax moments:
   ```bash
   uv run python .agents/skills/video-recap/scripts/frames.py media/source.mp4 --grid 4x4 --out media/thumb_candidates.jpg
   # Or extract full-res PNG stills around target timestamps (e.g. 00:14:22):
   ffmpeg -ss 00:14:22 -i media/source.mp4 -frames:v 1 -q:v 2 media/raw_frame.png
   ```
2. **Pick the frame that fits an Archetype (Section 2):** Reject dark, motion-blurred, or wide shots. Prefer crisp medium close-ups with clear faces, strong silhouette contrast, or two-character confrontation. If combining two moments (e.g., Mirror Reveal or Scale Clash), extract two clean frames and mask/blend them along a natural in-scene boundary (mirror frame, doorway, fence) — never a hard split bar.
3. **Apply the Next Prime Recap grade & VFX pass** (in Photoshop, GIMP, or a Python Pillow/OpenCV script):
   - **Crop & scale** cleanly to `1920x1080` or `1280x720` (16:9, zero letterbox bars).
   - **Exposure & contrast:** Lift midtones so mean luminance lands around `105–130` (`0–255` scale) and push contrast/clarity so luminance std dev sits around `55–70`.
   - **Color saturation:** Boost global saturation moderately (`~1.20x–1.35x`, targeting HSV S mean `105–135`), while protecting natural skin tones.
   - **Focal VFX accent (for Archetype 1 / 3):** Paint a subtle radial glow + outer rim light onto the key power element — glowing irises (red `#FF2A2A`, amber `#FF9E00`, or cyan `#00E5FF`), energy crackles/arcs around hands or an object, or fire/ember particles. Add matching colored bounce light onto nearby skin/clothing so the effect looks grounded in the scene.
   - **Sharpen** the foreground subject slightly (`UnsharpMask`) while keeping the background slightly softer (`shallow depth of field`) so it pops cleanly at 120px width.
4. **Do NOT add text, arrows, circles, or borders.**

### Path B: AI Key-Art Generation / Img2Img Enhancement (Closest Match to `@Nextprimerecap`)

The vast majority of Next Prime Recap's top 50 thumbnails use custom photorealistic key art (or img2img restyling of a movie premise) because real film frames rarely freeze the entire premise in one crystal-clear daytime/well-lit shot.

Use this prompt architecture with your image generator (e.g., Flux, Seedream, Imagen, or Midjourney) at **16:9 (`1280x720` or `1920x1080`)**:

```text
[Shot type & camera]: Cinematic 35mm live-action film still, medium close-up / eye-level wide shot, shallow depth of field, razor-sharp focus,
[Anchor subject]: <age, expression, wardrobe, pose — photorealistic skin texture>,
[Visual anomaly / VFX]: <specific impossible distortion, creature, glowing eyes, or crackling energy on hands/artifact>,
[Everyday setting]: <ordinary recognizable location — school classroom, suburban yard, city bridge, supermarket, desert road>,
[Lighting & palette]: <warm fiery orange/crimson key light OR electric cyan-blue energy glow, complementary rim lighting on face and clothes, rich filmic contrast, balanced mid-tone exposure, vibrant saturated accents>,
[Style constraints]: hyper-realistic live-action movie production still, no text, no watermark, no logos, no arrows, no split screen, no borders.
```

**Negative prompt / exclusions (always enforce):**
`text, typography, letters, words, title, caption, watermark, UI overlay, red arrow, red circle, collage, split screen, border, letterbox bars, 2D anime flat shading, blurry, dark muddy shadows`

#### Archetype Prompt Starters (Adapt to Your Film)

- **Archetype 1 (Power / VFX Awakening):**
  > `Cinematic 35mm live-action film still, medium close-up of a shocked teenage boy in casual clothes inside a brightly lit bedroom, glowing crimson red eyes, holding a strange carved artifact radiating intense electric green lightning arcs that cast green rim light across his hands and face, shallow depth of field, high contrast, vibrant color grading, photorealistic skin pores, full-bleed 16:9, no text, no borders`
- **Archetype 2 (Surreal Anomaly in Mundane World):**
  > `Cinematic 35mm live-action film still, bright sunlit suburban backyard with a normal family house behind a swimming pool whose entire rim is lined with giant jagged blood-stained monster teeth, terrified swimmers splashing inside the water, sharp detail, high contrast, rich saturated colors, realistic shadows, full-bleed 16:9, no text, no arrows`
- **Archetype 3 (Mirror / Confrontation Reveal):**
  > `Cinematic 35mm live-action film still, over-the-shoulder shot of a nervous teenager wearing a backpack facing an ornate gold wall mirror inside a sunlit room, inside the mirror his reflection appears as a glowing-eyed armored hero with a bright golden lightning emblem on his chest shooting yellow sparks toward him, dramatic warm sunlight beams, shallow depth of field, rich contrast, no text, no split line`

---

## 8. Output Format (When Designing Thumbnails With This Skill)

Whenever invoked to plan or review thumbnails for a video, deliver:

```text
VIDEO PREMISE & TITLE PAIRING
- Target Video Premise: ...
- Paired Title (no movie name, 8-17 words, curiosity gap): ...

CONCEPT 1 (Archetype: ...)
- Focal Subject & Visual Anomaly: ...
- Composition & Lighting / Color Palette: ...
- Production Path (Frame Extract + VFX Recipe OR AI Prompt): ...
- 120px Mobile Readability Check: ...

CONCEPT 2 (Archetype: ...)
...

CONCEPT 3 (Archetype: ...)
...
```

Always provide **3 distinct concepts** spanning at least **2 different archetypes** from Section 2.

---

## 9. Self-Check Checklist

Before finalizing any thumbnail in Next Prime Recap style, verify every box:

- [ ] **Full-bleed 16:9 (`1280x720` or `1920x1080`)**, under 2 MB, zero black letterbox bars.
- [ ] **Zero overlay text**, zero numbers, zero badges, zero logos.
- [ ] **Zero graphic callouts**: no red arrows, no circles, no emojis, no split-screen white borders.
- [ ] **Single instant anomaly**: a viewer sees *both* the relatable anchor and the impossible hook within 0.5 seconds.
- [ ] **120px squint test passed**: downscaled to 120px wide, the silhouette, focal glow/anomaly, and subject expression remain unmistakable.
- [ ] **Brightness & contrast in range**: not crushed dark (mean luminance roughly 90–145, punchy contrast, saturated VFX accents).
- [ ] **Live-action photorealistic finish**: even anime/animated stories look like crisp live-action cinema stills.
- [ ] **YouTube safe zones clear**: key faces/props are not buried in the extreme bottom-right (timestamp) or bottom-left (progress/chapter) corners.
- [ ] **Original asset**: generated or composited cleanly from our own footage/prompts, never copied from a competitor.

---

## 10. Common Mistakes to Avoid

- **Adding big bold text ("HE BECAME A GOD!"):** Immediately breaks the Next Prime Recap look (0 of 50 top videos use text). Let the visual anomaly + YouTube title do the work.
- **Using a raw, muddy, or dark movie screenshot:** Raw recap frames are often dimly lit or motion-blurred. Lift exposure, boost local contrast, sharpen the subject, and add luminous VFX or generate clean key art.
- **Over-crowding with 3+ panels or tiny details:** Never build collages or busy before/after grids. One unified scene beats four small boxes at 120px.
- **Slapping heavy black vignettes around the frame:** Keeps thumbnails looking dark and small in the feed; let natural scene lighting and localized focal glow guide the eye.
- **Repeating the title literally in a static pose:** Show the *peak visual impossibility* implied by the title, not a character standing calmly in a hallway.
