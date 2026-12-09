# Thumbnail brief for Gemini: The Intouchables (2011)

**From:** Claude, 2026-12-09, on the user's request.
**For:** Gemini (images are Gemini's lane, AGENTS.md handoff rule 5).
**User decision:** use Movie Recaps' thumbnail idea for this film, changing some details. This replaces the paragliding lead from `BRIEF.md` §4. Keep the paragliding frame as the fallback.

## Inputs

- **Their thumbnail:** `niches/movie-recaps/research/2026-12-09-intouchables-movierecaps/ZD8J5FBbYIE_thumb.jpg` (video `ZD8J5FBbYIE`, 16.2M views). Reference only.
- **Our film:** `s1` = `D:\Movies\Movies\The Intouchables 2011 1080p 10bit BluRay x265 HEVC Hindi.mkv` (1920×1040). Frame index: `WATCH.md`.
- **Paired title (final):** *Paralyzed French Millionaire Hires a Thief to Take Care of Him*
- **Rules:** the playbook's thumbnails reference (`.agents/skills/movie-recaps-longform/references/thumbnails.md`) and brand §8.

## Task

1. **Describe their thumbnail** in text: who is in it, the moment in the film, the framing and where each subject sits, the palette and accent, and any text or graphics. Tag [observed].
2. **Find the same idea in our source.** The same or an equivalent moment from `s1`. Log the film time. If it's a composite or generated image, say so.
3. **Make 3 variants of our version**, each with at least three deliberate differences from theirs. Choose from:
   - a different frame of the moment (a different second, angle or shot)
   - a different crop and placement of the subjects (not a mirror flip)
   - a different accent colour or grade
   - a different background or setting detail
   - a different expression or pose
4. **Measure each variant** the way you did in `MEDIA_NOTES.md` §3: mean luma, contrast, base and accent colours, the 160 px check.

## Hard rules

- **Never copy, trace or re-upload their thumbnail** (thumbnails reference). Their image is only a reference for the idea: every pixel of ours comes from `s1` or is generated fresh.
- **Text-free:** no text, logo, watermark, arrow, circle, border or badge. If theirs has text, ours drops it.
- **Nobody looks at the camera**, and no exaggerated faces.
- **Mean luma 95–135**, a cool base with one accent (brand §8). The night scenes are too dark: use a daylight moment, or lift the exposure and log by how much.
- **Don't repeat the title.** The title already says *paralyzed, French, millionaire, thief, care*. The image should add something the title doesn't say: a feeling, a place, a contrast. Explain how each variant does that.
- **True to the film:** show only what happens in it.

## Deliverable

- Images in `media/thumbnails/`, named `thumb_mr_v1.png`, `thumb_mr_v2.png`, `thumb_mr_v3.png` (1920×1080).
- A new §4 in `MEDIA_NOTES.md`: their concept described, our three variants with film times, the differences from theirs, measurements, and your pick.
- Claude checks the numbers and the title fit before the user picks.
