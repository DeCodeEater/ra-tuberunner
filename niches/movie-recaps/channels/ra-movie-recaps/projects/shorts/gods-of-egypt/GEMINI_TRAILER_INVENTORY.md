# Task for Gemini: trailer shot inventory for Gods of Egypt (Copyright Gate 0, G0.3)

**From:** Claude, 2026-12-06. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first.

## Why

Trailers are registered with Content ID as their own short reference files, so a few seconds of trailer shots can match a large share of that reference (the "trailer trap", `niches/movie-recaps/COPYRIGHT_SAFETY.md` §8). G0.3 needs a list of the film shots that appear in the official trailers, with **source (.mkv) timestamps**. That way Claude can keep trailer shots brief and never back to back when building the edit (G1.7, G2.6). The user chose to hand this to you on 2026-12-06.

The Short covers the **coronation coup**: source **627–1093 s** (10:27 → 18:13). Set arrives, gives Horus the horn, the army marches in, Set kills Osiris, Horus and Set fight and transform, and Set tears out Horus's eyes and spares him. The inventory only matters inside that range, but note any trailer shot from anywhere in the film if it's quick to do.

## Inputs

- **Trailers (official, from TMDB):** https://www.youtube.com/watch?v=cMVxECWC-vk and https://www.youtube.com/watch?v=tuVg_6UaQsU. Download them into `niches/movie-recaps/research/2026-12-06-goe-trailers/` (gitignored), with a short `README.md` per AGENTS.md handoff rule 2.
- **Film:** `D:\Movies\Movies\Gods.of.Egypt.2016.1080p.10bit.BluRay.8CH.x265.HEVC-PSA.mkv` (23.976 fps, 1920x800). Use **its** timestamps.
- **Subtitles:** `Gods.of.Egypt.2016.720p.BluRay.x264-DRONES-HI.srt` in this folder. It lines up with the .mkv (no offset), so you can use dialogue to locate shots.
- **Existing contact sheets** of the segment (4 s spacing): `media/frames/coup_625_745.jpg`, `coup_745_865.jpg`, `coup_865_985.jpg`, `coup_985_1100.jpg`.
- Follow the AGENTS.md media-size rules: watch 480–540p proxies of the trailers, never the raw files.

## What to log

### 1. Trailer shot list (the main deliverable)

One row per trailer shot that comes from the film's 627–1093 s range:

| Column | What goes in it |
|---|---|
| Trailer | A (cMVxECWC-vk) or B (tuVg_6UaQsU) |
| Trailer time (s) | Start–end inside the trailer |
| Film time (s) | Start–end in the .mkv, to 0.5 s |
| What it shows | Short description (for example "Set's soldiers raise glowing shields", "Horus's eyes torn out, blue glow") |
| Audio reused? | Whether the trailer plays the film's own dialogue or sound over this shot (quote any line) |

### 2. Hot zones

A short list of film ranges inside 627–1093 s that are covered by **two or more** trailer shots, or that appear in both trailers. Claude will keep at most one brief clip from each.

### 3. Trailer dialogue in our planned film lines

The script plans three short film-audio lines. Say whether each one is heard in either trailer:

- "I love you, too, brother." (774.6–776.2)
- "Bow before me or die." (808.4–810.9)
- "You're not fit to be King." (~1022.9–1024.6)

### 4. Shots elsewhere in the film (optional)

If it's quick, list any other film shots in the trailers with rough .mkv times.

## Rules

- **Tag every claim [measured] or [observed].** Timestamps are [measured]. Matches you judged by eye are [observed]; mark any you're unsure of as "probable".
- **Don't guess.** If a trailer shot is a VFX variant or an alternate take you can't place in the film, list it as "not found in film" with the trailer time.
- **Don't write narration or edit plans.** Claude uses your list in the edit plan.

## Deliverable

Save **`MEDIA_NOTES.md`** in this project folder (`projects/shorts/gods-of-egypt/`) with a section `## G0.3 Trailer inventory` holding sections 1–4 above. At the top, add who ran it, the date, and the method.

## Ownership

- **Don't edit** `BRIEF.md`, `SCRIPT_NOTES.md`, `EDIT_PLAN.md`, `timeline.json` or any other `GEMINI_*.md`. Claude updates the G0.3 row in `BRIEF.md` from your notes.
