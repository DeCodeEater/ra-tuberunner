---
trigger: model_decision
description: "Ra Movie Recaps long-form footage rules (EDITING_RULES.md): shot choice, scene reuse, shot order, slow motion, transitions, approvals. Read before picking shots or changing a long-form cut."
---

# Editing Rules: Choosing and Cutting Footage (Long-Form)

**Who reads this:** every agent or editor who picks shots for, builds or changes a Ra Movie Recaps **long-form** cut.
**What it is:** the user's rules for matching film footage to the narration (user decision, 2026-12-10). It is the one home for shot choice, scene reuse, shot order, slow motion, transition types and approvals.
**Scope:** long-form only, for now. Shorts follow [brand/short-form.md](../../niches/movie-recaps/channels/ra-movie-recaps/brand/short-form.md) and the Shorts playbook.

**Copyright comes first.** [core-copyright](core-copyright.md) and the [rulebook](movie-recaps-copyright.md) sit above this file. They still require no logos or credits, as few trailer shots as possible, no repeated frames, and the Private upload test. Nothing here relaxes them, except approved long clips (§2).

## 1. What decides a shot

The narration decides what the viewer sees. The film's own timeline doesn't. When rules pull against each other, this order settles it:

1. **Narration accuracy:** it shows what is being said.
2. **Story logic:** it makes sense at this point in the story.
3. **Continuity:** place, people and situation fit the clips around it.
4. **Picture quality:** clear, well lit, engaging.
5. **Variety:** no needless repeats or similar angles in a row.
6. **The other rules in this file.**

A beautiful clip of the wrong event is the wrong clip. A repeated scene that shows the line beats unrelated footage used for variety. If following a rule would hurt the story, flag it (§9).

## 2. Clip length

- **Every clip is under 2 seconds.** Shorter is fine when the action still reads. Don't stretch a clip because the line is longer.
- **Longer only with the user's approval,** for an important action that can't be understood in 2 seconds. The request names the clip, why 2 seconds isn't enough, and the length proposed.
- **The approval covers the picture only.** It never extends the film's own sound, and long-form carries none anyway.
- Log each approved clip in `approved_clips.json` in the project folder. The checks pass only clips listed there:

```json
{"long_clips": [{"in": 1234.5, "out": 1237.3, "on_screen_s": 2.8, "line": "h12",
                 "why": "the fall needs its landing", "approved": "2026-12-10"}]}
```

`in` and `out` are film seconds. `on_screen_s` is only needed if the clip is slowed.

## 3. Reusing a scene

- **After using a scene, use at least 3 clips from other scenes before going back to it.** This covers the whole scene: another shot or angle from it still counts as reuse (user decision, 2026-12-10). A scene is one continuous event in one place: a `scene` row in the film log.
- Before going back sooner, search the whole film for another clip that shows the line, and use it if it fits.
- **If nothing else fits, stay in the scene** and use a different moment of it. Accuracy comes before variety (§1). Never use an unrelated clip just to keep the gap. Note the line and "no other scene shows this" in `EDIT_PLAN.md`.
- **Never replay the same frames** (rulebook H4), and never play the later part of a shot and then the earlier part.

`chatcut_check.py --scenes media/film_log.tsv` counts the clips that go back early. It's a warning, not a fail.

## 4. Camera angles

- Start each clip on a different angle from the one before it. Similar angles are fine when nothing better exists, but never 3 in a row.
- Prefer one continuous angle inside a clip. One film cut inside a clip is acceptable when needed; more than one is not.

## 5. Finding footage

- **Search the whole film.** A shot from much later can play early if it shows the line better. Film order is flexible; the story told must stay clear.
- **Keep the steps of one continuous action in order:** travel, an arrival, a fight, cause then effect.
- **Never spoil.** A shot from later in the film must not reveal a person, event or change the narration hasn't reached.
- **Split each line into the actions it describes** and give each one footage. At our narration speed, 2 seconds is about 7 words, so most sentences take 2–3 clips. Don't cut more than the meaning needs.
- **Don't choose a shot because someone is talking in it.** If the line says soldiers approach the hideout, show them approaching.
- **Keep continuity.** Don't jump to another place or time if it would confuse the viewer, even when the person shown is the one being named.
- **Emotion:** the clip has to fit both the meaning and the feeling of the line.

**When several clips fit,** rank them: accuracy, engagement, fit with the clips around them, no repetition, angle and action, picture quality. Drop trailer shots first where another clip works, since the most striking shots are often in the trailer (G1.7).

**When the film doesn't show the event,** search it all, then try combining clips that tell it together: the creature moving under the sand, then soldiers looking the other way. Never contradict the line, and never fill a gap with random footage. If it still doesn't work, flag it (§9).

## 6. Slow motion

- Only where it improves the edit: the line outlasts the action, and slowing it helps the pace.
- **At most 7–10 slowed clips per video,** spread out, never two in a row.
- A slowed clip still has to stay under 2 seconds **on screen**, unless approved (§2).
- No speed-ups.

## 7. Transitions

- **About 20–25% plain dissolves; direct cuts for the rest** (user decision, 2026-12-10). Dissolve length is in [brand/long-form.md](../../niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md) §5.
- **Nothing fancy:** no blurs, light leaks, luma blends, wipes, zooms or flashes.
- If a dissolve doesn't suit a join, use a direct cut. Flag it only if neither works.
- The fade from black at the start, the fades at act breaks and the fade into the end card stay (brand file §5).

## 8. Plan, then edit

1. **Plan the whole video first:** for each line, the intended picture, film time, chosen clip, length, and any problem.
2. **Change the plan when you find better footage,** and update the plan file too.
3. **Never replace a shot the user chose** unless they ask.

**Film log** (`media/film_log.tsv`, once per film, Gemini): tab-separated `start`, `end`, `level`, `tags`, `what`. One `scene` row per scene and one `shot` row per usable shot. Searching the whole film depends on it.

**Shot picks** (`media/shot_picks.tsv`, Gemini): one row per pick, best first for each line.

| Column | Meaning |
|---|---|
| `row` | Script line id |
| `start`, `end` | Film seconds |
| `fit` | `match` shows the line; `close` is the best stand-in and makes sense in the story; `none` means nothing usable, with the options in `note` |
| `on_screen` | Who and what is visible, with names |
| `face` | Name-tag lines only: where the face sits |
| `note` | Why this pick, and any drawback |

## 9. What needs the user's approval

1. A clip of 2 seconds or longer.
2. An important line with no suitable footage.
3. A compromise that could change what the line means.
4. A join where neither a dissolve nor a direct cut works.

For each, give the exact line, the footage or change proposed, the problem, the options with film times and their pros and cons, and your recommendation. **Rewriting the line** is always one of the options.

**Send them as one list per stage** (hook, then the rest), not one at a time. Decide everything else yourself within these rules.
