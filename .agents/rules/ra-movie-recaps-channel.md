---
trigger: model_decision
description: "Ra Movie Recaps channel entry point (CHANNEL.md): files, rules, order of work, how we edit. Read in full before any Ra script, edit, thumbnail, title or upload."
---

# Channel: Ra Movie Recaps

**Who reads this:** every agent or editor working on a Ra Movie Recaps script, edit, thumbnail, title or upload.
**What it is:** this channel's entry point. It covers what the channel makes, where its files live, which rules apply, and the order of work. Read it in full before any Ra task.

**Niche:** [movie-recaps](../../niches/movie-recaps/NICHE.md). The niche's copyright rulebook and competitor research are shared with any other channel in it.
**Formats:** long-form 16:9 movie/TV recaps (fully narrated) and 1:1 Shorts (Yandou style).

## Folder map

| Path | What it holds |
|---|---|
| [../../COPYRIGHT_SAFETY.md](movie-recaps-copyright.md) | Niche level: the movie/TV copyright rulebook and its Gate 0–5 checklists |
| [EDITING_RULES.md](ra-movie-recaps-longform-editing.md) | Long-form: choosing and cutting footage, and what needs the user's approval |
| [brand/long-form.md](../../niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md) | Long-form brand: colors, fonts, watermark, chapter cards, end card, editing signature, sound |
| [brand/short-form.md](../../niches/movie-recaps/channels/ra-movie-recaps/brand/short-form.md) | Ra's Shorts decisions on top of the `movie-recaps-shorts` playbook (film-audio lines, loudness, captions) |
| [brand/assets/](../../niches/movie-recaps/channels/ra-movie-recaps/brand/assets/), [brand/motion/](../../niches/movie-recaps/channels/ra-movie-recaps/brand/motion/) | `watermark.png`, `end_card.png`; the Remotion chapter cards and name tags |
| `projects/long/<film>/`, `projects/shorts/<film>/` | One folder per video, with the file set below (`media/` and `out/` are gitignored) |
| `analytics/` | Pulled YouTube analytics (gitignored), from [tools/analytics/](../../tools/analytics/README.md) |
| `../../research/` | Niche level: competitor downloads from `tools/research/` (gitignored) |

### Project files (new projects, from 2026-12-09)

Keep to this set, so every project reads the same way. Add a section to one of these rather than a new file.

| File | Owner | Holds |
|---|---|---|
| `BRIEF.md` | Claude | Film, source file and specs, subtitle file, Gate 0, segment pick, working title and thumbnail concept, the user's decisions for this video |
| `WATCH.md` | Gemini | The beat log (AGENTS.md handoff rule 5), the trailer shot list (G0.3), darkness notes, the strongest moments and flat stretches |
| `SCRIPT.md` | Claude | The script, Gate 1, the playbook self-check |
| `EDIT_PLAN.md` | Claude | Where the cut lives (ChatCut project and timeline ids), voiceover and music notes, Gates 2–4 with the `chatcut_check.py` result, review findings and what was done about them |
| `PROMO.md` | Claude | Title candidates and score, description, thumbnail pick, G1.8 |
| `HANDOFF.md` | whoever asks | The open task for the other agent. Replace it when the task is done; git keeps the old ones |
| `approved_clips.json` | Claude | Long-form: the clips of 2 s or longer the user approved (EDITING_RULES.md §2) |
| `youtube.json`, `POSTMORTEM.md` | Claude | The upload's id, and the post-mortem from [tools/analytics/](../../tools/analytics/README.md) |

Projects started before 2026-12-09 keep their own files.

## Rules and precedence

**Precedence:** [.agents/rules/core-copyright.md](core-copyright.md) and [COPYRIGHT_SAFETY.md](movie-recaps-copyright.md) > brand files and [EDITING_RULES.md](ra-movie-recaps-longform-editing.md) (long-form) > playbooks. The cutting numbers (the 2-second clip ceiling) live in core-copyright only; they apply to long-form and Shorts alike. Copyright-core also holds the one exception: clips the user approved (long-form only).

**Skills:** the niche playbooks `movie-recaps-longform` and `movie-recaps-shorts` (scripts, titles, thumbnails, description and tags, visual editing, audio) hold the craft. The brand files hold Ra's own choices. Shared skills: `edit-checks` (tools for the edit and its checks), `reference-video-analysis` and `channel-research` (refreshing the playbooks).

### Copyright rulebook (mandatory)

1. **Read [COPYRIGHT_SAFETY.md](movie-recaps-copyright.md) in full** at the start of any recap or recap script. For Shorts, read its Section 0 too.
2. **Log each gate** (`## Copyright Gate N`, each item PASS / FAIL / N/A) in the project's `EDIT_PLAN.md` (Gate 1 in `SCRIPT.md`): Gate 0 film choice, Gate 1 script, Gate 2 the cut, Gate 3 audio, Gate 4 final-cut QC, Gate 5 Private upload.
3. **Private-upload test before every publish** (user decision, 2026-12-04). Upload the exact exported file as Private, wait for YouTube Studio's Checks, and log the result (G5.1). If a range is flagged, fix it and re-test. Edge of Tomorrow skipped this and was claimed after going public.
4. **Any FAIL blocks** until it is fixed or the user accepts the risk in writing (log that in the gate).

### Shorts

The `movie-recaps-shorts` playbook (measured from Yandou) is the complete editing, audio, caption and thumbnail spec, with Ra's decisions in [brand/short-form.md](../../niches/movie-recaps/channels/ra-movie-recaps/brand/short-form.md). Where it conflicts with brand/long-form.md or the items in the rulebook's Section 0, the Shorts playbook wins. The cutting rules in core-copyright still apply: where Yandou holds a shot for 2 s or longer, split it with a cutaway.

### Long-form

Read [EDITING_RULES.md](ra-movie-recaps-longform-editing.md) and [brand/long-form.md](../../niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md), and use the `movie-recaps-longform` playbook for the craft.

### Script voice (user decision, 2026-12-03)

Ra has no script voice of its own for now. Shorts follow Yandou's voice, long-form follows Movie Recaps' voice (each playbook's scripts reference). Gate 1 commentary is still required, written in the competitor's own voice.

## How we edit (user decision, 2026-12-09)

These apply to both formats.

1. **ChatCut is the editor of record.** The cut lives in a ChatCut desktop project, and what ships is exported from it. How agents place clips: [chatcut notes in AGENTS.md](../../AGENTS.md#editing-in-chatcut).
2. **Shots are picked by what they show.** Every clip shows what its line says while it's said: the named character, the place or the action, never a shot picked by film position alone. Gemini watches and writes ranked picks for each line (`media/shot_picks.tsv`), and the cut builder takes candidates only from them.
   - **Long-form:** [EDITING_RULES.md](ra-movie-recaps-longform-editing.md) sets how footage is found, reused, ordered and joined, and what needs the user's approval (user decision, 2026-12-10).
   - **Shorts:** if no such shot is left, use the closest shot from the same scene, never one from another scene. A line with no usable shot gets rewritten.
3. **The user approves the hook shot by shot first.** Claude places only the hook (long-form: the first 60 s; Shorts: the first 15 s) in ChatCut. The user watches it and swaps any shot there. Claude reads the changes back and builds the rest around them. Retention is decided in the hook (Edge of Tomorrow lost 40% by 0:30; John Carter lost 26 points at 0:03–0:09).
4. **Agents make the rough cut; the user makes the picture pass.** Claude places the full rough cut. The user does the main picture pass in ChatCut, which is the real edit, not a final polish. Claude then runs `chatcut_check.py` and reports each rule break with its clip, time and two fix options; the user picks. Fix a rule break with a shot from elsewhere, never by reordering the steps of one action.
5. **Gemini watches once.** One watch of a proxy of the user's cut before the Private upload, with findings as one list for the user. No review rounds unless the user asks for one.

## Watching a film in parallel

User decision, 2026-12-11, for both formats. The main Gemini chat is the **parent**: it starts `film-watcher` subagents and keeps the records, but watches nothing itself. `film-watcher` can't start subagents, so this can't be handed to one of them.

1. **Check the files first.** `media/watch/` needs a proxy (`part_NN.mp4`) and shot sheets (`part_NN_shots_*.jpg`) for every part listed in `BRIEF.md`. If any are missing, ask for them or build them one at a time before starting. Four watchers encoding at once would stall the laptop.
2. **Check the Gemini allowance** (the user, in Antigravity; or `agy usage`). Don't start a batch on a nearly empty one.
3. **Setup, alone.** One `film-watcher` with the stage `setup`. Wait for it.
4. **Watch in batches of 4.** Start the batch in one step: one `invoke_subagent` call per part, with `TypeName: film-watcher`, `Workspace: inherit`, and a prompt giving the project folder and the stage `part N`. Never give one watcher two parts.
5. **After each batch,** add the new faces from the reports to the cast sheet, then run `uv run python tools/watch/join.py <project>`. Its few lines of output show which parts are watched and checked and any gaps; don't open the part files yourself (user decision, 2026-12-13: the joining is a script, so no agent rereads the whole log). Re-run a failed or half-done part with a fresh watcher, and only then start the next batch. After the first batch, tell the user how much of the allowance it used.
6. **Check in batches of 4,** the same way, with the stage `part N check`.
7. **Finish, alone.** One `film-watcher` with the stage `finish`, once every part is watched and checked. It runs `join.py`, which writes the beat log, film log, `cuts.csv` and darkness notes, then fixes only what `media/watch/review.md` lists and writes the judgment sections.
8. **Re-watch, when needed.** One `film-watcher` with the stage `re-watch`, a film range and the question. Build its proxy, `media/watch/rewatch_<start>.mp4`, first, the same way as the part proxies. It corrects the part files for that range only and runs `join.py` again.

If the allowance runs out partway, finished parts are safe in their own files. Carry on later from the parts table.

## Using the strongest moments

User decision, 2026-12-11, for both formats. `WATCH.md` ranks the film's strongest moments and names its flat stretches. Before writing a line, Claude:

1. **Chooses the hook** from the moments marked `hook: yes`, following the playbook's hook rules. A `spoiler` moment stays out of the hook unless the playbook allows that preview.
2. **Places the rest** through the script, in story order, so no long stretch goes by without one. Set up whatever each moment `needs` before it arrives.
3. **Cuts or shortens the flat stretches,** keeping only what a later moment needs.
4. **Notes the plan in `SCRIPT.md`:** which moments are used and where, and why any of the top five (for a Short, the top three inside the segment) were left out.

The list is Gemini's opinion, so the story, the copyright gates (G1.3 on endings, G1.7 on trailer shots) and the playbook's structure come first. If `WATCH.md` has no such list, ask for it before writing.

## New long-form recap: order of work

User decisions, 2026-12-03 and 2026-12-09. Owners follow the AGENTS.md lanes.

1. **Pick the film and run Gate 0** [Claude]. Release window, studio risk tier, trailer inventory (G0.1–G0.3). `tools/research/discover_movies.py` finds candidates (`discover`), checks named titles (`lookup`) or a local folder (`scan`); confirm its tier by hand. Measure keyframe brightness and say how dark the film is: the user drops mostly-dark films and segments (Pitch Black, 2026-12-08). Write `BRIEF.md`.
2. **Plan the working title and thumbnail concept together** [Claude, user approves]. The title is a one-sentence premise with no film name, for example *"Soldier Is Forced to Relive the Same Deadly Battle Every Time He Dies"*. The hook (first 30–60 s) pays it off straight away; the thumbnail shows something the title doesn't say (brand/long-form.md §8). Record both in `BRIEF.md`.
3. **Watch the film** [Gemini, with `film-watcher` subagents: "Watching a film in parallel" above]. `WATCH.md`: beat log, trailer shots and strongest moments. `media/film_log.tsv`: every scene and usable shot, so footage can be searched across the whole film (EDITING_RULES.md §8).
4. **Write the script** [Claude, user approves]. Movie Recaps' voice, against the working title, from `WATCH.md` and the subtitles. Plan from the strongest moments first ("Using the strongest moments" above). Gate 1 in `SCRIPT.md`. Run the `script-checker` agent once on the finished draft and fix what it finds before the user reads it.
5. **Finalize the title** [Claude]. Rewrite it if the script found a sharper hook, and score it ([titles.md](../skills/movie-recaps-longform/references/titles.md) §8: 11–17 words, 65–90 characters, Title Case, no colons or question marks). Log it in `PROMO.md` with G1.8.
6. **Voice and music.** Voiceover: Fish TTS with the channel narrator voice, measured per line. BGM [user]: Google Flow Music, own or licensed (G3.3). Notes go in `EDIT_PLAN.md`.
7. **Shot picks** [Gemini]. Ranked picks for every line of the video to `media/shot_picks.tsv` (EDITING_RULES.md §8). Claude sends the user one list of anything that needs approval (§9).
8. **Hook in ChatCut** [Claude places, user approves] ("How we edit", 3).
9. **Rough cut in ChatCut** [Claude]. The rest of the cut, with chapter cards, name tags, watermark, end card, narration and bed per brand/long-form.md. The builder's checks and Gates 2–3 go in `EDIT_PLAN.md`.
10. **Picture pass** [user, in ChatCut], then **`chatcut_check.py`** with `--scenes` and, if there are any, `--approved` [Claude] ("How we edit", 4). Gate 4 in `EDIT_PLAN.md`.
11. **One watch** [Gemini] ("How we edit", 5). The user makes any fixes in ChatCut; Claude re-runs `chatcut_check.py`.
12. **Package** [Claude: description; Gemini: thumbnail variants; user picks]. `PROMO.md`.
13. **Private-upload test (Gate 5)** [user]. Export from ChatCut, upload as Private, wait for Checks, log it. Then publish and save the id in `youtube.json`.
14. **Post-mortem** [Claude]. `tools/analytics` → `POSTMORTEM.md`; feed what you learn back into the playbook.

## New Short: order of work

User decisions, 2026-12-06 and 2026-12-09. Owners follow the AGENTS.md lanes. The `shorts-editor` agent can take steps 6–10 on a project the user gives it (AGENTS.md).

1. **Pick the film and run Gate 0** [Claude]. `discover_movies.py lookup`, tier confirmed by hand. Write `BRIEF.md`: source file and specs, subtitle file (check it lines up), Gate 0.
2. **Watch the whole film** [Gemini, with `film-watcher` subagents: "Watching a film in parallel" above], not only a segment (user decision, 2026-12-11: the script needs the full context). `WATCH.md`: beat log, trailer shots and strongest moments. **No segment pick or script until every part is watched and joined into the finished `WATCH.md`.**
3. **Pick the segment** [Claude proposes 2–4 from `WATCH.md`, with one-line hooks (scripts reference §12, step 1), user picks]. Say which candidates suit the next test in [TESTS.md](../../niches/movie-recaps/channels/ra-movie-recaps/TESTS.md). Record it in `BRIEF.md`.
4. **Write the script** [Claude, user approves]. **Before drafting, read [TESTS.md](../../niches/movie-recaps/channels/ra-movie-recaps/TESTS.md)** and name this Short's test in `BRIEF.md` (details at the end of this step), so the draft is written to it. Yandou's voice ([scripts.md](../skills/movie-recaps-shorts/references/scripts.md)), from `WATCH.md` and the segment's subtitles. Plan from the strongest moments first ("Using the strongest moments" above). Gate 1, the playbook self-check and working titles in `SCRIPT.md`. Run the `script-checker` agent once on the finished draft and fix what it finds before the user reads it. **Name one test** in `BRIEF.md` (user decision, 2026-12-12): the one thing this Short does differently from the Shorts before it (for example a loop ending, scripts.md §9, or a different Beat 2), what result would count as a win, and which part of the curve shows it. Take the next test waiting in [TESTS.md](../../niches/movie-recaps/channels/ra-movie-recaps/TESTS.md) unless the user picks another. Keep everything else as usual, so the post-mortem can tell causes apart. **Nothing else is made until the user approves the script.**
5. **Voice and music.** Voiceover [Gemini]: the channel's Fish voice and settings, logged in `EDIT_PLAN.md`. BGM [user]: Google Flow Music, own or licensed (G3.3).
6. **Shot picks** [Gemini] ("How we edit", 2).
7. **Hook in ChatCut** [Claude places the first 15 s, user approves] ("How we edit", 3).
8. **Rough cut in ChatCut** [Claude], to [brand/short-form.md](../../niches/movie-recaps/channels/ra-movie-recaps/brand/short-form.md) and the playbook's visual-editing and audio references: no reused footage, no logos or credits, film lines under 2.0 s, music 12–14 dB under the voice, about −8 to −9 LUFS. Write the caption timings to `captions/captions.json` ([tools/captions](../../tools/captions/README.md)); don't render captions. Gates 2–3 in `EDIT_PLAN.md`.
9. **Picture pass** [user, in ChatCut], then **`chatcut_check.py`** [Claude] ("How we edit", 4). If the pass moved any narration, Claude re-times `captions.json` to the narration clips' new start frames on the ChatCut timeline. Gate 4 in `EDIT_PLAN.md`.
10. **One watch** [Gemini] ("How we edit", 5).
11. **Export and captions** [user; Claude checks loudness] (user decision, 2026-12-08). Export a caption-free 1080x1080, 30 fps, 20–30 Mbps `.mp4` from ChatCut. Run `tools/captions/ae/ra_wipe_captions.jsx` in After Effects 2023 on `captions.json` and that export, fix captions live in `RA Captions`, leave the audio at 0 dB, and export once from the Render Queue. Claude measures that export (`ffmpeg -af ebur128=peak=true`): about −8 to −9 LUFS integrated, true peak at or below −1 dBTP.
12. **Package.** Thumbnail [Gemini]: a raw in-video frame. Title and description [Claude]: titles.md §10 (5 candidates, ship at 8/10 or above, no film name, no hashtags); description `Title (Year)` plus 2–4 plain sentences. `PROMO.md` with G1.8.
13. **Private-upload test (Gate 5)** [user]. Upload the After Effects export as Private, wait for Checks, log it. Then publish and save the id in `youtube.json`.
14. **Post-mortem** [Claude]. `tools/analytics` → `POSTMORTEM.md`; start it with the named test from `BRIEF.md` and whether it won, then list anything else that differed by accident. Fill in the test's row in [TESTS.md](../../niches/movie-recaps/channels/ra-movie-recaps/TESTS.md). Feed what you learn back into the Shorts playbook.
