# Task for Gemini: watch segment B′ of The Thing (2011) and list its trailer shots

**From:** Claude, 2026-12-08. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first.

**The user picked segment B′ on 2026-12-08** ([BRIEF.md](BRIEF.md) §4). The Short targets at least 80% stayed to watch, at least 70% average viewed, and a retention curve that never drops below 70%, so pacing and readable creature shots matter more than usual.

**The plan this watch serves:** the user wants the Short to open in the middle of the action, with the creature on screen a lot, to push retention. So the script will:

- open on the helicopter, where someone on board turns into the creature mid-flight;
- rewind one or two sentences to the bloody fillings Kate found in the shower, which gives the rule;
- climb to Juliette's transformation as the climax;
- end on a jump to the teeth test.

The creature shots and their brightness matter most.

## Why

- **The beat log:** this is step 3 of CHANNEL.md's "New Short: order of work". Claude writes the script from your text beat log (`WATCH.md`) and the subtitles, not from the footage (AGENTS.md handoff rule 5).
- **The trailer list (Copyright Gate 0, G0.3):** it lets Claude keep trailer shots brief and never back to back (G1.7, G2.6). Content ID registers trailers as separate, short references, so a few seconds of trailer shots can match a large share of one (COPYRIGHT_SAFETY.md §8, "trailer trap").
- **Higher stakes than usual:** this is our first Short from a High-tier studio (Universal). The user is running it under the normal Shorts rules as an experiment (BRIEF.md §3), so the trailer list matters more than on earlier Shorts.
- **Darkness:** the user dropped Pitch Black because most of it is dark. Say which shots are too dark to read once cropped to a square.

## What to watch

- **Main range: 1980–3100 s (33:00 → 51:40).** Claude's outline from the subtitles, which your log confirms or corrects:
  1. The autopsy of the burned creature, then the tissue sample ("They're imitating him.", 38:09).
  2. The helicopter leaves with Olav.
  3. Kate finds bloody fillings in the shower and runs out to stop the helicopter ("Carter! / Carter, wait!", 41:21).
  4. Someone on board turns, and the helicopter crashes ("They crashed here, right behind this ridgeline.", 43:26).
  5. "We have no helicopter or radio." (44:32)
  6. Kate explains the fillings ("It can clone cells, but not inorganic material.", 46:23).
  7. She confides in Juliette, Juliette turns ("It got Karl.", 49:50), and it's burned ("Burn it!", 50:28; "Burn in hell.", 51:37).
- **Exit range: 3600–3870 s (60:00 → 64:30), the teeth test.** "Lars has fillings." (60:56), "It can't imitate inorganic material." (60:59), "Anyone else with porcelain fillings? / Or clean teeth?" (63:13–63:15). The Short jumps here for its last line, so we need the strongest open-loop moment in this range.
- **Skip 3100–3600 s** (the survivors' night return and the vehicles). It's the darkest stretch nearby (square crop 79% dark), and the script won't use it.
- **Film:** `D:\Movies\Movies\The.Thing.2011.720p.Bluray.mkv.mkv` (1280x536, 23.976 fps). Use **its** timestamps.
- **Audio: map the English track explicitly** (`-map 0:v:0 -map 0:a:1`, which is stream 0:2). The first audio stream (0:1) is a Persian dub, and ffmpeg's default choice takes it, because both tracks are stereo.
- **Subtitles:** [The.Thing.2011.720p.Bluray.en.srt](The.Thing.2011.720p.Bluray.en.srt) in this folder. It's English with the ads removed, and it lines up with the .mkv with no offset. Norwegian lines appear in it as English translations.
- **Media rules (AGENTS.md):**
  - Watch proxies, never the raw file: 854–960 px wide, 15–24 fps, H.264 crf 30–32, AAC 64k.
  - Split the 23 minutes (1980–3100 s and 3600–3870 s) into chunks of about 5 minutes, each watched by a subagent that returns text only.
  - Keep the total attached media under 15–20 MB, and use JPG contact sheets for framing and darkness.

## What to log

### 1. Beat log (the main deliverable)

| Column | What goes in it |
|---|---|
| Start–end (s) | .mkv seconds, to 0.1 s |
| What happens | Plain description of the action |
| Who's on screen | Kate, Sander, Carter, Jameson, Juliette, Lars, Olav… |
| Dialogue / sound | The exact English words (quote them; for Norwegian lines, the subtitle's English), or the key sound |
| Story meaning | What the moment tells the viewer (for example "Kate realises someone on the helicopter is a copy") |
| Best shot(s) | 1–3 timestamps that show the beat most clearly, each 1–3 s long, with the subject's horizontal position (left / centre / right, or an x pixel value). We crop 536x536 squares out of the 1280x536 frame |
| Brightness | OK / dim / too dark, as it would read in a square crop, even with a gamma lift |

Make sure the log answers these. Claude's outline comes from the subtitles and memory, and none of it is confirmed yet:

- **The autopsy:** What do they find inside the burned creature? Is Henrik's body there, and how formed is it? What is "Henrik broke his arm last year" (36:31) about? Is a metal plate or pin shown?
- **The helicopter (the hook):** Who boards? When does it lift off? What does Kate see and do when she runs out? Who turns on board, and how? What does the crash look like? Is it day or night?
  - Give the **first frame where the creature is clearly visible** in the cabin, how long it stays on screen, and its 3 clearest shots with their brightness. The Short's first 2 seconds come from here.
- **The fillings:** Where exactly does Kate find them, and what do they look like on screen? Is there a clear close-up?
- **The argument:** Who opposes Kate, and who leaves for the crash site ("Lars, Colin, get the gear.", 46:54)?
- **Juliette (the climax):** Where does it happen? Who says "I saw Colin coming from the showers" (47:50)? What does the transformation look like? Who is attacked, and who burns it, where?
  - List her **clearest creature shots** in order, with brightness. They carry the climax, and one may become the thumbnail.
- **The teeth test (the exit):** Who is checked, in what order, and how? Who has fillings? Who is left under suspicion? Where does the tension peak? Give the moment that would make the strongest last line, with its clearest frame.

### 2. Shot-cut list

The time of every hard cut in 1980–3100 s and 3600–3870 s. Claude uses it to keep every clip under 2.0 s without cutting mid-shot, and to plan forward skips of at least 3.0 s. Save it as `cuts.csv` in this folder (one cut time in seconds per line), and note the method and threshold in `WATCH.md`.

### 3. Darkness and usability notes

- Which shots are too dark, blurry or cluttered to read in a square crop, even with a gamma lift? Suggest a usable alternative in the same beat wherever you can.
- Does a burned-in watermark or site logo appear anywhere in the range? Claude's average-frame check found none, but one shown for only a few seconds could slip through.

### 4. G0.3 trailer inventory (goes in `MEDIA_NOTES.md`)

- **Trailers (official, from TMDB):**
  - https://www.youtube.com/watch?v=mg6tKVdMNdM
  - https://www.youtube.com/watch?v=XcrlSQ3plZA
  - https://www.youtube.com/watch?v=JIdw2B6zipc

  Download them into `niches/movie-recaps/research/2026-12-08-the-thing-trailers/` (gitignored), with a short `README.md` (AGENTS.md handoff rule 2). Watch proxies, never the raw files.
- **Shot table:** one row per trailer shot from the film's 1980–3100 s and 3600–3870 s ranges, with these columns:
  - Trailer;
  - trailer time (s);
  - film time (s, to 0.5 s);
  - what it shows;
  - audio reused? (quote any film line the trailer plays).
- **Hot zones:** film ranges inside those two ranges that are covered by two or more trailer shots, or by more than one trailer. Juliette's transformation is the most likely one.
- **Trailer lines:** every film line the trailers play that falls inside those ranges. The script may keep 1–4 short film lines, and these are the ones to avoid.
- **Elsewhere in the film (optional, if it's quick):** other trailer shots, with rough .mkv times.
- **Unplaceable shots:** if a trailer shot is a VFX variant or an alternate take you can't place in the film, list it as "not found in film" with its trailer time.

## Rules

- **Tag every claim [measured] or [observed].**
  - [measured]: timestamps, cut times and durations.
  - [observed]: descriptions, story meaning and matches judged by eye. Mark any match you're unsure of as "probable".
- **Don't guess unclear moments.** Write "unclear" with the timestamp, so Claude can check those frames.
- **Don't write narration.** If a film line would make a good clip, flag it with its exact .mkv in/out times. Shorts film lines must be English and under 2.0 s.

## Deliverables

- **`WATCH.md`** in this folder (`projects/shorts/the-thing/`): sections 1–3. At the top, say who ran it, the date, and the tools or method.
- **`MEDIA_NOTES.md`** in this folder: section 4, under the heading `## G0.3 Trailer inventory`.
- **`cuts.csv`** in this folder: the shot-cut list.

## Ownership

- **Don't edit** `BRIEF.md`, or any later `SCRIPT_NOTES.md`, `EDIT_PLAN.md` or `timeline.json`. Claude updates the G0.3 row in `BRIEF.md` from your `MEDIA_NOTES.md`.
- After this, Claude writes the script (step 4), and the user approves it before anything else is made.
