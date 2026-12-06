# CapCut edit log: 2-second rule fix (2026-12-05)

Claude edited the CapCut draft `D:/Capcut/Projects/CapCut Drafts/Mars Made Him A God/` directly, with CapCut closed. **Result: PASS.** 154 clips, none 2.0 s or longer, no forward skip under 3.0 s, no reused footage. Runtime is unchanged (176.27 s), and every cut still sits under its narration line. The narration and music tracks were not touched.

## Revision 3 (2026-12-05): hook opens on the action (VidIQ note)

VidIQ's pre-publish analysis of the Private upload said the first 2 s are the weak point: "a slow shot of the man standing", with the launch only at 3 s. It suggested cutting the first 3 s. We didn't, because the narration "This man took his very first step in a strange desert" fills 0.03–2.63 s, and cutting it would open on "…launched him into the air" with no subject. Instead, only the picture changed. Narration, music, captions and runtime are untouched.

| Timeline | Length (s) | Source (film) | Before | Now | Picture from |
|---|---|---|---|---|---|
| 0:00.00 | 1.37 | 21:14.70 | John close-up (20:47.90), 1.10 s | **an unused jump from the same scene, in one shot: push-off, flight toward camera, crash into the dust.** Scale 2.4, X 0.275 | movie |
| 0:01.37 | 0.53 | 20:54.20 | boot step at 0:01.10 | same clip, 8 frames later (still on "step", 1.39 s) | Topaz |
| 0:01.90 | 0.83 | 20:49.40 | empty desert at 0:01.63, 1.10 s | same clip, tail trimmed | Topaz |
| 0:02.73 → | | | | unchanged | |

- **Copyright check on the hook:** the new clip is 1.37 s and its footage isn't used anywhere else. Desert → launch skips 4.5 s forward. No same-shot rewind.
- **Compound clip flattened:** the user had grouped the whole timeline into "Compound clip2" (pre-rendered). Its tracks are back on the main timeline, as in revision 1, because CapCut plays a compound from its cached render and wouldn't show the edit. The text track (hidden auto-captions) and the caption overlay track came across unchanged.
- **Files:** `capcut/backup_pre_hook_fix_2026-12-05/` (the whole draft folder before this edit, without the compound's render cache) and `capcut/draft_v4_hook_fix_2026-12-05.json` (the hook fix alone). Preview: `out/hook_compare_current_vs_new.mp4`.

### Punch sequence (same revision): `capcut_check.py` PASS

Between revision 2 and this one, the user had reordered the four 0.8 s clips at 2:43.60–2:46.80 into film order, because revision 2's order (flying over the crowd *before* leaping down) looked wrong. Film order plays about 7 s of near-continuous film (40:19.3–40:28.4): 1 contiguous run and 5 forward skips of 0.07–1.20 s. These five clips all come from about 7 s of film, so no film-order arrangement of them alone can reach 3 s skips. One beat had to come from elsewhere.

| Timeline | Length (s) | Source (film) | Clip | Narration over it | Picture from |
|---|---|---|---|---|---|
| 2:42.60 | 1.03 (+1 frame) | 40:19.30 | John reacts (shot ends 40:20.335) | "John could have stayed hidden" | movie |
| 2:43.63 | 0.77 | 40:14.467 | **new: John hiding in the window, beast below** (shot 40:14.454–40:15.246, 23 frames on the 1/30 grid), X −0.1 | "…hidden / instead" | movie |
| 2:44.40 | 0.80 | 40:21.50 | leap down | "he leapt down" | movie |
| 2:45.20 | 0.80 | 40:25.32 | punch | "to stop them" | Topaz |
| 2:46.00 | 0.80 | 40:22.70 | John shouts | "and hit one" | Topaz |
| 2:46.80 | 1.90 | 40:26.53 | warrior flies back (unchanged) | "…just once" | movie |

- **Dropped:** flying over the crowd (40:23.57). It can't sit next to the leap or the punch without a skip under 3 s.
- **Skips:** window → leap 6.3 s, leap → punch 3.02 s, punch → shout is backward (different shots), shout → warrior 3.03 s.
- **Result:** 151 clips, 0 clips ≥ 2.0 s, 0 runs, 0 forward skips < 3.0 s, 0 reused intervals. The 6 rewind warnings are the same as in revision 2, all between different shots.
- **Files:** `capcut/draft_v5_punch_fix_2026-12-05.json` (what's in CapCut now). Preview: `out/punch_fix_preview_2m41-2m49.mp4`.
- **After this revision**, the user opened the draft in CapCut, grouped it into "Compound clip3" (not pre-rendered), and decided to keep the cut as it is.

### Captions (same day): dark glow

The caption overlay was re-rendered with a dark glow. That's a drop shadow plus a soft rim and haze, now Ra's Shorts caption style (brand/short-form.md). The new file is `out/alpha_full/full_qtrle_shadow.mov`. It matches `full_qtrle.mov` on length (176.3 s), fps, frames (5289), size and qtrle/argb alpha, and the caption text and timing are the same. **To do (user, in CapCut):** inside Compound clip3, replace `full_qtrle.mov` on the overlay track with `full_qtrle_shadow.mov`. Then export, and do the Private upload and Checks.

## Revision 2 (2026-12-05): repeated footage and the hook launch

The user reported two problems with revision 1: shots that played twice, and the hook skipping from "launched him into the air" straight to John already on the ground. **Result: PASS.** 151 clips (95 from Topaz, 56 from the movie file). Same runtime and narration timing.

- **Cause of the repeats:** to break up a long clip, revision 1 played the later half of the shot first and then jumped back to the earlier half. The rules allow that, but on screen the same shot plays twice. It happened in 8 places. Each one is now:
  - a single clip (trimmed below 2 s, with neighbours taking the spare time);
  - two pieces of the shot in forward order, at least 3 s apart; or
  - a different shot.
- **Cause of the hook problem:** the boot step runs straight into the launch shot, so the 3 s rule won't let them sit next to each other. Revision 1 moved the launch clip 3 s later, which cut out the jump. The launch is restored (film 20:54.77 to 20:56.57), and the order is now: John close-up (an earlier shot), boot step on "took his very first step", wide desert on "in a strange desert", launch on "and it launched him into the air", then the face in the dirt.
- **Same fault at 2:33.8:** the leap up to the window (c131) had lost most of the leap. It's restored, and the next clip moved to the crowd shot instead.
- **Ending:** the first 0.2 s of the last film line was silent. It was a separate John-medium clip that made his shot appear twice, so it's removed and the Tars shot before it is 0.2 s longer. The line now starts 1 frame later, at the very start of the word. Listen at 2:50.5 to confirm it isn't clipped. The ending is now: John looks up, Tars stares, John's shocked close-up.
- **CapCut rounding:** when it saves, CapCut rounds each film clip's start up to the next 1/30 s. The new draft is already rounded, so a save can't push a skip under 3 s.

| Timeline | Length (s) | Source (film) | What's there now | Picture from |
|---|---|---|---|---|
| 0:00.00 | 1.10 | 20:47.90 | John close-up (earlier shot, crop moved left) | movie |
| 0:01.10 | 0.53 | 20:54.20 | boot step | Topaz |
| 0:01.63 | 1.10 | 20:49.40 | wide desert | Topaz |
| 0:02.73 | 1.80 | 20:54.77 | launch, flight, face-first landing (restored) | Topaz |
| 0:17.73 / 0:19.10 | 1.37 + 1.37 | 21:43.10 / 21:47.50 | close-up, two forward pieces | Topaz / movie |
| 0:30.87 / 0:32.00 | 1.13 + 1.93 | 23:37.57 / 23:08.00 | c26 +2 frames; the 2.00 s crouch clip trimmed, not split | movie / Topaz |
| 0:49.97 / 0:51.20 | 1.23 + 1.23 | 25:29.20 / 25:33.47 | John's raised hand, two forward pieces | Topaz / movie |
| 0:54.40 / 0:55.70 | 1.30 + 1.30 | 25:42.10 / 25:56.37 | Tars walks up (new shot), then Tars reaches toward John | movie |
| 1:29.80 / 1:30.90 | 1.10 + 1.10 | 26:45.70 / 26:49.83 | Tars riding, two forward pieces | Topaz / movie |
| 1:38.30 to 1:43.83 | 1.87, 1.90, 1.77 | 27:02.47, 26:57.40, 35:52.70 | mesa; one sack clip (hatchlings, then John); Tars shows John to the tribe | movie |
| 1:48.93 / 1:50.23 | 1.30 + 1.30 | 36:21.27 / 36:25.60 | wide of John and Tars before the tribe, two forward pieces | movie / Topaz |
| 2:33.83 / 2:35.03 | 1.20 + 0.97 | 40:02.87 / 40:07.30 | leap to the window (restored); crowd below | Topaz / movie |
| 2:49.53 to 2:56.27 | 0.97, 1.70, 1.23, 0.93, 1.90 | 40:29.90, 40:33.90, 40:31.97, 40:30.90, 40:39.73 | Tars stares; film line; John looks up; Tars stares; John's shocked close-up | movie, movie, movie, movie, Topaz |

Files added to `capcut/`:

- `draft_v3_rewind_fix_2026-12-05.json`: what's in CapCut now.
- `draft_v2_live_before_rewind_fix_2026-12-05.json`: revision 1 as CapCut last saved it. Copy it over the 6 draft files to go back to revision 1.
- `plan_v3_rewind_fix_2026-12-05.json`: the clip plan.

`topaz_swaps.json` is updated. The sections below describe revision 1.

## What changed in the project

- **No more compound clip.** The clips that were inside "Compound clip1" now sit directly on the main timeline. Playback is the same. This avoids CapCut playing a stale cached render of the compound.
- **97 clips now come from the Topaz file** (`Mars Made Him A God 1080p_Topaz_iris3.mp4`) at scale 1.0, since the crop and grade are already baked in.
- **57 stay on the movie file:**
  - new or moved footage the old cut didn't have;
  - the 4 dialogue clips, which need the movie's sound;
  - c66, whose Topaz frames carry the old letterbox mistake (now fixed: scale 2.40).

  The movie-file clips are the slightly softer picture. To make the whole video one look, run the new export through Topaz again.
- **Dialogue audio (c43, c121, c144 + c145):**
  - **Cause of the quiet lines:** their volume keyframes, left by an earlier scripted edit, pinned the lines at 0 dB and locked the volume slider. c121 even had a stray keyframe at 39:32.8, the film time used as a clip offset.
  - **Fix:** all keyframes removed. Each line now uses Normalize (−23 LUFS) plus volume 2.37, your c145 setting, which puts every line at about the narration level. The slider works again.
  - c144, the first 0.2 s of the last line, now has Normalize like c145.
  - **c121:** 2 silent frames trimmed from its head (it was exactly 2.00 s). Its Enhance voice processing had never finished in CapCut (no processed file), so it's switched off. Re-apply it in CapCut if you want.
- **Removed:** c70 (0.6 s, John hauled off), c99 (0.6 s, the hurl) and c141 (dust before Tars). Their time went to neighbouring clips.

## Files (in `capcut/`)

| File | What it is |
|---|---|
| `backup_pre_2s_fix_2026-12-05/` | The whole draft folder before any edit (media cache excluded). Copy it back over the draft folder to undo everything. |
| `baseline_draft_content_2026-12-04.json` | The draft the Topaz file was exported from. It maps Topaz times back to film times. Keep it. |
| `draft_2s_fix_movie_only_2026-12-05.json` | The fixed cut using only movie-file clips (before the Topaz swap) |
| `draft_2s_fix_topaz_2026-12-05.json` | What's in CapCut now |
| `plan_2s_fix_2026-12-05.json`, `topaz_swaps.json` | Every clip's timing and source, and which clips use Topaz |

Check any later CapCut edit with:

```
uv run python .agents/skills/video-editor/scripts/capcut_check.py "D:/Capcut/Projects/CapCut Drafts/Mars Made Him A God/draft_content.json" --baseline "niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/john-carter/capcut/baseline_draft_content_2026-12-04.json" --topaz Topaz_iris3
```

## Before publishing

1. Open the project in CapCut and watch it through. Listen to the three film lines (0:52, 2:25, 2:50).
2. Export, then do the Private upload and wait for YouTube Checks (G5.1, required for Disney).
3. Ask Gemini to watch the new export (the cross-check).

## Every changed clip

Timeline order. Unchanged clips aren't listed. "Source" is the film time.

| Timeline | Length (s) | From old clip | Source | Change | Picture from |
|---|---|---|---|---|---|
| 0:02.73 | 1.80 | c4 | 0:20:57.77 | shifted +3.00 s in the same shot | movie |
| 0:17.73 | 1.37 | c15 | 0:21:44.37 | long clip split (a) | Topaz |
| 0:19.10 | 1.37 | c15 | 0:21:43.00 | long clip split (b) | movie |
| 0:20.47 | 1.20 | c16 | 0:21:53.97 | shifted -1.13 s in the same shot | movie |
| 0:27.43 | 1.30 | c22 | 0:22:55.06 | shell window, 0.1 s longer | movie |
| 0:28.73 | 0.90 | c23 | 0:23:02.53 | egg cracks, head of its shot | movie |
| 0:31.93 | 1.00 | c26 | 0:23:08.79 | long clip split (a) | Topaz |
| 0:32.93 | 1.00 | c26 | 0:23:07.79 | long clip split (b) | movie |
| 0:35.43 | 1.10 | c29 | 0:24:06.97 | swap: second rider shot first | Topaz |
| 0:36.53 | 1.10 | c28 | 0:24:03.81 | swap | movie |
| 0:39.33 | 0.67 | c32 | 0:23:56.40 | John in the rocks after landing (was the landing wide) | movie |
| 0:49.97 | 1.23 | c42 | 0:25:29.51 | long clip split (a) | Topaz |
| 0:51.20 | 1.23 | c42 | 0:25:28.27 | long clip split (b) | movie |
| 0:54.40 | 1.30 | c44 | 0:25:56.46 | long clip split (a) | movie |
| 0:55.70 | 1.30 | c44 | 0:25:55.16 | long clip split (b) | Topaz |
| 1:03.57 | 0.97 | c50 | 0:18:21.20 | shifted -0.30 s in the same shot | movie |
| 1:11.43 | 1.87 | c57 | 0:19:44.40 | medallion glowing, 0.3 s longer | movie |
| 1:13.30 | 1.00 | c58 | 0:23:12.40 | medallion lying in the moss | Topaz |
| 1:14.30 | 1.10 | c59 | 0:23:16.43 | hooked on a rifle barrel | movie |
| 1:15.40 | 1.40 | c60 | 0:23:20.56 | green hand takes it | movie |
| 1:16.80 | 1.40 | c61 | 0:26:12.55 | Tars: jump, 0.1 s longer | movie |
| 1:18.20 | 1.30 | c62 | 0:26:11.00 | John hesitating, earlier moment | movie |
| 1:19.50 | 1.40 | c64 | 0:26:19.57 | John high in the sky | Topaz |
| 1:20.90 | 0.73 | c63 | 0:26:24.05 | John lands on the rocks (close) | movie |
| 1:22.93 | 0.80 | c68 | 0:26:28.94 | swap: grabs rifle first | movie |
| 1:23.73 | 0.80 | c67 | 0:26:26.80 | swap | Topaz |
| 1:25.50 | 1.63 | c71 | 0:26:39.47 | c70 cut; dumped in the sack starts earlier | movie |
| 1:29.80 | 1.10 | c74 | 0:26:45.70 | long clip split (a) | Topaz |
| 1:30.90 | 1.10 | c74 | 0:26:44.60 | long clip split (b) | movie |
| 1:39.90 | 1.57 | c81 | 0:26:58.98 | John in the sack (later part of the shot) | movie |
| 1:41.47 | 1.10 | c82 | 0:26:57.85 | same shot, earlier part | movie |
| 1:43.83 | 0.70 | c85 | 0:35:21.90 | swap: in his grip first | movie |
| 1:44.53 | 0.50 | c84 | 0:35:20.37 | swap | Topaz |
| 1:45.03 | 0.97 | c86 | 0:35:24.00 | blade, later in the shot | movie |
| 1:48.93 | 1.30 | c90 | 0:36:24.62 | long clip split (a) | Topaz |
| 1:50.23 | 1.30 | c90 | 0:36:23.32 | long clip split (b) | movie |
| 1:52.93 | 1.20 | c92 | 0:36:38.50 | shifted -0.47 s in the same shot | movie |
| 1:54.13 | 1.30 | c93 | 0:36:42.75 | shifted +0.85 s in the same shot | movie |
| 1:55.43 | 1.10 | c94 | 0:36:47.08 | shifted +2.68 s in the same shot | movie |
| 1:57.97 | 0.77 | c96 | 0:37:00.60 | Tharks stare him down (over the shoulder) | movie |
| 1:58.73 | 0.70 | c97 | 0:37:07.06 | Tars strides at John | Topaz |
| 1:59.43 | 1.10 | c98 | 0:37:10.78 | Tars has him (later in the shot) | movie |
| 2:00.53 | 0.60 | c96 | 0:36:57.60 | rows of Tharks staring (hurl shot cut) | movie |
| 2:01.13 | 1.50 | c100 | 0:37:13.33 | John hits the dirt | movie |
| 2:03.63 | 1.00 | c102 | 0:38:04.52 | shifted +0.32 s in the same shot | movie |
| 2:20.37 | 0.60 | c118 | 0:39:26.04 | leap (tail of the shot) | movie |
| 2:20.97 | 1.17 | c117 | 0:39:22.40 | torchlit rampart | movie |
| 2:22.13 | 1.90 | c119 | 0:39:27.10 | lands, beast already there | movie |
| 2:24.03 | 1.40 | c120 | 0:39:40.84 | deadpan beast (front-face shot from later) | movie |
| 2:25.43 | 1.93 | c121 | 0:39:31.47 | DIALOGUE: 2 silent frames trimmed from the head | movie |
| 2:29.17 | 0.83 | c125 | 0:39:49.63 | swap: beast streaks first | Topaz |
| 2:30.00 | 1.73 | c124 | 0:39:47.77 | swap: John launches | Topaz |
| 2:33.03 | 0.80 | c127 | 0:40:08.95 | John's face, other close-up | movie |
| 2:33.83 | 1.20 | c128 | 0:40:02.21 | shifted -0.66 s in the same shot | movie |
| 2:35.03 | 0.97 | c129 | 0:40:06.44 | shifted +0.07 s in the same shot | movie |
| 2:37.13 | 0.90 | c132 | 0:40:15.30 | swap: beast barks first | Topaz |
| 2:38.03 | 0.93 | c131 | 0:40:13.37 | swap | movie |
| 2:39.47 | 0.90 | c134 | 0:40:17.40 | stick beating | Topaz |
| 2:40.37 | 1.10 | c135 | 0:40:10.00 | Tharks with torches | movie |
| 2:41.47 | 1.13 | c135 | 0:40:20.34 | crowd beating the beast | movie |
| 2:42.60 | 1.00 | c137 | 0:40:19.30 | John reacts | movie |
| 2:43.60 | 0.80 | c139 | 0:40:23.55 | John flies over the crowd | movie |
| 2:44.40 | 0.80 | c136 | 0:40:21.49 | John leaps down (background) | movie |
| 2:45.20 | 0.80 | c140 | 0:40:25.32 | the punch | Topaz |
| 2:46.00 | 0.80 | c138 | 0:40:22.70 | John shouting | Topaz |
| 2:46.80 | 1.90 | c140 | 0:40:26.53 | the warrior flies backward | movie |
| 2:48.70 | 0.83 | c146 | 0:40:36.40 | stunned crowd | movie |
| 2:49.53 | 0.77 | c142 | 0:40:29.90 | Tars stares | movie |
| 2:50.30 | 0.20 | c144 | 0:40:33.70 | DIALOGUE | movie |
| 2:50.50 | 1.70 | c145 | 0:40:33.90 | DIALOGUE | movie |
| 2:52.20 | 0.90 | c143 | 0:40:31.95 | John, medium | movie |
| 2:53.10 | 1.57 | c147 | 0:40:40.27 | John close-up (later part) | movie |
| 2:54.67 | 1.60 | c147 | 0:40:38.40 | John close-up (earlier part) | movie |
