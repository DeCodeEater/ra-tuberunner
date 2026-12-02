# Project Rules

This workspace is a multi-channel YouTube research, scripting and editing toolkit. Each channel we run has its own folder under `channels/` with its rules, brand, research and projects. The tools and generic skills are shared.

## MANDATORY: Identify the channel first

Before any script, edit, thumbnail, title, upload or competitor-research task:

1. **Work out which channel it is for** from the request or the project path (`channels/<channel>/...`). If it's unclear, ask.
2. **Read that channel's `CHANNEL.md` in full and follow it.** It lists the channel's copyright rulebook, gate procedure, brand files, skills and precedence. Its rules are as binding as this file.
3. **Never apply one channel's brand, voice or style skills to another channel.**

| Channel | Entry point | Formats |
|---|---|---|
| Ra Movie Recaps | [channels/ra-movie-recaps/CHANNEL.md](channels/ra-movie-recaps/CHANNEL.md) | Long-form recaps, Yandou-style Shorts |

## Copyright core (every channel)

[policies/copyright-core.md](policies/copyright-core.md) holds the cutting rules for any video that uses third-party footage or audio. Read it before cutting. The summary:

- **No single uninterrupted source clip (video or source audio) may play for 5.0 s or longer.**
- A forward jump within the same source shot needs at least **1.0 s** skipped in source, so no unbroken segment reaches 5.0 s.
- `check.py` `copyright_cut_safety` must pass before upload.

Channel rulebooks add gates on top. If any two rules disagree, the stricter one wins. A channel's `CHANNEL.md` records any target it relaxes, and never relaxes the 5-second ceiling.

## Workspace layout

| Path | What it holds |
|---|---|
| `channels/<channel>/` | `CHANNEL.md`, `COPYRIGHT_SAFETY.md`, `brand/`, `projects/{long,shorts}/<name>/`, `research/` (gitignored) |
| `policies/` | Rules shared by every channel |
| `tools/research/` | Competitor fetchers. Run from the repo root with `uv run python tools/research/<script>.py`. Pass `--for-channel <channel>` to file output under that channel's `research/` |
| `.agents/skills/` | Generic skills (`video-recap`, `video-reference`, `competitor-video-research`) and channel skills, prefixed with the channel (`ra-...`) |
| `tests/` | `uv run pytest` |

## Adding a channel

1. Create `channels/<slug>/` with `CHANNEL.md`, `COPYRIGHT_SAFETY.md` (that niche's risks), `brand/long-form.md`, `brand/short-form.md`, `brand/assets/`, `projects/long/`, `projects/shorts/`. Use `channels/ra-movie-recaps/` as the template.
2. Prefix the channel's skills with a short channel tag (`ra-` for Ra Movie Recaps).
3. Add a row to the channel table above.
