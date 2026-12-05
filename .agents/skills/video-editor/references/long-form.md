# Long-Form Continuous Recap (Multi-Episode, Tens of Minutes)

Cut multi-episode plots into a 20–60 minute "watch in one sitting" recap: tell the complete storyline in chronological order, alternating between narration blocks and intact original-audio exchanges. The switch-count and character-name limits for 30–240s shorts do not apply here; the `recap` section and `plan.py` can also be used for short videos.

## 1. Footage Notes

- If external scene-by-scene breakdowns exist (storyboards or scripts covering scene numbers, visual actions, and speakers), read them first as the draft base for `MEDIA_NOTES.md`, then verify against generated contact sheets; otherwise write episode-by-episode scene notes: time range, location, characters, visual facts (written after inspecting `frames.py --shots` contact sheets), and key dialogue (tagged with speakers).
- Record only what is visibly seen and audibly heard; mark inferences separately and never treat them as established facts when writing the script.

## 2. Outline & Drafting

- **Long-form videos that keep original dialogue:** see `long-form-script.md` for outlining, highlight listing, drafting, and read-through revision. Use `plan.py script timeline.json` to print the full script combining narration and original-audio dialogue for review.
- **Narration-only long-form videos (no original audio):** don't use `long-form-script.md`. Write the script with the niche playbook's script method (movie-recaps: `.agents/skills/movie-recaps-longform/references/scripts.md` §10).

## 3. The `recap` Section & `plan.py`

Write `recap` inside `timeline.json` (`plan.py build` overwrites `video`, `subtitles`, and narration `at` from it; an optional top-level `crop` applies to every shot—e.g. cropping out hardcoded source subtitles—and individual items may also specify `crop` to override, such as for shots containing promo banners):

```json
{"transcripts": {"s1": "media/ep1.transcript.json"},
 "items": [{"type": "narr", "id": "n1", "seg": "hook", "source": "s1", "text": "He had just lost his job, only to run into his old rival back home", "window": [10.0, 36.0], "shots": [[12.0, 14.6], [30.2, 33.0]]},
           {"type": "orig", "id": "o1", "source": "s1", "in": 40.1, "out": 52.6}]}
```

- Set `window` to the source time range where that sentence's events take place (aligned to timestamps from notes/transcripts around the relevant dialogue), and pick visuals strictly within it. Narration is split at commas into clauses, with one `shots` source span per clause (staying within a single shot and long enough to cover duration).
- **Copyright-safe cutting rule**: Enforce a `< 2.0s` hard ceiling on every uninterrupted clip (video and original audio), skip `>= 3.0s` of source between any two consecutive forward clips from the same source, and target a `~1.5s` median compilation pace (`1.0–1.9s` per shot) across the entire video. `check.py` rejects any timeline with clips `>= 2.0s`, contiguous same-source runs `>= 2.0s` with `< 1.0s` gap, or any same-source forward skip `< 3.0s`.
- Select visuals with `frames.py --shots --window`: pass `--marks` with the timestamps of previously picked clauses (candidates are tagged `*<clause_index>`), `--notes` with timestamped notes or transcripts (attaching descriptions per candidate; always trust the image over text), and `--far` to widen selection to the full scene (tagged `far`). Keep existing shots when they match; swap shots inside the window first when fixing mismatches; only rewrite the clause itself if no usable visual exists, keeping the story and facts accurate. Candidates shorter than the clause duration can be slowed down to 0.75x, though full-length shots are preferred.
- Workflow: `plan.py voice` -> `tts.py --timeline timeline.json --update-timeline` -> inspect candidates with `frames.py <source> --shots media/probe.json --window <window>` to set `shots` -> `plan.py build timeline.json --probe media/probe.json` -> `render.py` / `check.py`.
- `build` measures each clause's actual voiceover duration to schedule shots and subtitles, trimming pauses longer than 1.2 seconds in original-audio clips and snapping in/out points to source cuts. Fix any `ERROR` (shot shorter than 0.75x of clause duration, mismatched clause count) in `recap` and re-run; review every `HINT` (out-of-order footage, repeated frames, overlapping original clips or hook clips repeated in the main body, narration length outside 8–40, shots placed more than 45 seconds outside `window`, or a lead-in narration window extending into the following original clip and spoiling it).

## 4. Acceptance QA

- `plan.py qa timeline.json --out qa` evenly samples 40 main-body clauses, rendering one row per clause with start, middle, and end frames (`sample.json` maps rows to clauses). Verify each row: the character mentioned in the clause appears on screen, the action/prop/emotion is visible, it matches this exact clause rather than the next clause, and flashbacks/present timelines stay consistent. Require at least 36 of 40 passing, plus zero hard failures, flash frames, or repeated shots in `check.py`.
- Also watch the opening 3 minutes in full plus 30 seconds before and after 3 randomly sampled original-audio segments at 1x speed: verify smooth joins, complete dialogue, and zero flash frames or audio artifacts. Explicitly mark anything not watched as "Unverified".
- When samples fail QA, check which category failed: if the script describes something absent on screen, revise the script; if a matching candidate exists in the window, fix `shots`; if no candidate exists at all, check whether `window` was framed in the wrong range.

## 5. Music & Loudness

- Source music embedded in original footage will clash with BGM: run vocal separation (e.g. `demucs --two-stems vocals`) on source footage to extract clean dialogue, mux it back into a separate video file, and point `sources` to it (visuals stay identical, though original SFX will also be stripped).
- Match narration and original-audio loudness: measure samples of both with `ffmpeg -af ebur128`; if they differ by more than 1 dB, set `narration_gain` in `recap` (for example, `1.6` is roughly `+4 dB`), which `plan.py voice` propagates to every narration item.
- Choose instrumental BGM running continuously on a loop across the whole film: keep it playing normally under original-audio segments without ducking or muting (stopping and fading back in makes it sound restarted); do not duck it under narration either—set `mix.duck.bgm_under_narration` no lower than BGM's `gain`. Keep BGM roughly 18 dB below speech (err on the side of quieter); if a track is shorter than the video, crossfade-extend it beforehand to prevent hard loop seams.
