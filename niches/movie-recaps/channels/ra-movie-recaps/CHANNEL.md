# Channel: Ra Movie Recaps

**Who reads this:** every agent or editor working on a Ra Movie Recaps script, edit, thumbnail, title or upload.
**What it is:** this channel's entry point. It covers what the channel makes, where its files live, and which rules apply, in order. Read it in full before any Ra task.

**Niche:** [movie-recaps](../../NICHE.md). The niche's copyright rulebook and competitor research are shared with any other channel in it.
**Formats:** long-form 16:9 movie/TV recaps (fully narrated) and vertical Shorts (Yandou style).

## Folder map

| Path | What it holds |
|---|---|
| [../../COPYRIGHT_SAFETY.md](../../COPYRIGHT_SAFETY.md) | Niche level: the movie/TV copyright rulebook and its Gate 0–5 checklists |
| [brand/long-form.md](brand/long-form.md) | Long-form brand tokens: colors, fonts, watermark, chapter cards, end card, loudness |
| [brand/short-form.md](brand/short-form.md) | Ra's Shorts decisions on top of the `movie-recaps-shorts` playbook (2-second rule, film-audio lines, loudness, captions) |
| [brand/assets/](brand/assets/) | `watermark.png`, `end_card.png` |
| `projects/long/<film>/` | One folder per long-form recap (`BRIEF.md`, script, `EDIT_PLAN.md`, `timeline.json`; `media/` and `out/` are gitignored) |
| `projects/shorts/<film>/` | One folder per Short, same shape |
| `projects/*/<film>/youtube.json`, `POSTMORTEM.md` | The uploaded video's id, and its post-mortem (retention drops mapped to the final cut) from [tools/analytics/](../../../../tools/analytics/README.md) |
| `analytics/` | This channel's pulled YouTube analytics (gitignored): `latest.json`, `history/`, `reach/` CTR reports, `OVERVIEW.md` |
| `../../research/` | Niche level: competitor downloads from `tools/research/` (gitignored): `videos/`, `titles/`, `scripts/`, `thumbnails/`, `metadata/` |

**Skills:** the niche playbooks `movie-recaps-longform` and `movie-recaps-shorts` (scripts, titles, thumbnails, description and tags, visual editing, audio; one reference file per area) hold the craft. The brand files above hold Ra's own choices. The shared skills are `video-editor` (building the edit), `video-analyzer` and `channel-research` (refreshing the playbooks).

**Precedence:** [policies/copyright-core.md](../../../../policies/copyright-core.md) and [COPYRIGHT_SAFETY.md](../../COPYRIGHT_SAFETY.md) > brand files > playbooks. Shorts have specific exceptions, listed below.

## MANDATORY: Copyright Safety Rulebook

[COPYRIGHT_SAFETY.md](../../COPYRIGHT_SAFETY.md) is the full copyright rulebook for every movie/TV recap, compilation, and recap script on this channel. Agents must:

1. **Read it in full** at the start of any recap project or recap script task (including Yandou shorts and long-form scripts). For Shorts, read its "Shorts scope" section too: several editing and audio items are replaced by the Yandou-style Shorts playbook (see "Shorts" below).
2. **Run the matching gate checklist** at each phase and log the result (`## Copyright Gate N`, each item PASS / FAIL / N/A) in the project's `EDIT_PLAN.md` (or `SCRIPT_NOTES.md` for script-only work):
   - Gate 0: project selection (release window, studio risk tier, trailer inventory)
   - Gate 1: **script writing**, during drafting and on the final read-through
   - Gate 2: edit plan / timeline, before render
   - Gate 3: audio, before final render
   - Gate 4: post-render QC, after `render.py` + `check.py`
   - Gate 5: test upload and claim handling
3. **Private-upload test before every publish (user decision, 2026-12-04).** Export the final cut, including any CapCut polish and (for Shorts) the After Effects captions, and upload that exact file as Private. Wait for YouTube Studio's **Checks** to finish and record the result in the Gate 5 log (G5.1). If Checks flags a range, fix it and re-test before publishing. The Edge of Tomorrow video skipped this and was claimed after going public.
4. **Treat any FAIL as blocking** until it is fixed or the user explicitly accepts the risk (record that acceptance in the gate log).

The cutting rules in [policies/copyright-core.md](../../../../policies/copyright-core.md) are the automated core of that rulebook. If the two disagree, the stricter rule wins.

## Shorts (Yandou-style playbook)

For Shorts, the `movie-recaps-shorts` playbook ([SKILL.md](../../../../.agents/skills/movie-recaps-shorts/SKILL.md), measured from Yandou) is the complete editing, audio, caption, and thumbnail spec, with Ra's decisions in [brand/short-form.md](brand/short-form.md). Where it conflicts with [brand/long-form.md](brand/long-form.md) or the rulebook items listed under "Shorts scope" in COPYRIGHT_SAFETY.md, **the Shorts playbook wins**. For example, short original film audio lines are allowed, and mix loudness follows the guide.

**The 2-second rule still applies to Shorts** (user decision, 2026-12-03; ceiling lowered from 5 s to 2 s on 2026-12-05). Cutting rules 1, 2, and 5 apply:

- Every clip is under 2.0 s.
- Any forward jump within the same source needs at least a 3.0 s source skip (raised from 1.0 s on 2026-12-04 after the Edge of Tomorrow claim).
- `check.py` `copyright_cut_safety` must pass.

Where Yandou holds a shot for 2 s or longer, split it with a cutaway, or a forward skip of ≥ 3.0 s. Rulebook items the playbook doesn't cover still apply (Gate 0, logos, no reused footage, licensed music, script gates).

When starting a new Short, follow "New Short: order of work" at the end of this file.

**Cutting-rule targets relaxed for Shorts:** rule 3's ~1.5 s target is replaced by Yandou's distribution (median ~1.6 s), capped below 2.0 s, and rule 4 allows Yandou-style short film lines, which must still be under 2.0 s.

## Script voice (user decision, 2026-12-03)

Ra has no script voice of its own for now. **Shorts** follow Yandou's voice (`movie-recaps-shorts` scripts reference). **Long-form** follows Movie Recaps' voice (`movie-recaps-longform` scripts reference). The Spotter persona is retired. Gate 1 commentary is still required in both, written in the competitor's own voice. This stands until the user designs a Ra voice.

## Long-form (brand style, editing, thumbnails)

For any long-form 16:9 recap script, edit, packaging, or thumbnail, read [brand/long-form.md](brand/long-form.md) and use the `movie-recaps-longform` playbook ([SKILL.md](../../../../.agents/skills/movie-recaps-longform/SKILL.md)) for the craft: scripts, titles, thumbnails, description and tags, visual editing, audio. The Next Prime Recap thumbnail guide is retired; don't recreate it. Precedence: copyright rules > brand/long-form.md > playbook.

When starting a new long-form recap, follow the order of work below.

## New long-form recap: order of work

User decision, 2026-12-03. Do these steps in this order.

1. **Pick the film and run Gate 0 first.** Check the release window, the studio's risk tier and the trailer inventory (G0.1–G0.3 in [COPYRIGHT_SAFETY.md](../../COPYRIGHT_SAFETY.md)). A great title is wasted on a film we can't safely recap, so the film choice comes before anything else. `tools/research/discover_movies.py` finds candidates (`discover`), or checks named titles (`lookup`) or a local folder (`scan`). It checks G0.1, pre-screens G0.2 and lists trailer links for G0.3. Confirm its tier by hand before writing it in `BRIEF.md`.
2. **Plan the working title and thumbnail concept together, before the script.** Our title style is a one-sentence premise with no film name, for example *"Soldier Is Forced to Relive the Same Deadly Battle Every Time He Dies"*. That sentence is the promise the video has to keep. Writing it first does three things:
   - The hook (first 30–60 s) is built to pay it off straight away, which keeps the viewers who clicked.
   - It forces a choice of angle: which part of the premise is the click. That choice shapes what the script spends time on.
   - The thumbnail can show something the title doesn't say. [brand/long-form.md](brand/long-form.md) §8 says the title must never repeat the thumbnail, and that only works if the two are planned side by side.

   Record the working title and thumbnail concept in `BRIEF.md`.
3. **Write the script against that working title.**
4. **Finalize the title after the script.** Once the script exists there's often a sharper hook or a better twist to lead with. Rewrite the title then and score it against the playbook's titles reference ([titles.md](../../../../.agents/skills/movie-recaps-longform/references/titles.md) §8): 11–17 words, 65–90 characters, Title Case, no colons or question marks. Log the final title in `PROMO.md` with the G1.8 metadata check.
5. **Pick shots by what they show, before building the cut** (user rule, restated 2026-12-09 after cut v1 of *The Intouchables* missed it). Every clip shows what its line says while it's said: the named character, the place or the action. If no such shot is left, use the closest shot from **the same scene**; never a shot from another scene. A film range or a position in the film is not a match. Gemini watches and writes per-line shot picks (`media/shot_picks.tsv`; format in `projects/long/the-intouchables/GEMINI_SHOT_MATCH.md`), and Claude's cut builder takes candidates only from those picks. A line with no usable shot gets rewritten, never covered with unrelated footage. The same rule applies to Shorts.

## New Short: order of work

User decision, 2026-12-06. Do these steps in this order. The owner of each step is in brackets, following the AGENTS.md lanes.

1. **Pick the film and run Gate 0** [Claude]. Check the release window and the studio risk tier with `discover_movies.py lookup`, and confirm the tier by hand. Hand the trailer shot inventory (G0.3) to Gemini. Write `BRIEF.md`: source file and specs, subtitle file (check that it lines up with the source), Gate 0 results.
2. **Pick the segment** [Claude proposes, user picks]. Offer 2–4 segments, each with a one-line hook (scripts reference §12, step 1). Record the pick in `BRIEF.md`.
3. **Watch the segment** [Gemini]. Write the text beat log `WATCH.md` (AGENTS.md handoff rule 5) and the trailer shot list in `MEDIA_NOTES.md`.
4. **Write the script** [Claude]. Use Yandou's voice ([scripts.md](../../../../.agents/skills/movie-recaps-shorts/references/scripts.md)), working from `WATCH.md` and the segment's subtitles. Fact-check every claim, spot-checking frames only where needed. Log Gate 1 and the playbook self-check in `SCRIPT_NOTES.md`, with working titles. **The user approves the script before anything else is made.**
5. **Voice and music.** Voiceover [Gemini]: synthesize it with the channel's Fish voice and settings, and log them in `VO_NOTES.md`. BGM [user]: Google Flow Music, own or licensed only (G3.3).
6. **Build the edit** [Claude]. Build `timeline.json` to [brand/short-form.md](brand/short-form.md) and the playbook's visual-editing and audio references:
   - every clip under 2.0 s, and at least 3.0 s skipped between consecutive clips from the same source;
   - no reused footage, and no logos or credits;
   - film lines under 2.0 s;
   - music 12–14 dB under the voice, about −8 to −9 LUFS overall.

   Log Gates 2 and 3 in `EDIT_PLAN.md`. Write the caption timings to `captions/captions.json` ([tools/captions](../../../../tools/captions/README.md)). Don't render a caption overlay: captions go on live in After Effects at step 10 (user decision, 2026-12-08).
7. **Render and check (Gate 4)** [Claude]. Run `render.py` (the render has no captions), then `check.py`, which must report zero fails, including `copyright_cut_safety`. Then inspect a contact sheet of the render.
8. **Review the cut** [Gemini watches, Claude fixes]. Gemini confirms the footage matches the narration. Claude makes the fixes in the repo and re-runs `check.py`.
9. **Final polish** [user, in CapCut]. `check.py` doesn't cover these edits. Run `capcut_check.py` on the draft where possible. Export a caption-free 1080x1080, 30 fps, 20–30 Mbps `.mp4` with the final audio mix.
10. **Captions in After Effects** [Claude: JSON and loudness check; user: AE] (user decision, 2026-12-08).
    - If the polish changed any narration timing, Claude rebuilds `captions.json` from the CapCut draft with `capcut_to_captions.py`. Otherwise the step 6 file stands.
    - The user runs `tools/captions/ae/ra_wipe_captions.jsx` in After Effects 2023 on `captions.json` and the CapCut export, fixes captions live in `RA Captions`, leaves the audio at 0 dB, and exports the final H.264 `.mp4` once from the Render Queue.
    - AE re-encodes the audio, so Claude measures that export (`ffmpeg -af ebur128=peak=true`): about −8 to −9 LUFS integrated, true peak at or below −1 dBTP.
11. **Package.** Thumbnail [Gemini]: a raw in-video frame (playbook thumbnails reference). Title and description [Claude]: titles.md §10 (5 candidates, ship at 8/10 or above, no film name, no hashtags); description `Title (Year)` plus 2–4 plain sentences. Log the G1.8 check in `PROMO.md`.
12. **Private-upload test (Gate 5)** [user]. Upload the exact After Effects export from step 10 as Private, wait for Checks, and log the result. If a range is flagged, fix it and re-test before publishing. Then publish and save the video id in `youtube.json`.
13. **Post-mortem** [Claude]. Pull analytics with [tools/analytics](../../../../tools/analytics/README.md) and write `POSTMORTEM.md`, which maps the retention drops onto the cut. Feed what you learn back into the Shorts playbook.
