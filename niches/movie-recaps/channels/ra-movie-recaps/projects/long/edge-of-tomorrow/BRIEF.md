# Project Brief: Edge of Tomorrow (2014) Long-Form Recap (V3)

**Status: FINISHED (2026-12-04).** Marked finished by the user. Final polish was done in CapCut, so later edits outside this repo are not covered by `check.py`.

## 1. Project & Deliverable Scope
- **Title**: *Edge of Tomorrow* (2014) — Chronological Extended Action Recap (V3)
- **Working Directory**: `niches/movie-recaps/channels/ra-movie-recaps/projects/long/edge-of-tomorrow/`
- **Current Phase Scope**: V3 extended script (`25–30` min), edit plan, Fish Audio voiceover synthesis, strict visual-matched shot planning, and `render.py` video compilation (`BRIEF.md`, `MEDIA_NOTES.md`, `EDIT_PLAN.md`, `SCRIPT.md` (superseded by `SCRIPT_V7_FULL_NARRATION.md`), `timeline.json`, `tts.py --engine fish`, and `render.py`).
- **Language**: English

## 2. Source Footage Specifications (`media/probe.json`)
- **Primary Source (`s1`)**: `D:\Movies\Movies\Edge Of Tomorrow 2014 1080p DS4K SDR BluRay x265 10bit H.mkv`
- **Container & Size**: Matroska (`.mkv`), `3,285,162,435` bytes (`~3.06 GiB`)
- **Duration**: `6869.869s` (`1h 54m 29.87s`); main narrative spans `15.0s`–`6346.2s` (`1h 45m 46s`), cutting to end credits at `6346.5s`.
- **Video Stream**: `1920x1080` (`dar 16:9`, `sar 1:1`), `29.97 fps` (`30000/1001` CFR), `hevc` (`yuv420p10le`, `bt709`, `tv` range).
  - **Visual Inspection Finding**: The `1920x1080` frame carries baked-in `~2.39:1` horizontal black letterbox bars with clean theatrical composition inside `[15.0, 6350.0]` and zero hardcoded subtitles or corner watermarks. No `recap.crop` override is needed.
- **Audio Streams**: Stream 1 `eng` AC3 `5.1` (`48000 Hz`, 6 channels, `6869.869s`); Stream 2 `hin` AC3 `5.1`.
- **Subtitle Streams**: Stream 3 `eng` `subrip` (`SRT-SDH`, 1,402 cues extracted to `media/transcript.json` and `media/transcript.srt`); Stream 4 `hin` `hdmv_pgs_subtitle`.

## 3. Output Format & Pacing Targets
- **Aspect Ratio & Canvas**: `16:9` (`1920x1080`, `30000/1001` fps), `viewport.fit = "cover"`.
- **Target Runtime**: `25–30` minutes strictly (`1500–1800s`, `~27.27 min` / `1636.0s` planned) chronological action-forward recap.
- **On-Screen Subtitles**: Disabled (`none` — do not add on-screen subtitles yet).
- **Structure**:
  - **Opening Hook (`~30s`)**: Opens with `7.04s` of pure original movie audio (`52:17` beach Mimic combat, zero narration) followed by `~24s` of intense Mimic action and the central time-loop question, leading directly into Section 1 (`"Five years ago, an alien meteor hit Germany..."`).
  - **Main Body**: `10` chronological sections combining `90` visually matched storyteller narration blocks (`~1,953` words, `~9.25 min` at empirical `220 wpm`) and `63` intact original-audio dialogue/action clips (`~18.0 min`), maximizing Mimic and combat showcases across the film.

## 4. Audio Mode & Network Authorization
- **Network Mode**: Local-first pipeline with outbound HTTPS authorized strictly for Fish Audio TTS (`https://api.fish.audio/v1/tts`, default model `s2.1-pro-free`).
- **Transcription**: Completed strictly offline using `transcribe.py --provider embedded --lang en`.
- **Voice & Mix Policy**:
  - Narration TTS runs via `tts.py --engine fish` reading `FISH_API_KEY` and `FISH_VOICE_ID` strictly from environment variables (never stored in project files).
  - Continuous external BGM is removed; the mix uses restored original movie audio (`audio: keep`) across all video clips with narration-only ducking (`~8 dB` / narration-gated) so original dialogue, combat SFX, and score remain intact.
