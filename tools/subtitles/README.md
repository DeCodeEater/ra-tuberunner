# Film subtitles (`opensubtitles.py`)

**Who reads this:** whoever sets up a new recap project and needs the film's subtitles (the user, Claude, Gemini).
**What it does:** searches OpenSubtitles for a film, ranks the results, and saves the best English `.srt` into the project. OpenSubtitles is our subtitle source (user decision, 2026-12-09).

## Setup

Put the key in the repo's `.env` (gitignored) as `OPENSUBTITLES_API_KEY`. Without a login, OpenSubtitles allows only a few downloads a day. Add `OPENSUBTITLES_USERNAME` and `OPENSUBTITLES_PASSWORD` to raise that. Searching is free; only `download` counts.

## Use

Run from the repo root. Always pass `--env-file .env`, because the script doesn't load it itself.

```
uv run --env-file .env python tools/subtitles/opensubtitles.py search "The Intouchables" --year 2011 --video "D:/Movies/film.mkv"
uv run --env-file .env python tools/subtitles/opensubtitles.py download "The Intouchables" --year 2011 --video "D:/Movies/film.mkv" --out niches/<niche>/channels/<channel>/projects/long/<name>/media/transcript.srt
```

- **`--video`:** give the local film file whenever you have it. The tool hashes it, and subtitles made for that exact release show `yes` in the `hash` column. Those line up with no shift. Re-encodes (x265, dubbed versions) usually have no match.
- **No hash match?** Compare the `fps` column with the film's. A 23.976 subtitle on a 24 fps film drifts, so line it up before using its timestamps (see the Intouchables BRIEF for an example shift).
- **`--pick N`** downloads rank N from `search`. **`--file-id`** downloads one file directly. **`--imdb tt…`** chooses the film exactly when the title is ambiguous. **`--hi`** prefers SDH subtitles (with sound tags).
- **Ranking:** hash match, then human-made over machine/AI, then single-file over multi-CD, then trusted uploader, then non-HI (unless `--hi`), then most downloaded.
- **What it writes:** the `.srt` as UTF-8 with LF line endings, plus `<out>.json` recording the release, fps, file id and hash match, for the project BRIEF. It refuses to overwrite an existing file unless you pass `--force`.

Tests (offline): `uv run pytest tests/test_opensubtitles.py`.
