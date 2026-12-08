# Remote Service Disclosure & Data Privacy Notes

This skill is local-first by default; every path capable of making network requests is listed below, and no outbound request is ever made unless a cloud engine is explicitly configured or requested.

## Outbound Data & Network Matrix

| Script | Trigger Condition | Data Sent / Behavior | Recipient | How to Disable Completely |
|---|---|---|---|---|
| `transcribe.py` | Passing `--provider api`, or `--provider auto` finding no local subtitles and no local Whisper while `ASR_API_URL` and `ASR_API_KEY` are set | Audio stream extracted from source video (plus optional language hint) | User-configured `ASR_API_URL` compatible endpoint | Leave `ASR_API_URL` / `ASR_API_KEY` unset, or explicitly pass `--provider srt` / `embedded` / `whisper` |
| `tts.py` | `--engine` set to `fish` (default model **`s2.1-pro-free`**, since `s1`/`s2-pro` return HTTP 402 on free tier; default `temperature=0.9`/`top_p=0.9`, supporting `--whole-article` synthesis, inline `[chuckle]`/`[sigh]` tags, and `spoken_text`), `openai`, or self-hosted `indextts`; `--engine auto` checks Fish key, `INDEX_TTS_ENDPOINT`, then `OPENAI_API_KEY`+`TTS_API_URL`; `--sync-subtitles` syncs subtitles locally only | Narration text (single line or `--whole-article`), speed/sampling parameters, and voice ID (Fish `reference_id` / OpenAI `voice`); never uploads reference audio | Corresponding cloud TTS API or user self-hosted endpoint | Pass `--engine local` (strictly offline via OS `say` / `espeak-ng` / `espeak`) or produce a narration-free edit |
| `packaging.py` (`remotion-render` only) | Explicitly running Remotion render when the project lacks a cached local `node_modules` | `npm install` fetches Remotion package dependencies only; actual video rendering runs headlessly on local machine and **never uploads video, scripts, or project files** | npm package registry (first-time dependency install only) | Reuse an existing local `node_modules` cache (`--node-modules`), or use the strictly offline static command `packaging.py apply` |
| `tools/music/generate_bgm.py` | Explicitly invoking `generate_bgm.py` without `--dry-run` while `GEMINI_API_KEY` is set | Text prompt (and optional up to 10 reference images) sent to Gemini Interactions API (`lyria-3.5` / `lyria-3-clip-preview`); returns base64 MP3/WAV audio + structural text | Google Gemini API (`generativelanguage.googleapis.com/v1beta/interactions`, Paid Tier) | Do not run `generate_bgm.py`, use `--dry-run`, or leave `GEMINI_API_KEY` unset |

## Strictly Offline Scripts (Zero Network Access)

`probe.py`, `frames.py`, `render.py`, `check.py`, `plan.py`, `export_jianying.py`, `dashboard.py` (binds strictly to read-only `127.0.0.1` loopback), and `library.py` run 100% offline and never upload footage, frames, or scripts.

## API Keys & Consent Security Conventions

- Read API keys strictly from environment variables (`ASR_API_KEY`, `OPENAI_API_KEY`, `FISH_API_KEY` / `FISH_AUDIO_API_KEY`, `GEMINI_API_KEY`); never write keys into `timeline.json`, `BRIEF.md`, `.meta.json`, or any workspace file.
- Error logs are automatically sanitized to redact `data:<mime>;base64,...` payloads and `AQ.` / `AIza` / `sk-` / `tp-` token patterns.
- If a voice ID is cloned from a real human voice (configured on the provider side), explicit authorization from the voice owner must be obtained first and recorded truthfully in `timeline.json` under `meta.voice.consent`.

## Environment Variables

- ASR: `ASR_API_URL`, `ASR_API_KEY`, `ASR_MODEL` (default `whisper-1`); local `whisper-cli` model path `WHISPER_MODEL_PATH`.
- Fish: `FISH_API_KEY` / `FISH_AUDIO_API_KEY`, `FISH_VOICE_ID`, `FISH_MODEL` (legacy alias `FISH_TTS_MODEL` still accepted), `FISH_TTS_URL`.
- OpenAI-compatible: `OPENAI_API_KEY`, `TTS_API_URL` (defaults to official OpenAI endpoint), `TTS_MODEL` (default `tts-1`).
- IndexTTS: `INDEX_TTS_ENDPOINT`, `INDEX_TTS_VOICE`.
- Lyria music generation (`tools/music/generate_bgm.py`): `GEMINI_API_KEY`, optional `LYRIA_MODEL` (default `lyria-3.5`).
