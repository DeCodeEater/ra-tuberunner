---
name: edit-checks
user-invocable: true
description: The workspace's editing tools - copyright checks on the ChatCut timeline (chatcut_check.py), on a timeline.json (check.py) and on old CapCut drafts (capcut_check.py), plus narration synthesis and measurement (tts.py), probing (probe.py), frame grabs (frames.py) and the optional ffmpeg renderer (render.py). Also the steps for changing a ChatCut timeline safely. Use when building, checking or rendering a recap cut, or before any change to a ChatCut timeline. The order of work and who does what come from the channel's CHANNEL.md, not from this skill.
---

# Edit Checks: tools for the cut and its checks

> Adapted from the `video-recap` skill by PiteChen (Zen Story AI), MIT-licensed: see [LICENSE](LICENSE). Renamed in this workspace on 2026-12-03.

**This skill is a toolbox, not a workflow.** The order of work, who owns each step and how the cut gets made come from the channel's `CHANNEL.md` (Ra: "How we edit" and the two orders of work). In short: Gemini watches the footage and picks shots, Claude places the cut in ChatCut and runs the checks, and the user approves the hook and makes the picture pass. Claude doesn't pick shots from contact sheets (AGENTS.md handoff rule 5), and film subtitles come from OpenSubtitles (`tools/subtitles/`), not from transcription.

## Tools

All scripts live in `scripts/` and need only Python 3.10+ and `ffmpeg` / `ffprobe`. Run them from the repo root with `uv run python .agents/skills/edit-checks/scripts/<tool>.py`.

| Tool | Use it for |
|---|---|
| `chatcut_check.py` | **The copyright gate.** Reads a ChatCut project's timeline from disk (`%APPDATA%\ChatCut\projects\<id>\`) and applies core-copyright rule 1 and H4 to the film clips: `LONG`, `RUN`, `DUP` fail it; `REWIND?`, `SPEED`, `SLOW?` (slow-motion limit) and `SCENE?` (3-clip scene gap, with `--scenes`) are warnings, and it prints the transition mix. `--approved` passes the long clips the user approved. `chatcut_check.py <projectId> [--timeline <id>] [--film <path text>] [--cuts cuts.json] [--approved approved_clips.json] [--scenes film_log.tsv] [--report-only] [--json]` |
| `check.py` | The same rules on a `timeline.json`, plus physical QC of a render (decode, geometry, A/V sync, loudness, black frames, freezes, silence). `check.py out/final.mp4 --timeline timeline.json --out check.json`. Its rule functions are shared by the other two checkers |
| `capcut_check.py` | The same rules on an old CapCut `draft_content.json` (CapCut is no longer the editor; kept for old projects) |
| `tts.py` | Synthesize narration and measure each line's real length (Fish defaults to `s2.1-pro-free`; never speed-stretch audio): `tts.py --timeline timeline.json --out-dir media/vo --engine fish --update-timeline --out media/measure.json`. Don't pass `--sync-subtitles` for long-form |
| `probe.py` | Source specs, scene cuts and silences: `probe.py <media> [--scenes] [--silence] --out media/probe.json` |
| `frames.py` | Contact sheets and crops, for Gemini's watch or Claude's spot-check of one "unclear" moment: `frames.py <video> (--grid 4x4 \| --at t1,t2 \| --interval 5) [--crop x,y,w,h] --out media/frames/` |
| `shots.py` | Every shot in a film range as a list, plus labelled sheets with at least one picture per shot, for the `film-watcher` agent: `shots.py <film> --start 1980 --end 2580 --out media/watch/part_01`. Add `--recheck` (or `--recheck-only` on an existing list) to look for cuts ffmpeg missed inside shots of 8 s or more, mostly in dark scenes: it writes candidates to `part_01_recheck.tsv` and a before/after sheet, `part_01_recheck.jpg`. About half are false, so check each pair and copy only real cuts to `part_01_extra_cuts.tsv` with `source` = `recheck` |
| `render.py` | Optional ffmpeg render of a `timeline.json` (CFR cutting, overlays, ducking, −14 LUFS / −1.5 dBTP, subtitles). Not used when the cut lives in ChatCut |

References: [timeline-schema.md](references/timeline-schema.md) (the `timeline.json` contract for `check.py` / `render.py`), [editorial-craft.md](references/editorial-craft.md) (cutting craft that holds in every format), [remote-services.md](references/remote-services.md) (what `tts.py` sends over the network).

## Working in ChatCut

The steps for any agent that changes a ChatCut timeline, in either format. Track layout, the square crop and proxies are in [AGENTS.md](../../../AGENTS.md), "Editing in ChatCut".

- **In Antigravity,** reach ChatCut through `call_mcp_tool` with server `chatcut_desktop`. Read a tool's schema before you first call it. In any app, pass `projectId` on every call.
- **Read the current timeline before every change** and compare it with what you last placed. The user may have edited in between, and their version wins.
- **Import films with `skipTranscription: true`,** as AGENTS.md says.
- **Check for slid clips.** Removing a clip can make ChatCut slide every later clip away from its line. After any removal or trim, confirm the later clips still sit under their own lines.
- **Run long commands in the background,** and use the hardware encoder for proxies.

## Rules the tools enforce

The cutting numbers live in [.agents/rules/core-copyright.md](../../rules/core-copyright.md) (`MAX_CLIP_S` in `check.py` mirrors rule 1). Two editorial rules the checkers warn about:

- **No same-shot rewinds:** never split a long clip by playing its later half and then its earlier half. See [editorial-craft.md](references/editorial-craft.md).
- **The steps of one action stay in order.** See [editorial-craft.md](references/editorial-craft.md).

## Network use

Everything runs locally except `tts.py` with a cloud engine (`fish`, `openai`, self-hosted `indextts`), which sends the narration text and voice id. `--engine local` keeps it offline. Cloud engines read their keys from `.env`, so run them as `uv run --env-file .env python .agents/skills/edit-checks/scripts/tts.py ...`. See [remote-services.md](references/remote-services.md).
