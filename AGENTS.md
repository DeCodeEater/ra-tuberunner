# Project Rules

This workspace is a multi-channel YouTube research, scripting and editing toolkit, organized as **niche > channel > format**. A niche (`niches/<niche>/`) holds what its channels share: the copyright rulebook and competitor research. Each channel inside it (`channels/<channel>/`) has its own rules, brand and projects, split into long-form and Shorts. The tools and generic skills are shared across everything.

## MANDATORY: Identify the channel first

Before any script, edit, thumbnail, title, upload or competitor-research task:

1. **Work out which channel it is for** from the request or the project path (`niches/<niche>/channels/<channel>/...`). If it's unclear, ask. For competitor research alone, the niche is enough.
2. **Read that channel's `CHANNEL.md` in full and follow it.** It lists the channel's copyright rulebook, gate procedure, brand files, skills and precedence. Its rules are as binding as this file.
3. **Never apply one channel's brand, voice or style skills to another channel**, even in the same niche.

| Niche | Channel | Entry point | Formats |
|---|---|---|---|
| [movie-recaps](niches/movie-recaps/NICHE.md) | Ra Movie Recaps | [CHANNEL.md](niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md) | Long-form recaps, Yandou-style Shorts |

## Copyright core (every channel)

[policies/copyright-core.md](policies/copyright-core.md) holds the cutting rules for any video that uses third-party footage or audio. Read it before cutting. The summary:

- **No single uninterrupted source clip (video or source audio) may play for 5.0 s or longer.**
- A forward jump within the same source shot needs at least **1.0 s** skipped in source, so no unbroken segment reaches 5.0 s.
- `check.py` `copyright_cut_safety` must pass before upload.

Niche rulebooks add gates on top. If any two rules disagree, the stricter one wins. A channel's `CHANNEL.md` records any target it relaxes, and never relaxes the 5-second ceiling.

## Workspace layout

| Path | What it holds |
|---|---|
| `niches/<niche>/` | `NICHE.md`, `COPYRIGHT_SAFETY.md` (that niche's risks), `research/` (competitor downloads, gitignored) |
| `niches/<niche>/channels/<channel>/` | `CHANNEL.md`, `brand/` (`long-form.md`, `short-form.md`, `assets/`), `projects/long/<name>/`, `projects/shorts/<name>/` |
| `policies/` | Rules shared by every niche and channel |
| `tools/research/` | Competitor fetchers. Run from the repo root with `uv run python tools/research/<script>.py`. Pass `--niche <niche>` to file output under that niche's `research/` |
| `.agents/skills/` | Generic skills (`video-recap`, `video-reference`, `competitor-video-research`) and channel skills, prefixed with the channel (`ra-...`) |
| `tests/` | `uv run pytest` |

## Adding a niche or channel

- **New niche:** create `niches/<niche>/` with `NICHE.md`, a `COPYRIGHT_SAFETY.md` written for that niche's risks, and `channels/`. Copy `niches/movie-recaps/` as the template.
- **New channel:** create `niches/<niche>/channels/<channel>/` with `CHANNEL.md`, `brand/long-form.md`, `brand/short-form.md`, `brand/assets/`, `projects/long/` and `projects/shorts/`. Copy `niches/movie-recaps/channels/ra-movie-recaps/` as the template. Prefix the channel's skills with a short channel tag (`ra-` for Ra Movie Recaps).
- Add a row to the table above, and to the niche's `NICHE.md`.
