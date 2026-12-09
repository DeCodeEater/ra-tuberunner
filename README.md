# Ra Tuberunner

A multi-channel toolkit for researching competitors, then writing, editing and packaging YouTube videos (long-form and Shorts). Work is organized as **niche > channel > format**. A niche holds what its channels share (the copyright rulebook, competitor research). Each channel holds its own brand and projects, split into long-form and Shorts. The research tools and the editing engine are shared.

## Layout

```text
AGENTS.md                        # agent entry point: pick the channel, then read its CHANNEL.md
policies/copyright-core.md       # cutting rules every channel follows (2-second clips, 3-second forward skips)
tools/research/                  # competitor research tools (titles, thumbnails, metadata, scripts, videos, BGM)
tools/subtitles/                 # film subtitles from OpenSubtitles
tools/analytics/                 # our own channels' YouTube analytics and post-mortems
tools/captions/                  # Shorts captions (After Effects script, Remotion fallback)
.agents/skills/
  channel-research/              # METHOD: how to research a channel, one guide per area
  movie-recaps-longform/         # PLAYBOOK: what works in long-form movie recaps, one file per area
  movie-recaps-shorts/           # PLAYBOOK: what works in movie-recap Shorts
  documentary-longform/          # PLAYBOOK: long-form documentary baseline and competitor research
  documentary-shorts/            # PLAYBOOK: documentary Shorts scaffold
  dossier-*/                     # PRODUCTION: Remotion archival-dossier script, style, sync, toolkit, pipeline
  video-editor/  video-analyzer/ # edit checks (chatcut_check, check), TTS, renderer; reference-video analysis
niches/
  movie-recaps/
    NICHE.md                     # what the niche shares, which channels are in it
    COPYRIGHT_SAFETY.md          # movie/TV copyright rulebook with Gate 0-5 checklists
    research/                    # competitor downloads (gitignored)
    channels/
      ra-movie-recaps/           # Ra Movie Recaps
        CHANNEL.md               # what the channel makes, which rules and skills apply
        brand/                   # BRAND: long-form.md, short-form.md (Ra's own choices), assets/
        projects/long/<film>/    # one folder per long-form recap
        projects/shorts/<film>/  # one folder per Short
  documentary/
    NICHE.md                     # documentary niche overview and shared tools
    COPYRIGHT_SAFETY.md          # archival sourcing, AI-visual, and YPP Gate 0-5 checklists
    WORKFLOW.md                  # 8-stage dossier production workflow and Style Bible
    _ledger.md                   # anti-template ledger (topics, grammars, seeds, camera paths)
    engine/                      # Remotion 2D archival-dossier engine
    tools/                       # setup, voice trim/align, print prep, basemaps, textures, SFX, mix, render
    examples/_example-ww2/       # calibration reference
    research/                    # competitor downloads (gitignored)
    channels/                    # documentary channels (create from ra-movie-recaps template)
tests/
```

Knowledge sits in three layers: **method** (how to research: `channel-research`), **playbook** (what works in a niche, per format: `<niche>-longform`, `<niche>-shorts`), and **brand** (what our channel chooses: `niches/<niche>/channels/<channel>/brand/`). Research updates playbooks; only you decide brand. See [AGENTS.md](AGENTS.md).

**Research tools** (`tools/research/`; each takes `--niche <niche>`, default `movie-recaps`, and writes under `niches/<niche>/research/`):

- **`fetch_competitor_titles.py`**: scans a channel's full upload list (via `yt-dlp`), compares all-time top and recent titles, and exports `manifest.json`, `top_titles.txt`, and `analysis_report.md` for title-pattern research.
- **`fetch_competitor_thumbnails.py`**: downloads the top-viewed thumbnails of a channel (via `yt-dlp` and `pillow`), builds a manifest/index, and renders numbered contact sheets for visual style research.
- **`fetch_competitor_metadata.py`**: reads descriptions, tags, hashtags, chapters, and categories for a channel's top and recent videos (no download) and writes `report.md`, `descriptions.txt`, and `manifest.json`.
- **`fetch_competitor_scripts.py`**: pulls the transcripts of a channel's most-viewed videos (via `yt-dlp`) into one text file for style research.
- **`fetch_competitor_videos.py`**: downloads a channel's top-watched and most-recent videos in compact low-res MP4 (`360p` default, deduplicated on overlap) and runs `analyze_reference.py` locally to produce `manifest.json`, `summary.md`, `reference_metrics.json`, and `contact_sheet.jpg` grids.
- **`analyze_audio_bgm.py`**: measures the music bed of downloaded videos with a mid/side split: voice and music share, bed level under the voice, ducking, music segments, and tempo. Writes per-video JSON and level plots plus `audio_bgm_summary.md`.

**Skills:**

- **`.agents/skills/channel-research/`** (method): how to research a channel across titles, thumbnails, description and tags, scripts, visual editing, and audio/BGM, and how to write the findings into a niche playbook.
- **`.agents/skills/movie-recaps-longform/`** (playbook): long-form movie/TV recaps, measured from Movie Recaps (`@movierecapsofficial`). One reference file per area, plus the full forensic visual audit in `references/evidence/`.
- **`.agents/skills/movie-recaps-shorts/`** (playbook): movie-recap Shorts, measured from 烟斗侃故事 (Yandou Stories). One reference file per area.
- **`.agents/skills/documentary-longform/` & `documentary-shorts/`** (playbooks) + **`dossier-*`** (`dossier-script`, `dossier-style`, `dossier-voice-sync`, `dossier-creative-toolkit`, `dossier-pipeline`): archival-dossier documentary workflow, Remotion components, voice sync, and build pipeline.
- **`.agents/skills/video-editor/`**: the edit's tools. `chatcut_check.py` runs the copyright cutting rules on a ChatCut timeline (the editor of record), `check.py` does the same plus render QC on a `timeline.json`, `tts.py` synthesizes and measures narration, and `render.py` is an optional ffmpeg renderer.
- **`.agents/skills/video-analyzer/`**: breaks down the pacing, loudness, and shot rhythm of a finished reference video.

**Documentary niche** ([NICHE.md](niches/documentary/NICHE.md)):

- **[`WORKFLOW.md`](niches/documentary/WORKFLOW.md)** & **[`COPYRIGHT_SAFETY.md`](niches/documentary/COPYRIGHT_SAFETY.md)**: 8-stage archival-dossier workflow, Style Bible, and documentary Gate 0–5 safety rules, backed by the Remotion engine in `niches/documentary/engine/` and tools in `niches/documentary/tools/`.

**Ra Movie Recaps** ([CHANNEL.md](niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md)):

- **[`brand/long-form.md`](niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md)**: the channel's brand tokens (colors, fonts, watermark, chapter cards, end card, loudness) and where we deliberately differ from the competitor.
- **[`brand/short-form.md`](niches/movie-recaps/channels/ra-movie-recaps/brand/short-form.md)**: Ra's Shorts decisions on top of the Shorts playbook (film-audio lines, loudness, captions).

**Movie Recaps niche** ([NICHE.md](niches/movie-recaps/NICHE.md)), shared by every channel in it:

- **[`COPYRIGHT_SAFETY.md`](niches/movie-recaps/COPYRIGHT_SAFETY.md)**: the copyright rulebook every recap must pass. It has phase-by-phase gate checklists covering project selection, script writing, timeline, audio, post-render QC, and upload, plus background on how YouTube Content ID and claims work.

To add a niche or channel, follow "Adding a niche or channel" in [AGENTS.md](AGENTS.md).

The workspace is driven by two AI agents, Claude Code and Gemini (Antigravity), with the user approving the script and the hook and making the picture pass in ChatCut. Who does what: [AGENTS.md](AGENTS.md); the order of work: the channel's `CHANNEL.md`. You can also run every script by hand (see below).

## Dependencies (install checklist for humans and AI agents)

> **For an AI agent setting this repo up:** work through this section top to bottom. Run each "verify" command; if it fails, run the install command for the user's OS, then re-verify. Ask the user before installing the **optional** items, since each one only enables one feature.

### 1. Required

| # | Dependency | Why | Verify | Windows | macOS | Debian/Ubuntu |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Git** | clone the repo | `git --version` | `winget install Git.Git` | `xcode-select --install` | `sudo apt install git` |
| 2 | **uv** (Python manager) | installs Python 3.13 and the Python packages | `uv --version` | `winget install astral-sh.uv` | `brew install uv` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| 3 | **Python 3.13+** | runs every script | `uv run python --version` | installed automatically by `uv sync` | same | same |
| 4 | **ffmpeg + ffprobe** (full build, on `PATH`) | probing, cutting, rendering, loudness, subtitles, QC: every video script | `ffmpeg -version` and `ffprobe -version` | `winget install Gyan.FFmpeg` | `brew install ffmpeg` | `sudo apt install ffmpeg` |

ffmpeg must include these filters: `ass`, `subtitles`, `drawtext`, `loudnorm`, `alimiter`, plus the `libx264` and `libvpx-vp9` codecs. The packages above include all of them. To check:

```bash
ffmpeg -hide_banner -filters | grep -E " (ass|subtitles|drawtext|loudnorm|alimiter) "
ffmpeg -hide_banner -encoders | grep -E "libx264|libvpx-vp9"
```

(PowerShell: replace `grep -E` with `Select-String`.) After installing ffmpeg on Windows, **open a new terminal** so `PATH` picks it up.

### 2. Python packages (automatic)

`uv sync` installs everything in [pyproject.toml](pyproject.toml) into `.venv/`:

- `yt-dlp`: downloads YouTube metadata and transcripts (`fetch_competitor_scripts.py`)
- `pillow`: thumbnail contact sheets and BGM level plots
- `numpy`: audio analysis in `analyze_audio_bgm.py`
- `pytest` (dev): the test suite

Always run scripts through `uv run ...` so they use `.venv`. Note that `uv sync` removes any package in `.venv` that isn't in `pyproject.toml`, so install extras (like Whisper below) **after** syncing, and again after any later `uv sync`.

### 3. Optional (by feature)

| Feature | Dependency | Verify | Install |
| --- | --- | --- | --- |
| **Offline narration voice** (`tts.py --engine local`) | macOS `say` (built in), or `espeak-ng` | `espeak-ng --version` | Windows: `winget install eSpeak-NG.eSpeak-NG` · Linux: `sudo apt install espeak-ng` |
| **Cloud narration voice** (`tts.py --engine fish/openai/indextts`) | An API key | `.env` filled in | Fish Audio: <https://fish.audio> → API key into `FISH_API_KEY` (and `FISH_VOICE_ID`). OpenAI: `OPENAI_API_KEY` |
| **Remotion** (chapter cards in `brand/motion/`, caption fallback in `tools/captions/`) | **Node.js 18+** with `npm`/`npx` | `node --version` | Windows: `winget install OpenJS.NodeJS.LTS` · macOS: `brew install node` · Linux: `sudo apt install nodejs npm` |
| **ChatCut desktop** (the editor of record) | ChatCut app with its MCP server | n/a | Install from ChatCut; agents use the `chatcut_desktop` MCP tools |
| **Chinese/CJK text** in overlays and subtitles | A CJK font | n/a | Windows and macOS: built in (Microsoft YaHei / PingFang). Linux: `sudo apt install fonts-noto-cjk` |

### 4. Verify the whole setup

```bash
uv sync
uv run pytest                                               # expect: all tests pass
uv run python .agents/skills/video-editor/scripts/probe.py --help
uv run python tools/research/fetch_competitor_scripts.py --help
```

### Platform notes

Developed and tested on Windows 11. macOS and Linux should work for the core scripts (font paths for both are built in) but haven't been tested.

## Setup

```bash
git clone https://github.com/DeCodeEater/ra-tuberunner.git
cd ra-tuberunner
uv sync                      # creates .venv with Python 3.13 and all Python deps
cp .env.example .env         # optional: only for cloud TTS/ASR
uv run pytest                # sanity check
```

To regenerate the competitor transcripts the `movie-recaps-shorts` scripts reference skill learns from (they are not included in the repo), run:

```bash
uv run python tools/research/fetch_competitor_scripts.py   # -> niches/movie-recaps/research/scripts/
```

### API keys (optional)

With no keys set, everything runs locally. To use cloud voices (Fish Audio, OpenAI), OpenSubtitles or the analytics tool, fill in `.env`. The scripts read environment variables but don't load `.env` themselves, so run them with:

```bash
uv run --env-file .env python .agents/skills/video-editor/scripts/tts.py ...
```

Never commit `.env`; it is gitignored. See [remote-services.md](.agents/skills/video-editor/references/remote-services.md) for exactly what each engine sends over the network.

## Usage

### Research a channel's top scripts

```bash
uv run python tools/research/fetch_competitor_scripts.py --url https://www.youtube.com/@SomeChannel/shorts --limit 50 --output niches/movie-recaps/research/scripts/somechannel-top-50.txt
```

Per-video results are cached in `.cache/`, so re-runs are fast.

### Research a channel's top thumbnails

```bash
uv run python tools/research/fetch_competitor_thumbnails.py --url https://www.youtube.com/@movierecapsofficial/videos --limit 50 --niche movie-recaps
```

Downloads ranked full-resolution thumbnails into `niches/<niche>/research/thumbnails/movierecapsofficial/` (or `--output-dir`) alongside `manifest.json`, `index.txt`, and numbered `contact_sheet_*.jpg` grids. Per-video downloads are cached in `.cache/thumbnails/`.

### Research a channel's title patterns

```bash
uv run python tools/research/fetch_competitor_titles.py --url https://www.youtube.com/@movierecapsofficial/videos --top-n 100 --recent-n 100 --niche movie-recaps
```

Scans a channel's `/videos` catalog and writes `manifest.json`, `top_titles.txt`, and `analysis_report.md` into `niches/<niche>/research/titles/movierecapsofficial/` (or `--output-dir`). Channel listings are cached in `.cache/titles/` (pass `--refresh` to re-fetch).

### Research a channel's top and recent videos

```bash
uv run python tools/research/fetch_competitor_videos.py https://www.youtube.com/@movierecapsofficial --niche movie-recaps --content-type videos --top-n 5 --recent-n 5 --max-height 360
```

Downloads the top 5 most watched and top 5 most recent uploads (or `--content-type shorts` / `all`) as compact `360p` MP4s into `niches/<niche>/research/videos/<competitor>/videos/` (saving overlapping videos once and listing them in both sets), runs local pacing/audio/contact-sheet analysis into `analysis/<video_id>/`, and writes `manifest.json` and `summary.md`. Catalog scans are cached in `.cache/videos/`.

### Research descriptions, tags, and hashtags

```bash
uv run python tools/research/fetch_competitor_metadata.py https://www.youtube.com/@movierecapsofficial --niche movie-recaps --top-n 25 --recent-n 25
```

Writes `report.md`, `descriptions.txt`, and `manifest.json` into `niches/<niche>/research/metadata/<competitor>/`. Per-video metadata is cached in `.cache/metadata/`.

### Measure a channel's music bed (BGM)

```bash
uv run python tools/research/analyze_audio_bgm.py niches/movie-recaps/research/videos/movierecapsofficial-recent-top-10
```

Run it on a folder created by `fetch_competitor_videos.py` (or on a single video file). It writes `analysis/<video_id>/audio_bgm.json` and `.png` per video, plus `audio_bgm_summary.md`. Limits (mono mixes, stereo SFX) are listed in each JSON.

### Make a video

Each video lives in its own folder under `niches/<niche>/channels/<channel>/projects/long/<name>/` or `.../projects/shorts/<name>/` (`media/` and `out/` inside it are gitignored). The order of work and the project's file set are in the channel's `CHANNEL.md`. In short: Gemini watches and picks shots, Claude places the hook and the rough cut in a ChatCut project, the user approves the hook and makes the picture pass there, and Claude checks the result:

```bash
S=.agents/skills/video-editor/scripts
uv run --env-file .env python tools/subtitles/opensubtitles.py download "<title>" --year <y> --video <film> --out <project>/media/transcript.srt
uv run --env-file .env python $S/tts.py --timeline timeline.json --out-dir media/vo --engine fish --update-timeline --out media/measure.json
uv run python $S/chatcut_check.py <ChatCut projectId>      # copyright rules on the timeline as it really is
```

`render.py` and `check.py` still work on a `timeline.json` (see [timeline-schema.md](.agents/skills/video-editor/references/timeline-schema.md)) if you want an ffmpeg render instead.

## Copyright-safe cutting rules

Every cut must keep each uninterrupted source clip **under 2 seconds**, skip **at least 3 seconds** of source between consecutive forward clips from the same source, and aim for about 1.5-second cuts overall. `chatcut_check.py` (ChatCut timelines) and `check.py` (`timeline.json`) enforce this, and every final export goes through YouTube's Checks as a Private upload before it is published. See [policies/copyright-core.md](policies/copyright-core.md); each channel's `COPYRIGHT_SAFETY.md` adds its own gates.

These rules reduce automated Content ID matches. They are not legal advice and don't make any use of copyrighted footage automatically fair use.

## Licenses

The `video-editor` and `video-analyzer` skills are adapted from PiteChen's `video-recap` and `video-reference` skills (Zen Story AI) and are MIT-licensed (see their `LICENSE` files). 
