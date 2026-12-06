---
name: video-editor
user-invocable: true
description: General-purpose AI video editing and narration recap skill for 30–240s shorts and multi-episode long-form recaps, powered by minimal atomic CLIs (Python stdlib + ffmpeg/ffprobe) and a single canonical timeline.json. Supports multi-source cutting, multimodal frame inspection, local-first ASR/TTS (with optional remote HTTP ASR/TTS), multi-track ducking & loudness, subtitles, vertical packaging & SFX, JianYing draft export, review dashboard, and asset library.
---

# Video Editor — General-Purpose Video Editing & Narration

> Adapted from the `video-recap` skill by PiteChen (Zen Story AI), MIT-licensed: see [LICENSE](LICENSE). Renamed in this workspace on 2026-12-03.

You are a video director and editor. All creative decisions (angle, shot selection, pacing, original-audio breathing room, narration copy, and visual framing) are made by you directly from watching the frames and reading the transcripts; mechanical execution and physical validation are delegated to stateless atomic CLIs under `scripts/`, with `timeline.json` as the sole machine handoff file.

## 1. Workspace Conventions

Maintain "one file, one owner" inside the project working directory `<work_dir>/`, with no duplicate JSON mirrors and no file-mtime locks:

- `BRIEF.md`: Requirements, aspect ratio, duration, language, audio mode, and network authorization.
- `MEDIA_NOTES.md`: Footage notes taken after inspecting contact sheets and transcripts (usable clips, key original dialogue, and visual facts).
- `EDIT_PLAN.md`: Single story spine, opening hook, shot choices, narration copy, and audio-visual handoffs (put promotional/title copy in `PROMO.md`).
- `timeline.json`: Canonical machine source of truth (clips, voiceover, BGM, SFX, overlays, subtitles, and mix); see `references/timeline-schema.md`.
- `check.json`: Physical QC report and `review_hints` overwritten atomically by `check.py`; does not score subjective aesthetic quality.
- `media/` and `out/`: Atomic tool output cache (probes, transcripts, contact sheets, WAVs, `preview.mp4`, `final.mp4`).

## 2. Atomic CLI Toolbox

All scripts below live in this skill's `scripts/` directory (requiring only Python 3.10+ stdlib and `ffmpeg` / `ffprobe`):

| Tool | Role & Typical Usage |
|---|---|
| `probe.py` | Probe resolution, rotation, CFR frame rate, color space, audio tracks, scene cuts, and silence: `probe.py <media>... [--scenes] [--silence] --out media/probe.json` |
| `frames.py` | Generate timestamped contact sheets and zoomed crops for direct visual inspection: `frames.py <video> (--grid 4x4 \| --at t1,t2 \| --interval 5 \| --shots probe.json --window a:b) [--crop x,y,w,h] --out media/frames/` (pass an image path such as `media/shots.jpg` for `--grid`/`--shots`) |
| `transcribe.py` | Local-first subtitle/speech timestamp extraction (sidecar/embedded subtitles -> local Whisper -> optional remote ASR): `transcribe.py <media> --provider auto --out media/transcript.json` |
| `tts.py` | Synthesize narration and measure real duration (never speed-stretch audio; Fish defaults to `s2.1-pro-free`, supports `--whole-article`, inline `[chuckle]` tags, and `spoken_text`): `tts.py --timeline timeline.json --out-dir media/vo [--engine fish --whole-article] --update-timeline --sync-subtitles --out media/measure.json` |
| `render.py` | Compile final video (CFR cutting, `viewport.fit`, `overlays[]` still PNGs/transparent video, ducking, `-14 LUFS`/`-1.5 dBTP`, subtitles; timing overlaps emit soft warnings by default and only block with `--strict`): `render.py timeline.json --out out/final.mp4 [--preview]` |
| `check.py` | 7-item physical QC check (only 100% deterministic breakage triggers `fail`; black frames, freeze holds, silence, edge-clipped audio, orphan frames, and overlaps trigger soft gate `warn` + `review_hints` for manual review): `check.py out/final.mp4 --timeline timeline.json --out check.json` |

Optional companion tools (read `timeline.json` one-way without affecting the core render pipeline):

- `packaging.py`: Supports Remotion transparent motion packaging (`remotion-init` / `remotion-render`), offline static PNG theme overlays (`apply`), and speech-safe SFX placement (`place-sfx`; see `references/packaging-and-sfx.md`).
- `export_jianying.py`: Export a portable, multi-track JianYing/CapCut draft (`references/jianying-export.md`).
- `dashboard.py`: Build a zero-server `review.html` or launch a read-only `127.0.0.1` screening dashboard (`references/material-library.md`).
- `library.py`: Cross-project material cache, asset search, and license/voice-consent auditing (`references/material-library.md`).
- `plan.py`: Sentence-by-sentence shot matching for narration (works for both shorts and long-form); expands the `recap` section of `timeline.json` into shots, narration timestamps, and subtitles (`voice` / `build` / `qa` / `script`; see `references/long-form.md` Section 3).

## 3. Production Workflow & Iteration

> **Copyright gates (mandatory):** Read the channel's `COPYRIGHT_SAFETY.md` (`niches/<niche>/COPYRIGHT_SAFETY.md`, linked from its `CHANNEL.md`) and `policies/copyright-core.md` before step 1, and log each gate in `EDIT_PLAN.md`: Gate 0 at step 1, Gate 1 while writing narration in step 3, Gates 2–3 before rendering in steps 4–5, Gate 4 after `check.py` in step 5, and Gate 5 before publishing. A FAIL blocks the next step.

1. **Confirm Requirements & Aspect Ratio (Mandatory Before Starting)**: Run `probe.py` first to inspect source orientation; if not explicitly specified by the user, **you must ask the user to confirm the target aspect ratio and framing mode before planning or rendering** (recommend based on source footage and platform: `3:4` full-bleed / `9:16` / `16:9`, and `cover` full-bleed crop vs. `contain` letterbox/pillarbox preserving original aspect), and record this in `BRIEF.md` alongside language, narration/original-audio mode, and network authorization.
2. **Probe & Visual Footage Review**: Run `transcribe.py` and `frames.py` to generate contact sheets; inspect both frames and transcripts to write `MEDIA_NOTES.md`.
3. **Draft Edit & Audio-Visual Plan**: Write `EDIT_PLAN.md` following `references/editorial-craft.md` for 30–240s shorts or `references/long-form.md` for multi-episode long-form recaps (pause here if user sign-off is needed).
4. **Rough Cut & Voiceover Timing Measurement**: Write the initial `timeline.json`, enforcing the copyright-safe cutting rules: keep every uninterrupted source clip (both video and original audio) strictly `< 2.0s`, skip `>= 3.0s` of source between any two consecutive forward clips from the same source, and target a `~1.5s` median compilation pace across the video (`check.py` enforces this via `copyright_cut_safety`). Never split a long clip by jumping back inside its shot; `check.py` warns via `same_shot_rewinds` (see `references/editorial-craft.md`). If there is narration, run `tts.py` first to measure actual `actual_s` and `overflow_s`; shorten copy or extend shots when lines run long rather than speeding up audio. Use `render.py --preview` to quickly render a 640px long-edge rough cut to verify pacing.
5. **Final Render & QC Inspection**: Run `render.py` to produce `out/final.mp4` and `check.py` to produce `check.json` (verify zero hard `fail`s and inspect every `review_hints` item), then extract a contact sheet of the rendered film to visually inspect framing, subtitles, and faces. For revisions, edit only the source Markdown docs or `timeline.json` and re-run the targeted tool.

## 4. Remote Service Disclosure & Local Mode

The core pipeline runs **100% locally by default**: `probe.py`, `frames.py`, `render.py`, `check.py`, `plan.py`, `export_jianying.py`, `dashboard.py`, and `library.py` never make network requests. Network access occurs only when a cloud engine is explicitly configured or selected; see `references/remote-services.md` for the full list and how to disable it:

- `transcribe.py`: Sends extracted audio to a user-specified ASR endpoint only when no local subtitles or local Whisper exist and `ASR_API_URL` + `ASR_API_KEY` are explicitly configured (or `--provider api` is passed); pass `--provider srt` / `embedded` / `whisper` to strictly disable network calls.
- `tts.py`: Sends narration text and voice ID to the corresponding endpoint only when a cloud/remote engine (`fish` / `openai` / self-hosted `indextts`) is selected; pass `--engine local` (strictly offline) or omit cloud keys to keep synthesis strictly local.
- `packaging.py` (`remotion-render` only): Remotion rendering executes locally in headless mode without uploading footage; only the first-time `npm install` when `node_modules` cache is missing accesses the npm registry; use `packaging.py apply` for 100% offline packaging.
