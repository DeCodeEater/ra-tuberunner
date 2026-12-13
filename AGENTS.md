# Project Rules

This workspace is a **movie-recap** YouTube research, scripting and editing toolkit, organized as **niche > channel > format**. A niche (`niches/<niche>/`) holds what its channels share: the copyright rulebook and competitor research. Each channel inside it (`channels/<channel>/`) has its own brand and projects. This repo makes **Shorts only**. The tools and generic skills are shared across everything.

Documentaries moved to their own repo, `ra-tuberunner-documentaries`, on 2026-12-11. Long-form was removed on 2026-12-13 (user decision): it belongs to a separate channel, Blue Fly Movies, in its own repo, and Ra Movie Recaps' long-form rules and research don't carry over to it. Don't add long-form work here.

## Where the rule files are

Rule files sit in [`.agents/rules/`](.agents/rules/) (user decision, 2026-12-12). Antigravity loads them by their `trigger` frontmatter. **Claude Code does not auto-load that folder**, so open the file by its path. Elsewhere in this repo, these short names mean:

| Short name | File | Loads |
|---|---|---|
| copyright core | `.agents/rules/core-copyright.md` | always |
| `COPYRIGHT_SAFETY.md` | `.agents/rules/<niche>-copyright.md` | when the task matches |
| `CHANNEL.md` | `.agents/rules/<channel>-channel.md` | when the task matches |

Keep the folder flat (subfolders are ignored) and give every file a valid `trigger`, or Antigravity drops it silently.

## MANDATORY: Identify the channel first

Before any script, edit, thumbnail, title, upload or competitor-research task:

1. **Work out which channel it is for** from the request or the project path (`niches/<niche>/channels/<channel>/...`). If it's unclear, ask. For competitor research alone, the niche is enough.
2. **Read that channel's `CHANNEL.md` in full and follow it.** It lists the channel's copyright rulebook, gate procedure, brand files, skills and precedence. Its rules are as binding as this file.
3. **Never apply one channel's brand, voice or style skills to another channel**, even in the same niche.

| Niche | Channel | Entry point | Formats |
|---|---|---|---|
| [movie-recaps](niches/movie-recaps/NICHE.md) | Ra Movie Recaps | [CHANNEL.md](.agents/rules/ra-movie-recaps-channel.md) | Yandou-style Shorts |

## Copyright core (every channel)

[.agents/rules/core-copyright.md](.agents/rules/core-copyright.md) holds what copyright still asks of a cut. Read it before cutting. The summary:

- **Shorts copy Yandou, copyright included** (user decision, 2026-12-13), except two Ra additions the user kept: required commentary beats (Gate 1) and the grey-glow captions. There is no clip-length ceiling and no limit on film-audio lines: cut and hold the way the `movie-recaps-shorts` playbook measures Yandou doing it. The user accepts the added Content ID risk.
- No reused footage: `chatcut_check.py` must show zero `DUP` on the ChatCut timeline.
- Every final export goes up as a Private test upload first, and the user sees YouTube's Checks result before it goes public.

The niche rulebook adds commentary beats (Gate 1) and a few gates that don't change the style (no logos, own music, original wording). **Never add a rule that makes our Shorts differ from Yandou** without the user's say-so. Propose it, and say it departs from Yandou.

## Where knowledge lives (three layers)

| Layer | Answers | Lives in |
|---|---|---|
| **Method** | *How* do we research a channel? | `.agents/skills/channel-research/` (generic) |
| **Playbook** | *What works* in a niche's Shorts? | `.agents/skills/<niche>-shorts/`, one `references/<area>.md` per area: scripts, titles, thumbnails, description-tags, visual-editing, audio-bgm |
| **Brand** | What does *our channel* choose? | `niches/<niche>/channels/<channel>/brand/short-form.md`: only where the channel adds to or departs from the playbook |

Rule of thumb for any new file: method → generic skill; competitor findings → niche playbook; our own choices → channel brand. Research updates playbooks. **Only the user decides brand.** Precedence: copyright > brand > playbook.

### Skill or agent?

Checked against Google's Antigravity docs on 2026-12-11.

- **Skill:** knowledge or steps that any agent may need (a playbook, a tool guide). It loads into the chat that needs it.
- **Agent:** a role that needs its own clean context, its own tools, or several copies at once. Its file holds the role, the stages, the limits and the report, and links to skills and rule files for the craft.
- **Rule** (this file, `.agents/rules/`): what must always hold.

Start with a skill. Make an agent only for one of the reasons above. If two agents need the same steps, put the steps in a skill. Say in the `description` when to use it and when not to.

**Size limits** (Antigravity docs, [skills](https://antigravity.google/docs/skills) and [rules](https://antigravity.google/docs/rules), checked 2026-12-12). `tests/test_doc_sizes.py` enforces them:

| File | Limit | Past it |
|---|---|---|
| Rule file (`AGENTS.md`, `.agents/rules/*.md`) | 24,000 bytes | Truncated. All always-on rules share 20,000 tokens; past that the largest become pointers |
| `SKILL.md` body | under 500 lines (standard) and 24,000 bytes | Truncated from the bottom when preloaded |
| Skill or agent `name` / `description` | 64 / 1,024 characters | Standard bound. All skills, agents, workflows and MCP tools share 20,000 tokens; past that skills lose their descriptions |
| Any file an agent reads (skill references, agent files, `CHANNEL.md`, playbooks) | 800 lines or 45 KiB (46,080 bytes) per read | Needs more reads and risks being missed. Split it, or say in the `SKILL.md` that it takes more than one read |
| Workflow (`.agents/workflows/`, deprecated) | 12,000 characters | Don't make new ones; use a skill |

Project logs can pass the read limit (a full film's `WATCH.md`): read them by line range until the end.

### Each rule lives in one place

A rule stated in several files drifts: one copy gets updated and the others become conflicts. So each rule has one home, and other files link to it instead of restating it.

| Rule | Its home |
|---|---|
| What copyright still asks of a cut | [.agents/rules/core-copyright.md](.agents/rules/core-copyright.md) |
| Niche copyright gates (Gate 0–5) | `.agents/rules/<niche>-copyright.md` |
| Order of work, project files, how we edit, shot picks | the channel's `CHANNEL.md` |
| Look, sound, text elements | the channel's `brand/short-form.md` |
| What competitors do | the niche playbooks |

When the user makes a decision, write it in its home with the date, then search the repo for older copies of the same rule and replace them with a link.

## Two-agent workflow (Claude + Gemini)

The user splits work between Claude (Claude Code) and Gemini (Antigravity). Both read this file and follow every rule in it. If a request falls in the other agent's lane, say so and suggest handing it over. Do the work anyway if the user asks.

| Lane | Owner | Tasks |
|---|---|---|
| **Watching and listening** | Gemini | Competitor video analysis from the actual footage and audio (pacing, shot types, on-screen text, music character); bulk forensics across many downloads; beat logs and per-line shot picks for our projects; the one watch of the user's cut before upload; thumbnail image generation and variants |
| **Rules, writing and repo** | Claude | Turning research into playbook edits (tagging [measured] vs [observed], dropping unsupported claims); narration scripts; placing the hook and rough cut in ChatCut and the copyright gate (`chatcut_check.py`); titles and descriptions; `tools/`, `tests/` and keeping AGENTS.md / CHANNEL.md / skills structure consistent |
| **Picture and taste** | The user | Approving the script and the hook's shots; the main picture pass in ChatCut; music; final export and upload (user decision, 2026-12-09) |
| **Cross-check** | Both | Before anything goes public, the other agent reviews it: Claude checks Gemini's numbers before they become playbook rules, and Gemini watches the user's finished cut once (no review rounds unless the user asks) |

**Edits can also go to one agent** (user decision, 2026-12-11): [`shorts-editor`](.agents/agents/shorts-editor.md), a custom agent in Antigravity. On a project the user gives it, it covers both agents' editing steps in CHANNEL.md (shot picks, hook, rough cut, checks, the one watch), and the lanes above don't block it. Claude still runs `chatcut_check.py` once on the final timeline before export.

**Two more agents cover the steps before the edit** (user decision, 2026-12-11): [`film-watcher`](.agents/agents/film-watcher.md) (Gemini, in Antigravity) watches the film and writes `WATCH.md` and the film log, as subagents that the main Gemini chat starts in batches (the channel's `CHANNEL.md`, "Watching a film in parallel"), and [`script-checker`](.claude/agents/script-checker.md) (Claude Code, read-only) checks a finished script once before the user sees it.

Handoff rules:

1. **One owner per file at a time.** Don't edit a file the other agent is working on. If the work overlaps, use separate git branches.
2. **Hand off through the workspace.** Save studies, raw data and analysis scripts to `niches/<niche>/research/<study-name>/` (gitignored), not to an agent-private scratch folder such as `~/.gemini/antigravity/brain/`. Start each study with a short `README.md` saying who ran it, the date, what was measured vs observed, and which playbook reference it should update.
3. **Research lands in playbooks, not brand.** Either agent may propose brand changes. Only the user approves them.
4. **Copyright gate.** Claude runs `chatcut_check.py` on the ChatCut timeline after every round of changes, the user's included. The other agent's review never replaces it.
5. **Gemini watches, Claude reads text** (user decision, 2026-12-06). Images cost Claude far more context than text, so footage review goes through Gemini:
   - **Gemini:** for every new film, watch the whole film before any script (user decision, 2026-12-11), in parts, from contact sheets and proxies. For a rewrite, re-watch only a stretch the log doesn't cover well enough. Then save a text beat log, `WATCH.md`, in the project folder. Give one row per beat: start–end in source seconds, what happens, who's on screen, the dialogue or key sound, and 1–3 best shots with the subject's position in the frame. Mark anything you can't make out as "unclear" with its timestamp. Tag each claim [measured] or [observed].
   - **Claude:** write scripts and edit plans from `WATCH.md` and the subtitles, not from full-segment contact sheets. Open frames only to spot-check a moment marked "unclear", or a claim the script depends on (one small, targeted sheet each). That keeps the cross-check above without re-watching the whole segment.
   - **Claude, subtitles:** don't read a film's whole transcript. Read the chosen segment's range, and search for any setups or payoffs outside it.

### Media size and proxy rules (Gemini)

Every media file read into context stays attached for subsequent turns and gets re-uploaded on every API call. To prevent upload timeouts and connection resets:

- **Never read raw 1080p MP4s or uncompressed WAVs directly.** Before inspecting a video, transcode a lightweight review proxy (`480p`–`540p`, `15`–`24 fps`, H.264 `crf 30`–`32`, AAC `64k` — typically 3–6 MB for a 3-minute Short). For audio-only checks, convert WAV snippets to MP3/M4A (`64k`–`96k`) first.
- **Keep total attached media per conversation under 15–20 MB.** Use JPG contact sheets (<1 MB) for framing, darkness, and repeat checks; reserve video proxies strictly for motion, pacing, and audio sync.
- **Isolate multi-clip reviews in subagents.** When watching multiple chunks, delegate each proxy clip to a subagent that returns text findings only so raw media does not accumulate in the main thread.

### Editing in ChatCut

ChatCut (desktop app, `chatcut_desktop` MCP tools) is the editor of record (user decision, 2026-12-09). Claude places cuts with the MCP tools; the user edits by hand in the app.

- **Placement:** generate it from the project's cut builder so ChatCut matches the checked cut list. Film clips go on V1 as picture only, with `sourceIn` in µs. For a square Short crop, scale by height (1080 / source height) and set left = −x·scale. Narration (and any Short film-line wavs) on A1, the ducking anchor; music on A2, the follower.
- **Import films with `skipTranscription: true`,** so no copyrighted audio is sent for cloud transcription. Subtitles come from OpenSubtitles.
- **Slow playback:** ChatCut lags on 10-bit HEVC sources on the user's laptop, and its own proxy encode takes hours. Build a 540p H.264 proxy with ffmpeg (decode `-hwaccel d3d11va`, encode `h264_qsv`) into `D:\Movies\Proxies\`, then link it in `<project>.chatcutproject/cache/proxy/<hash>/info.json` (`externalProxyPath`, `status: "ready"`).
- **Check what's really there:** ChatCut saves each project under `%APPDATA%\ChatCut\projects\<projectId>\project.chatcutproject\`. `chatcut_check.py <projectId>` reads the timeline from there, so run it after the user's changes, not only after your own. Diff against your last placement before you overwrite anything; the user may have edited in between.

## Workspace layout

| Path | What it holds |
|---|---|
| `.agents/rules/` | Copyright core, niche rulebooks, channel rules (table above) |
| `niches/<niche>/` | `NICHE.md`, `research/` (competitor downloads, gitignored) |
| `niches/<niche>/channels/<channel>/` | `brand/short-form.md`, `projects/shorts/<name>/` |
| `tools/research/` | Competitor fetchers, plus `gemini_watch.py` (asks Gemini about a public YouTube video by URL, no download; needs `GEMINI_API_KEY`, run with `--env-file .env`). Run from the repo root with `uv run python tools/research/<script>.py`. Pass `--niche <niche>` to file output under that niche's `research/` |
| `.agents/skills/` | Generic skills (`edit-checks`, `reference-video-analysis`, `channel-research`), the niche playbook (`movie-recaps-shorts`) |
| `.agents/agents/` | Custom Antigravity agents, one `.md` file each: `shorts-editor`, `film-watcher` |
| `.claude/agents/` | Custom Claude Code agents: `script-checker` |
| `tools/subtitles/` | `opensubtitles.py` downloads film subtitles from OpenSubtitles, our subtitle source: `uv run --env-file .env python tools/subtitles/opensubtitles.py download "<title>" --year <y> --video <film> --out <project>/media/transcript.srt`. Setup and ranking: [tools/subtitles/README.md](tools/subtitles/README.md) |
| `tools/analytics/` | Our own channels' YouTube analytics (read-only): `youtube_analytics.py` pulls views, retention, traffic and CTR into each channel's `analytics/` (gitignored) and writes a project's `POSTMORTEM.md`. Setup and routine: [tools/analytics/README.md](tools/analytics/README.md) |
| `tools/watch/` | `join.py` joins the `film-watcher` part files into `WATCH.md` and `cuts.csv`, checks them, measures darkness and lists what needs a judgment in `media/watch/review.md`: `uv run python tools/watch/join.py <project> [--film <film>]` |
| `tools/captions/` | Shorts captions: the After Effects script `ae/ra_wipe_captions.jsx` (the default) and a Remotion fallback. [tools/captions/README.md](tools/captions/README.md) |
| `.agents/skills/edit-checks/scripts/` | The edit's checks and helpers: `chatcut_check.py` (reused footage and cut lengths on the ChatCut timeline), `check.py` and `render.py` (for a `timeline.json`), `capcut_check.py` (old CapCut drafts), `tts.py`, `probe.py`, `frames.py`, `shots.py` (one picture per shot, for the film watch) |
| `tests/` | `uv run pytest` |

## Files shared with the documentary repo

These exist in both repos and are separate copies: `tools/research/`, `tools/analytics/`, `channel-research`, `reference-video-analysis`, `edit-checks` and `.agents/rules/core-copyright.md`. After fixing a bug or changing a rule in one, tell the user so they can decide whether the other repo needs it too.

## Adding a niche or channel

- **New niche** (first ask the user whether it belongs here or in its own repo)**:** create `niches/<niche>/` with `NICHE.md` and `channels/`, plus `.agents/rules/<niche>-copyright.md` written for that niche's risks. Copy the movie-recaps ones as the template. Create the playbook `.agents/skills/<niche>-shorts/` (copy the movie-recaps one's structure) and fill it with the `channel-research` skill.
- **New channel:** add `.agents/rules/<channel>-channel.md` and create `niches/<niche>/channels/<channel>/` with `brand/short-form.md` and `projects/shorts/`. Copy the Ra Movie Recaps ones as the template. The brand file records only the channel's own choices on top of the niche playbooks.
- Add a row to the table above, and to the niche's `NICHE.md`.
