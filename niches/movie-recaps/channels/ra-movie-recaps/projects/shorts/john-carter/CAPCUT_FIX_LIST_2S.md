# CapCut fix list: 2-second rule (2026-12-05)

**Draft:** `D:/Capcut/Projects/CapCut Drafts/Mars Made Him A God/` (147 clips, 176.27 s). **Sources:** Gemini's visual check (`niches/movie-recaps/research/2026-12-05-john-carter-visual-copyright/findings.md`), with every number re-measured by Claude against the draft.

**Status: DONE (2026-12-05).** Claude applied these fixes in the draft. See [CAPCUT_EDIT_LOG_2026-12-05.md](CAPCUT_EDIT_LOG_2026-12-05.md) for what was actually done. The list below is the original diagnosis. **Was: FAIL.** 10 clips are 2.0 s or longer, and 47 forward jumps skip less than 3.0 s. Fix all of them before the Private upload. Clip `cN` = the Nth clip on the movie track inside the compound clip, counted from 1.

## The rules

- Every clip must be **under 2.0 s** (at 30 fps, 59 frames at most; aim for 1.9 s or less).
- When the next clip comes **later** in the film, at least **3.0 s** of film must be skipped between them. When the next clip comes **earlier** in the film, no skip is needed.

## Three ways to fix a spot

1. **Trim:** cut a long clip down to 1.9 s or less. Fill the freed time with a short cutaway from a *different* moment, not more of the same shot.
2. **Swap:** reverse two neighbours so the second one comes earlier in the film. A backward jump needs no skip. Check the new pair after it too.
3. **Cutaway:** put a shot from a different moment between the two clips (a reaction, a wide shot, an earlier beat). It must not step forward less than 3 s into the clip after it.

Footage: make every fix with clips from the movie file first. Kept scenes are swapped to the Topaz export at the end (see the last section).

## Fixes, worst first

| # | Where | Clips | Problem | Fix |
|---|---|---|---|---|
| 1 | **2:39.5–2:56.3, arena finale** | c134–c147 | One unbroken forward chain of 14 clips through about 28 s of film (40:13–40:41). It holds the two longest clips (**c147 3.17 s**, **c140 2.30 s**), c141 + c142 (one Tars shot split by 3 frames, 2.03 s), a 1-frame overlap (c143 → c144), a 0.000 s cut into **c145** (a trailer shot), and six skips under 1.1 s. This is the most continuous-looking part of the Short. | Rebuild it. Trim c147 and c140 to 1.9 s or less. Merge c141 + c142 into a single clip of 1.9 s or less. Delete c144 (a 0.20 s sliver). Consider dropping c145 (trailer shot). Then reorder the rest so each cut either goes back in the film or jumps 3 s or more forward. Fill the freed time with Tars or crowd reactions from earlier arena moments. |
| 2 | **2:20.4–2:27.4, pit fight** | c117–c121 | c119 is 2.10 s and c121 is 2.00 s. Skips are 1.87, 1.03, **0.03**, 1.00 s, so it plays as one fight beat. | Trim c119 and c121 to 1.9 s or less. Move c120 (ape snout) before c119: c118 → c120 then skips 3.17 s and c120 → c119 goes backward. c119 → c121 still needs a cutaway between them (or trim c119's end down to 1.2 s). c117 → c118 needs a cutaway too. |
| 3 | 0:17.7 | c15 | 2.73 s close-up of Carter | Trim to 1.9 s or less, and add a 0.8 s cutaway. Both neighbours are already safe. |
| 4 | 0:52.4–0:57.0 | c43 → c44 | c44 (Tars) is 2.60 s, c43 is 1.97 s (1 frame under), and the skip is 1.07 s. | Trim c44 to 1.9 s or less, and c43 to 1.8 s. Swap them, or put a cutaway between them. |
| 5 | 1:43.8–2:04.6, Thark camp | c84–c102 | c90 is 2.60 s. W-c (c92–c100) is three tight sub-chains with skips down to 0.60 s. c84 → c85 → c86 (0.90, 0.83 s) and c101 → c102 (2.70 s) also fail. | Trim c90 to 1.9 s or less. In each sub-chain (c92–c94, c95–c96, c97–c100), swap one pair or add one cutaway per short skip. The strike-to-the-dirt beat (c96–c100) is the most continuous. |
| 6 | 0:50.0 / 1:29.8 / 0:31.9 | c42 / c74 / c26 | 2.47 s / 2.20 s / 2.00 s | Trim each to 1.9 s or less. Neighbours are safe (backward jumps or big skips). |
| 7 | 0:02.2, opening hook | c3 → c4 | Boot step → fall with **1 frame** skipped, so it reads as one 2.37 s shot. | Replace c3 with a step or landing from a different moment, or start on c4 and put a reaction before it. A swap can't work (the step must come first). |
| 8 | 1:16.9–1:21.6, the leap | c61–c64 | Skips 2.43, 0.97, **0.17** s: one continuous jump | Put a reaction cutaway between c62 and c63. Replace c64 with a sky shot from a different jump. Dropping one clip alone isn't enough: c62 → c64 would still skip only 1.87 s. |
| 9 | 1:24.5–1:27.1, the grab | c69–c71 | Skips 0.23, 1.80 s | Delete c70 (the 0.63 s scream) or replace it with a reaction from another moment. Then start c71 0.4 s later in the film (c69 → c71 becomes 3.07 s). A swap doesn't work here. |
| 10 | 2:28.1–2:36.0, pit escape | c123–c129 | Skips 2.93, **0.13**, 1.57, 1.10, 2.30 s | c124 → c125: delete the 0.83 s blur (c125) or replace it. c123 → c124 needs 0.07 s more skip: shift c124's start 3 frames later. Swap c127 and c128. |
| 11 | All other pairs | see appendix | Skips of 1.0–2.8 s | Usually the cheapest fix is to slide the second clip's source start later until the skip reaches 3.0 s, if the content still fits the line. Otherwise swap or add a cutaway. |
| 12 | 1:22.4 (not copyright) | c66 | Left at scale 1.00, so it shows as a letterboxed strip | Set its scale to 2.40, like its neighbours. |

**Passed (no fix needed):** no logos or credits (H6). The export matches the draft, with no CapCut-only overlays. Trailer overlap: 5 shots (c8, c46, c55, c65, c145), 6.94 s total, none next to each other, so G2.6 passes. It's still best to drop c145 if you rebuild the finale.

## Checking your fixes, then swapping in Topaz

The Topaz file (`Mars Made Him A God 1080p_Topaz_iris3.mp4`, 2160x2160, 5288 frames) is the old draft frame for frame. The old draft is saved as [capcut/baseline_draft_content_2026-12-04.json](capcut/baseline_draft_content_2026-12-04.json): it's the map from Topaz time back to film time, so don't delete it.

1. **Fix everything on the movie-file clips** in the draft (the list above). Give any new or changed clip the same crop (scale 2.40) and colour adjustments as its neighbours. In CapCut, copy and paste attributes from an existing clip.
2. **Run the check until it says PASS.** The same command also prints the **swap list**: for every clip whose frames are still in the old cut (including trimmed ones), the exact Topaz in/out time to use. Clips marked "new footage" stay on the movie file.

   ```
   uv run python .agents/skills/video-editor/scripts/capcut_check.py "D:/Capcut/Projects/CapCut Drafts/Mars Made Him A God/draft_content.json" --baseline "niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/john-carter/capcut/baseline_draft_content_2026-12-04.json" --topaz Topaz_iris3
   ```

3. **Swap in Topaz** using the swap list. Topaz clips already have the crop and grade baked in, so add no scale or colour adjustments (fit 2160 to the 1080 canvas).
4. **Run the same command again.** It maps the Topaz clips back to film times and re-checks everything, so a Topaz clip sitting next to a new movie clip is still checked properly.

Then: Private upload, and wait for YouTube Checks (G5.1, required for Disney).

## Appendix: every forward skip under 3.0 s (draft as of 2026-12-04 10:49)

| Pair | Timeline (cut) | First clip, film time | Second clip, film time | Skip (s) |
|---|---|---|---|---|
| c3 → c4 | 0:02.73 | 0:20:54.20–0:20:54.73 | 0:20:54.77–0:20:56.57 | 0.03 |
| c16 → c17 | 0:21.67 | 0:21:55.10–0:21:56.30 | 0:21:58.20–0:21:59.40 | 1.90 |
| c23 → c24 | 0:29.63 | 0:23:02.70–0:23:03.70 | 0:23:06.47–0:23:07.70 | 2.77 |
| c28 → c29 | 0:36.53 | 0:24:03.77–0:24:04.87 | 0:24:06.97–0:24:08.07 | 2.10 |
| c31 → c32 | 0:39.33 | 0:23:52.17–0:23:53.20 | 0:23:55.37–0:23:56.03 | 2.17 |
| c43 → c44 | 0:54.40 | 0:25:51.47–0:25:53.43 | 0:25:54.50–0:25:57.10 | 1.07 |
| c50 → c51 | 1:04.53 | 0:18:21.50–0:18:22.47 | 0:18:25.20–0:18:25.93 | 2.73 |
| c58 → c59 | 1:14.20 | 0:23:12.40–0:23:13.60 | 0:23:15.77–0:23:16.97 | 2.17 |
| c59 → c60 | 1:15.40 | 0:23:15.77–0:23:16.97 | 0:23:19.60–0:23:21.10 | 2.63 |
| c61 → c62 | 1:18.20 | 0:26:12.67–0:26:13.97 | 0:26:16.40–0:26:17.70 | 2.43 |
| c62 → c63 | 1:19.50 | 0:26:16.40–0:26:17.70 | 0:26:18.67–0:26:19.40 | 0.97 |
| c63 → c64 | 1:20.23 | 0:26:18.67–0:26:19.40 | 0:26:19.57–0:26:20.97 | 0.17 |
| c67 → c68 | 1:23.73 | 0:26:26.80–0:26:27.60 | 0:26:28.97–0:26:29.77 | 1.37 |
| c69 → c70 | 1:25.50 | 0:26:35.47–0:26:36.43 | 0:26:36.67–0:26:37.30 | 0.23 |
| c70 → c71 | 1:26.13 | 0:26:36.67–0:26:37.30 | 0:26:39.10–0:26:40.10 | 1.80 |
| c81 → c82 | 1:41.47 | 0:26:56.70–0:26:58.27 | 0:26:59.40–0:27:00.50 | 1.13 |
| c84 → c85 | 1:44.53 | 0:35:20.37–0:35:21.07 | 0:35:21.97–0:35:22.47 | 0.90 |
| c85 → c86 | 1:45.03 | 0:35:21.97–0:35:22.47 | 0:35:23.30–0:35:24.27 | 0.83 |
| c92 → c93 | 1:54.13 | 0:36:38.97–0:36:40.17 | 0:36:41.90–0:36:43.20 | 1.73 |
| c93 → c94 | 1:55.43 | 0:36:41.90–0:36:43.20 | 0:36:44.40–0:36:45.50 | 1.20 |
| c95 → c96 | 1:57.97 | 0:36:55.33–0:36:56.77 | 0:36:57.40–0:36:58.17 | 0.63 |
| c97 → c98 | 1:59.43 | 0:37:07.07–0:37:07.77 | 0:37:09.47–0:37:10.57 | 1.70 |
| c98 → c99 | 2:00.53 | 0:37:09.47–0:37:10.57 | 0:37:12.67–0:37:13.27 | 2.10 |
| c99 → c100 | 2:01.13 | 0:37:12.67–0:37:13.27 | 0:37:13.87–0:37:15.37 | 0.60 |
| c101 → c102 | 2:03.63 | 0:38:00.50–0:38:01.50 | 0:38:04.20–0:38:05.20 | 2.70 |
| c117 → c118 | 2:20.97 | 0:39:22.47–0:39:23.07 | 0:39:24.93–0:39:26.10 | 1.87 |
| c118 → c119 | 2:22.13 | 0:39:24.93–0:39:26.10 | 0:39:27.13–0:39:29.23 | 1.03 |
| c119 → c120 | 2:24.23 | 0:39:27.13–0:39:29.23 | 0:39:29.27–0:39:30.40 | 0.03 |
| c120 → c121 | 2:25.37 | 0:39:29.27–0:39:30.40 | 0:39:31.40–0:39:33.40 | 1.00 |
| c123 → c124 | 2:29.17 | 0:39:43.80–0:39:44.83 | 0:39:47.77–0:39:49.50 | 2.93 |
| c124 → c125 | 2:30.90 | 0:39:47.77–0:39:49.50 | 0:39:49.63–0:39:50.47 | 0.13 |
| c126 → c127 | 2:33.03 | 0:39:58.10–0:39:59.40 | 0:40:00.97–0:40:01.77 | 1.57 |
| c127 → c128 | 2:33.83 | 0:40:00.97–0:40:01.77 | 0:40:02.87–0:40:04.07 | 1.10 |
| c128 → c129 | 2:35.03 | 0:40:02.87–0:40:04.07 | 0:40:06.37–0:40:07.33 | 2.30 |
| c131 → c132 | 2:38.03 | 0:40:13.37–0:40:14.27 | 0:40:15.30–0:40:16.23 | 1.03 |
| c134 → c135 | 2:40.37 | 0:40:17.40–0:40:18.30 | 0:40:20.40–0:40:21.50 | 2.10 |
| c135 → c136 | 2:41.47 | 0:40:20.40–0:40:21.50 | 0:40:21.57–0:40:22.70 | 0.07 |
| c137 → c138 | 2:43.60 | 0:40:19.33–0:40:20.33 | 0:40:22.70–0:40:23.50 | 2.37 |
| c138 → c139 | 2:44.40 | 0:40:22.70–0:40:23.50 | 0:40:23.53–0:40:24.33 | 0.03 |
| c139 → c140 | 2:45.20 | 0:40:23.53–0:40:24.33 | 0:40:25.30–0:40:27.60 | 0.97 |
| c140 → c141 | 2:47.50 | 0:40:25.30–0:40:27.60 | 0:40:28.67–0:40:29.87 | 1.07 |
| c141 → c142 | 2:48.70 | 0:40:28.67–0:40:29.87 | 0:40:29.97–0:40:30.80 | 0.10 |
| c142 → c143 | 2:49.53 | 0:40:29.97–0:40:30.80 | 0:40:32.97–0:40:33.73 | 2.17 |
| c143 → c144 | 2:50.30 | 0:40:32.97–0:40:33.73 | 0:40:33.70–0:40:33.90 | -0.03 |
| c144 → c145 | 2:50.50 | 0:40:33.70–0:40:33.90 | 0:40:33.90–0:40:35.60 | 0.00 |
| c145 → c146 | 2:52.20 | 0:40:33.90–0:40:35.60 | 0:40:36.70–0:40:37.60 | 1.10 |
| c146 → c147 | 2:53.10 | 0:40:36.70–0:40:37.60 | 0:40:38.47–0:40:41.63 | 0.87 |
