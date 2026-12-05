# CapCut edit log: 2-second rule fix (2026-12-05)

Claude edited the CapCut draft `D:/Capcut/Projects/CapCut Drafts/Mars Made Him A God/` directly, with CapCut closed. **Result: PASS.** 154 clips, none 2.0 s or longer, no forward skip under 3.0 s, no reused footage. Runtime is unchanged (176.27 s), and every cut still sits under its narration line. The narration and music tracks were not touched.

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
