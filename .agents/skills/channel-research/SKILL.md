---
name: channel-research
user-invocable: true
description: Research a YouTube channel (usually a competitor in one of our niches) across titles, thumbnails, descriptions and tags, scripts, visual editing, and audio/BGM, then write the findings into that niche's playbook skill. Use when asked to study, audit, reverse-engineer, benchmark, or refresh research on a channel or niche, or to fill a gap in a playbook.
---

# Channel Research

This is the **method** skill: how to study a channel and where the results go. It works for any niche.

## Where results go (three layers)

| Layer | Answers | Lives in | Who changes it |
|---|---|---|---|
| **Method** | *How* do we study a channel? | this skill | improve it when a method proves wrong |
| **Playbook** | *What works* in a niche, per format? | `.agents/skills/<niche>-shorts/` → `references/<area>.md` (in this repo; long-form playbooks live in their own repos) | **research writes here** |
| **Brand** | What does *our channel* choose? | `niches/<niche>/channels/<channel>/brand/` | **the user decides.** Research never edits brand files; flag conflicts instead |

Raw downloads go to `niches/<niche>/research/` (gitignored). Never commit them.

## Areas, tools and files

All tools run from the repo root as `uv run python tools/research/<tool>.py ... --niche <niche>`.

| Area | Tool | Raw output (`niches/<niche>/research/...`) | Method guide | Playbook file |
|---|---|---|---|---|
| Titles | `fetch_competitor_titles.py` | `titles/<slug>/` | [references/titles.md](references/titles.md) | `references/titles.md` |
| Thumbnails | `fetch_competitor_thumbnails.py`, or `fetch_competitor_videos.py --with-thumbnails` | `thumbnails/<slug>/`, `videos/<slug>/thumbnails/` | [references/thumbnails.md](references/thumbnails.md) | `references/thumbnails.md` |
| Description & tags | `fetch_competitor_metadata.py` | `metadata/<slug>/` | [references/description-tags.md](references/description-tags.md) | `references/description-tags.md` |
| Scripts | `fetch_competitor_scripts.py` | `scripts/<file>.txt` | [references/scripts.md](references/scripts.md) | `references/scripts.md` |
| Visual editing | `fetch_competitor_videos.py` (runs `analyze_reference.py`) | `videos/<slug>/` | [references/visual-editing.md](references/visual-editing.md) | `references/visual-editing.md` |
| Audio & BGM | `fetch_competitor_videos.py`, then `analyze_audio_bgm.py` | `videos/<slug>/analysis/<id>/audio_bgm.json` | [references/audio-bgm.md](references/audio-bgm.md) | `references/audio-bgm.md` |

## Workflow

1. **Scope.** Which niche, which format (long-form: `--content-type videos`; Shorts: `--content-type shorts`), which competitor(s), which areas. Read the playbook first: note what's already measured, the corpus dates, and any gaps marked "not yet researched".
2. **Sample.** Compare **top-watched vs most-recent** so you can separate what made the hits from what the channel does now. Defaults: 5 + 5 for heavy downloads (video, audio, visual), 25 + 25 for light metadata, the full catalog for titles, 50 transcripts for scripts. Use `--max-scan N` to restrict "top-watched" to the last N uploads when the channel's style has changed.
3. **Fetch and measure** with the area's tool (see its method guide).
4. **Inspect.** Read the generated summaries, look at contact sheets and level plots, and spot-check numbers against the footage. Label every claim **[measured]** (tool output), **[observed]** (seen or heard by you), or **[inferred]** (a reasonable reading, not proven).
5. **Write into the playbook's area file.** Start with a corpus line: competitor, n, date range, tool, run date. Give medians with ranges. Keep "our target" for copyright-safe defaults only. Put long per-video tables in the playbook's `references/evidence/`. Keep the playbook's `SKILL.md` summary in sync if a headline number changes.
6. **Flag brand impacts.** If a finding contradicts a channel's brand file (e.g., a different bed level), tell the user and quote both numbers. Don't edit the brand file.
7. **Report back:** what changed, the confidence, and the remaining gaps.

## Rules

- **Analysis only.** Competitor footage, audio, titles and thumbnails are for measurement. Never reuse them in our videos. Quote a competitor's titles or lines only as short, labelled pattern examples.
- **Spoiler-light craft.** Playbooks hold transferable patterns (rhythm, structure, levels, layouts), not plot summaries or character lists.
- **Be gentle with YouTube.** 360p downloads, modest samples, and the built-in caches (`.cache/`). Re-fetch only with the `--refresh-*` flags.
- **Copyright gates still apply** to anything we make from the findings. A playbook never overrides `.agents/rules/core-copyright.md` or the niche's `COPYRIGHT_SAFETY.md`.
