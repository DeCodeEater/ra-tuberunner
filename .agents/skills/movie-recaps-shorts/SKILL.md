---
name: movie-recaps-shorts
description: Playbook for movie/TV recap YouTube Shorts in the movie-recaps niche, measured from 烟斗侃故事 (Yandou Stories, @Yandou-stories). Use when writing, rewriting, editing, packaging, or reviewing a recap Short - narration scripts and hooks, titles and hashtags, descriptions, 1:1 square editing and pacing, wipe captions, audio mix, and raw-frame thumbnails. Always pair it with the channel's short-form brand file (Ra Movie Recaps - brand/short-form.md).
---

# Movie Recaps Shorts Playbook

What works in movie/TV recap Shorts, measured from competitors (so far 烟斗侃故事 / Yandou Stories). This is **niche knowledge**, shared by every channel in the movie-recaps niche. Each channel's brand file records where that channel deliberately differs.

## Precedence (read first)

1. **Copyright:** [policies/copyright-core.md](../../../policies/copyright-core.md), [niches/movie-recaps/COPYRIGHT_SAFETY.md](../../../niches/movie-recaps/COPYRIGHT_SAFETY.md) and [AGENTS.md](../../../AGENTS.md) always win. **The 2-second rule applies to Shorts:** every clip under 2.0 s (lowered from 5.0 s on 2026-12-05), at least a 3.0 s source skip on every same-source forward jump, and `check.py copyright_cut_safety` must pass. Where Yandou holds a shot for 2 s or longer, split it into forward pieces at least 3.0 s apart in the source, trim it, or cut away. Never play the later half and then the earlier half, which shows the same shot twice (see the video-editor `editorial-craft.md`, "No same-shot rewinds").
2. **The channel's brand file** (Ra Movie Recaps: [brand/short-form.md](../../../niches/movie-recaps/channels/ra-movie-recaps/brand/short-form.md)): the channel's decisions on top of this playbook.
3. **This playbook:** everything else.

## The style at a glance (Yandou audit, 10 Shorts)

### Signature rules (present in ≥75% of files)
1. **1:1 square 1080x1080 at 30 fps**, filled edge to edge with subject-centred film crops (10/10).
2. **About 1.6 s median shot length, ~33 cuts/min, ~89% of shots under 3 s** (10/10 have a median shot of 0.98–1.85 s).
3. **Hard cuts dominate (73–95% of cuts)**. The rest are short directional motion-blur transitions. No fades to black, no flashes (10/10).
4. **No zoom or punch-in keyframing.** Motion comes from the footage itself (10/10).
5. **One caption style:** small, white, bold italic, all-caps geometric sans with a soft shadow; 2 lines max; centred at 60–64% of frame height; revealed by a feathered left-to-right wipe synced to the voice (10/10).
6. **Wall-to-wall single narration:** pauses cut to ~0.10–0.15 s, speech fills ~76–92% of runtime, fast ~200+ wpm delivery (10/10).
7. **Loud, flat master:** about −8 LUFS, LRA ≤2 LU (9/10; zMpEn is −11.4 LUFS with LRA 6.7), true peak above 0 dBTP (10/10).
8. **Quiet, unducked music bed** about 18 dB below the voice; near-mono mix (10/10). *Re-measured 2026-12-03: the bed sits about 12–13 dB under the voice once its mono part is counted, and is about 6 dB louder in non-narrated stretches. See [references/audio-bgm.md](references/audio-bgm.md).*
9. **Soft "edit grade":** lifted blacks (p5 > 20), no vignette, moderate saturation, AI-style sharpening (10/10).
10. **Fastest cutting in the first 15–30 s**, steadier through the middle (8/10).
11. **Thumbnail = raw in-video frame**, centre-weighted, no added design (10/10). It is usually a shocked close-up or a glowing spectacle shot with a warm palette (8/10).
12. **No branding:** no logo, watermark, intro, end card, or subscribe prompt (10/10).

### Anti-patterns (never seen in any of the 10)
- Vertical 9:16 canvas, letterbox or "blurred top/bottom" frames, split screens, picture-in-picture.
- Presenter or face-cam, A-roll, screen recordings, memes, stock footage, emoji, stickers, maps.
- Punch-in zooms on beats, shake effects, glitch, RGB split, light leaks, film grain overlays, vignettes.
- Dip-to-black, white flashes, spin or zoom transitions, slide-in graphics.
- Large word-by-word captions, coloured keyword highlights, outlined or stroked text, captions in the top or bottom thirds, lower thirds, callout boxes, on-screen titles or chapter cards.
- Loud whoosh-on-every-cut SFX packs, risers into every beat, bass drops, obvious sidechain pumping.
- Designed thumbnails: big text, arrows, circles, cutout subjects with strokes or glows, composite backgrounds, face retouching.
- Channel branding of any kind.

## Reference files (load only the one you need)

| Area | File | What's in it |
|---|---|---|
| Scripts & narration | [references/scripts.md](references/scripts.md) | The "But" engine, beat map, hook formulas, transitions, language rules, original-clip use, endings, film and stretch selection, workflow, output format, self-check (top 50 Shorts) |
| Titles | [references/titles.md](references/titles.md) | Title eras, archetypes and performance lifts, length sweet spot, formatting, title–hook–thumbnail division of labour (135 Shorts) |
| Thumbnails | [references/thumbnails.md](references/thumbnails.md) | Raw in-video frame: which frame, expressions, palette |
| Description & tags | [references/description-tags.md](references/description-tags.md) | Description format, hashtags, tags |
| Visual editing | [references/visual-editing.md](references/visual-editing.md) | 1:1 canvas, shot-length distribution, transitions, jump cuts, framing, wipe captions, grade (with method notes and per-video table) |
| Audio & BGM | [references/audio-bgm.md](references/audio-bgm.md) | Loud flat master, narration pacing, music bed level and ducking (measured), SFX, film-audio bursts |

## Workflow

1. **Pick the film:** Copyright Gate 0 first (release window, studio tier). Then rank the films that pass by the evidence in [references/scripts.md](references/scripts.md) §10: prefer films critics were lukewarm on, and don't pick for fame.
2. **Script:** [references/scripts.md](references/scripts.md) (Copyright Gate 1 applies).
3. **Edit:** build with the `video-editor` skill using [references/visual-editing.md](references/visual-editing.md) and [references/audio-bgm.md](references/audio-bgm.md), then apply the channel brand file's exceptions. Log Copyright Gates 2–4.
4. **Package:** write titles with the [references/titles.md](references/titles.md) §10 workflow (5 archetype candidates, 10-point rubric, ship at 8/10 or above): 5–8-word taglines, no film or franchise names, **zero hashtags**. The description is `Official Title (Year)` plus 2–4 sentences ([references/description-tags.md](references/description-tags.md)). Thumbnail: [references/thumbnails.md](references/thumbnails.md).

## Sources and refresh

- **Corpora (gitignored):** `niches/movie-recaps/research/videos/yandou-stories/` (10 Shorts: visual, audio, thumbnails), `niches/movie-recaps/research/scripts/yandou-stories-top-50.txt`, `niches/movie-recaps/research/metadata/yandou-stories/`.
- **To refresh or extend an area,** use the `channel-research` skill.
