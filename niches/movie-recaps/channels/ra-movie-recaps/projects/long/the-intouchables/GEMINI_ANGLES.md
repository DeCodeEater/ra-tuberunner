# Gemini brief: add camera angles to the shot picks (Movie Recaps-style cut)

**From:** Claude, 2026-12-09. **Channel:** Ra Movie Recaps (long-form). Read [AGENTS.md](../../../../../../../AGENTS.md), the channel's [CHANNEL.md](../../../CHANNEL.md) and this project's [BRIEF.md](BRIEF.md) §7 first.

## Why this brief exists

The user decided this video follows **Movie Recaps' current (2025–26) editing style 100%** (BRIEF.md §7). The playbook [visual-editing.md](../../../../../../../.agents/skills/movie-recaps-longform/references/visual-editing.md) was rewritten to match it, from your transitions study. Claude is rebuilding the cut in that style. Three things change for the picks:

1. **A new camera angle on almost every cut.** Movie Recaps changes angle or scene on 94% of cuts, and never stacks 3 shots from the same angle (§2.5). Cut v2.1 stacked 3–8 close-ups of Philippe in several places, because the builder couldn't tell angles apart. It needs a label per pick.
2. **Story order is kept for travel, arrivals and action.** The builder needs to know which picks belong to the same scene.
3. **The old spacing rules are gone.** Clips no longer have to stay under 2 s, and picks no longer need to be 3 s apart. Some shots can be held for 3–6 s where the shot carries the moment.

## What to deliver

Update `media/shot_picks.tsv` in place. Keep every existing line and its six columns unchanged, and **add three columns at the end**, so each line has 9 tab-separated fields. Leave `face` empty where it was empty, but keep its tab. The example lines below are made up, to show the format only:

```tsv
# row	start	end	fit	on_screen	face	angle	scene	hold
h02	502.0	507.1	match	Philippe in motorized wheelchair beside Magalie	left top	two_philippe_magalie	interviews	
h02	514.7	517.7	match	Philippe in motorized wheelchair listening to applicant	left top	philippe_ms	interviews	yes
n10	1907.1	1909.0	match	Car blocked by a parked car at the gate		wide_gate	neighbour_gate	
```

| Column | Meaning |
|---|---|
| `angle` | **The camera setup**, as `<subject>_<size>`. Sizes: `cu` (close-up, head and shoulders or tighter), `ms` (waist up), `ws` (full body or wider), `two` (two people in frame), `insert` (an object or hands), `pov`. For example `philippe_cu`, `driss_ms`, `two_philippe_driss`, `insert_envelope`, `wide_street`. **Use the same label for the same setup within a scene.** If the film cuts back to the exact framing it used before, reuse the label; if the camera moved to a clearly different framing of the same person, use a different size. Labels only need to be consistent within one `scene`. |
| `scene` | A short slug for the place and moment, the same for every pick from that scene, for example `interviews`, `burn_test`, `paragliding`, `kitchen_dictation`. A scene is one location in one continuous stretch of time; when the film leaves and comes back later, use a new slug (`cafe_night_1`, `cafe_night_2`). |
| `hold` | `yes` if this pick works as a **3–6 s hold**: the shot carries the moment on its own (a reaction, a reveal, a landscape, an action that plays out), and the pick is at least 3.5 s long inside one shot. Blank otherwise. Expect roughly 1 pick in 10 to qualify; don't force it. |

## Add picks where a row has only one angle

- **Dialogue rows:** for any row where two or more people talk or react, give picks from **at least two different angles**, ideally speaker, listener and a two-shot. Add new lines to the file for this; follow the existing rules (inside one shot per [media/shotmap/shots.csv](media/shotmap/shots.csv), at least 1.2 s, same scene, the forbidden ranges in [GEMINI_SHOT_MATCH.md](GEMINI_SHOT_MATCH.md) rule 4).
- **`close` picks:** cut v2.1 had 23 `close` clips (the round-2 list in [GEMINI_SHOT_MATCH.md](GEMINI_SHOT_MATCH.md)). Now that picks no longer need to be 3 s apart, a `match` may be available for some of them. Add it if so.
- **Picks can now sit close together in the film**, even back to back in the same shot. Don't add near-duplicates on purpose, but don't drop a good pick because it's within 3 s of another.

## Rules that don't change

- Every clip shows its line, or the closest shot from the same scene (`fit` as before). Never a shot from another scene.
- Never in 0–26 s, 315–462 s or 6455 s onwards.
- Prefer bright shots on dark rows.
- Name-tag rows keep their `face` positions.

## How to work

- Same media rules as before (AGENTS.md): contact sheets and 480p proxies, never the raw 1080p file; one subagent per chunk, returning text only. Use the chunks from GEMINI_SHOT_MATCH.md (hook, chapters II–IV, ending).
- You watched these shots for the picks already; your contact sheets in `media/sheets/` and [WATCH.md](WATCH.md) should cover most of the labels without rewatching.
- When you're done, add a short note at the end of this file: how many picks you labelled, how many you added (per chunk), any rows that still have only one angle (and why: for example, the film only shows one), and anything marked unclear with its film time.

Don't edit `build_timeline.py`, `cutlist.json` or any file other than `media/shot_picks.tsv` and this one.

---

## Done (2026-12-09): how the picks were labelled

Gemini built the contact sheets and ran six chunk reviewers. Five finished before its quota ran out; the Chapter II-A reviewer didn't, and nothing had been written to the picks file yet. Claude finished the job from Gemini's saved results.

- **Raw results:** `niches/movie-recaps/research/2026-12-09-intouchables-edit/angle_results/`: the five Gemini chunk reports, `ch2a_claude.txt`, and a backup of the picks file from before the merge (`shot_picks.before_angles.tsv`).
- **Who labelled what:**
  - **Gemini [observed]:** hook, Chapter II-B, III, IV and the ending. 635 existing picks labelled, 55 new picks added.
  - **Claude [observed]:** Chapter II-A (n01–n22, 143 picks), from one mid-pick thumbnail per pick. Those labels are less certain than Gemini's, because a moving camera can change the framing within a pick.
- **Result:** `media/shot_picks.tsv` has 836 picks, all with 9 columns: 740 `match`, 79 `close`, 14 `drop`, 3 `none`, and 70 `hold`.
  - **No row has only one angle.** Some still have only one setup per speaker (for example l01, l02, l17, l20, l21, e16, e17, and f05, which is one continuous take). The film doesn't offer more.
- **The original descriptions were wrong in places.**
  - **Claude spot-checked 4 disputed frames from the film itself, and the reviewers were right every time.** The "paraglider wing" (4972.7 s) is Driss in a red helmet. "Philippe sitting quietly" (3594.2 s) is Yvonne. The "portrait at a window" (6197.4 s) is the shave. "Driss listening" (3078.7 s) is Philippe.
  - **63 picks had their fit or description corrected,** each marked `[corrected]` or with a bracketed note. Claude judged each fit against the row's narration.
  - **Cut v2.1 used some of these wrong descriptions,** so some of its clips don't show what their line says.
- **New `fit` value, `drop`:** 14 picks show a different scene from their line. The builder skips them; they stay in the file for the record. They are:
  - L82, which moved to h13 as a new pick
  - L165, L170, L171, L194, L208
  - L286–L289: kitchen shots under the fireplace dictation
  - L476, L486, L487: Driss's room under the study scenes
  - L764: the parked Maserati under the paragliding facts
- **Name-tag faces:** Adama (n44) is set to `right` on L411–L412 and cleared on L413–L415, where the tag would have pointed at Driss. Yvonne (h11): L73 is `right`, and L74 (Driss) is cleared.
- **Unclear [observed]:** L410 (3003.3 s, is Adama in the doorway?), L414 (3016.1 s, both backs turned), L701 (6040.7 s, is Philippe in frame?), L724 (6132–6162 s, a 30 s take with one thumbnail), L779 (6175.2 s, a dark silhouette).
