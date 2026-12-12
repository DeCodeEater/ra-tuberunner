---
name: movie-recaps-longform
description: Playbook for long-form 16:9 movie/TV recap videos in the movie-recaps niche, measured from Movie Recaps (@movierecapsofficial). Use when writing, outlining, planning, editing, packaging, QC-ing, or reviewing a long-form recap - narration scripts, titles, text-free thumbnails, descriptions and tags, cut rhythm and transitions, on-screen text, gore censorship FX, and the narration/music mix. Always pair it with the channel's long-form brand file (Ra Movie Recaps - brand/long-form.md).
---

# Movie Recaps Long-Form Playbook

What works in long-form movie/TV recaps, measured from competitors. This is **niche knowledge**, shared by every channel in the movie-recaps niche. Each channel's brand file records where that channel deliberately differs.

## Precedence (read first)

This playbook describes **what the competitor does** and the copyright-safe way to do it. What we ship is decided in this order:

1. **Copyright:** [policies/copyright-core.md](../../../policies/copyright-core.md), [niches/movie-recaps/COPYRIGHT_SAFETY.md](../../../niches/movie-recaps/COPYRIGHT_SAFETY.md) and [AGENTS.md](../../../AGENTS.md) always win. The competitor runs ~100% raw footage in near-chronological order with zero commentary. We match that inside copyright-core's cutting limits (2-second clips), and our rulebook still requires H7/G1 commentary. Run the gates as usual.
2. **The channel's brand file** (Ra Movie Recaps: [brand/long-form.md](../../../niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md)): name, watermark, end card, fonts, accent, loudness, narrator voice. When a reference file says "brand/long-form.md §N", it means the active channel's long-form brand file. Never copy a competitor's watermark text, end card asset, or music bed.
3. **This playbook:** everything else. In the reference tables, "our target / our rule" means the copyright-safe default for any channel in this niche.

## The style in one paragraph

Fast, invisible editing that never looks "edited": **a cut every ~1.5 s, about 1 in 4 a 4–5-frame dissolve**, native film framing and color left untouched, **no captions, no zooms, no SFX, no graphics**, a single calm narrator over one quiet dark-ambient bed, graphic violence turned **black-and-white**, four tiny text elements (the competitor's title card, name tags, watermark, end card; Ra drops the title card and adds chapter cards), and **text-free thumbnails that look like one bright, impossible frame from a big-budget film**. The script is a continuous, chronological, indirect-speech retelling that opens on a screenplay-style slugline ("In 2035, ...") with zero dead air.

## Reference files (load only the one you need)

Every file fits one Antigravity read (800 lines / 45 KiB). The script rules come in two files: read both before drafting.

| Area | File | What's in it |
|---|---|---|
| Scripts & narration | [references/scripts.md](references/scripts.md) | Runtime and word budgets, WPM and pause cadence, slugline opening, 0:00–1:30 hook window, our own retention data (premise by ~1:00, §4.2.1), beat map, flashback and TV-season rules, Gate 1 commentary overrides, anti-patterns (§9), workflow and rubric (§10) (50 transcripts) |
| Scripts, part 2 | [references/scripts-prose.md](references/scripts-prose.md) | §5–§7: sentence length, connectors, indirect speech, cast economy, monetization-safe euphemisms, tone, the 5-layer packaging split |
| Titles | [references/titles.md](references/titles.md) | 5 archetypes, anatomy, connectors, numbers, formatting, title–thumbnail pairing, draft-and-score workflow (1,215 titles) |
| Thumbnails | [references/thumbnails.md](references/thumbnails.md) | Text-free cinema still: non-negotiables, composition archetypes, color/exposure targets, production tiers, deliverable format, checklist |
| Description & tags | [references/description-tags.md](references/description-tags.md) | Description length and structure, template lines, links, tags, hashtags, chapters |
| Visual editing | [references/visual-editing.md](references/visual-editing.md) | Cut rhythm, transitions, framing/color/speed, censorship FX, the 4 on-screen text elements, editing QC checklist, anti-patterns |
| Audio & BGM | [references/audio-bgm.md](references/audio-bgm.md) | Narration, music bed level and ducking (measured), SFX, loudness |
| Evidence | [references/evidence/](references/evidence/) | The forensic visual audit ([part 1](references/evidence/movierecaps-visual-audit.md): editing; [part 2](references/evidence/movierecaps-visual-audit-2.md): thumbnails, signature rules, per-video tables), the script corpus method and data ([movierecaps-scripts-data.md](references/evidence/movierecaps-scripts-data.md)) and the transitions study. Open them when you need a number the area files don't give |

## Workflow

1. **Script:** follow [references/scripts.md](references/scripts.md) §10: the 6-stage workflow (10.2), the output and inline-cue format (10.3), and the 12-point rubric (10.4; ship at 10/12 or above with zero Gate 1 FAILs). The engine is continuous, present-tense, indirect-speech narration with **no original film audio**. Gate 1 still comes from the niche rulebook: thesis, a commentary beat about every 60 s, selective compression. Commentary voice follows the channel (Ra, since 2026-12-03: Movie Recaps' own calm narrator voice).
2. **Edit:** follow the channel's order of work (Ra: CHANNEL.md, "How we edit": the cut lives in ChatCut). [references/visual-editing.md](references/visual-editing.md) and [references/audio-bgm.md](references/audio-bgm.md) set the style. Log Copyright Gates 2–4.
3. **Package:** [references/titles.md](references/titles.md) §8 workflow (5 archetype candidates, 10-point score), [references/thumbnails.md](references/thumbnails.md), and a one-sentence spoiler-free description ([references/description-tags.md](references/description-tags.md)). The title, thumbnail and opening 60 s must not repeat each other.

## Sources and refresh

- **Corpora (gitignored):** `niches/movie-recaps/research/videos/movierecapsofficial-recent-top-10/` (visual, audio, thumbnails), `niches/movie-recaps/research/titles/movierecapsofficial/`, `niches/movie-recaps/research/scripts/movierecapsofficial-recent-top-50.txt`, `niches/movie-recaps/research/metadata/movierecapsofficial/`.
- **Rebuild the video corpus exactly:** `uv run python tools/research/fetch_competitor_videos.py https://www.youtube.com/@movierecapsofficial --top-n 10 --recent-n 0 --max-scan 50 --include-all-assets --out-dir "niches/movie-recaps/research/videos/movierecapsofficial-recent-top-10"`, then `uv run python tools/research/analyze_audio_bgm.py niches/movie-recaps/research/videos/movierecapsofficial-recent-top-10`.
- **To refresh or extend an area,** use the `channel-research` skill. It says which tool feeds which reference file and how to write findings back here.
