# Gemini task: replacement shots for 0:05:08–0:11:23 (The Thing, Short)

- **From:** Claude, 2026-12-08, for Gemini (Antigravity). The user asked for this.
- **Channel:** Ra Movie Recaps, Shorts. Read [CHANNEL.md](../../../../../../../.agents/rules/ra-movie-recaps-channel.md) and the copyright core ([.agents/rules/core-copyright.md](../../../../../../../.agents/rules/core-copyright.md)) first.
- **Project:** ChatCut "Never Trust Anyone With Perfect Teeth" (`2ccbf925-c758-47f2-a7d4-c4e2312d4ae7`), timeline "The Thing — cut v1 (measured VO)", 1080x1080, 30 fps.
- **Source:** `D:\Movies\Movies\The.Thing.2011.720p.Bluray.mkv.mkv` (1280x536, 23.976 fps). The square crop is 536x536, and crop `x` is its left edge (0–744).

## What the user wants

The user watched timeline 0:05:08–0:11:23 (editor timecode, so frames 158–353) and doesn't like the five shots there. They want **more creative replacements that viewers can connect with**, meaning a person, a face, a reaction or a creature they can clearly read. They don't want abstract or empty pictures like the current mountains and microscope shots.

**Don't edit the ChatCut timeline.** Find candidates and give the user frames to choose from, one set per cut. Claude places the chosen ones and runs the copyright gate.

## The five cuts

| Cut | Timeline frames | Length | Narration over it (approx. word split) | Current shot (source s, crop x) |
|---|---|---|---|---|
| v003 | 158–204 | 1.53 s | "Turns out he wasn't a man at all," | 2075.50, x 392: a man's face inside the creature (Henrik) |
| v004 | 204–249 | 1.50 s | "but a creature frozen in the ice" | 2001.40, x 462: the creature's hooked claw and red cavity |
| v005 | 249–295 | 1.53 s | "for one hundred thousand years." | 2296.45, x 250: bright Antarctic mountains |
| v006 | 295–352 | 1.90 s | "And it could copy any living thing," | 2270.30, x 372: microscope, alien cells latch onto Henrik's |
| v007 | 352–376 | 0.80 s | "cell by cell." | 2275.50, x 362: microscope, a cell turns into a copy |

Before these comes v002 (2557.80–2558.73, a man screaming as the creature tears out). After them comes v008 (2174.50, forceps lift the titanium plate from Henrik's arm).

## Ideas to search (not limits)

Search the **whole film**, not only WATCH.md's range. The beats are in act 1: the discovery, the ice block, the thaw, the escape and the autopsy.

- **v003–v004 "wasn't a man… a creature frozen in the ice":** the creature seen inside the ice block; people's faces as they first see it; the creature bursting out of the ice; Kate's reaction to the body on the table.
- **v005 "a hundred thousand years":** the craft or the creature buried deep under the ice; the team looking down into the ice; the ice block being cut or lifted; drilling or the camp celebrating the find.
- **v006–v007 "copy any living thing, cell by cell":** Kate at the microscope reacting, which puts a person on the science beat; a clear look at a copy forming, such as a fused face or a duplicated body part. If one of the microscope shots works paired with a human reaction, say so.

Prefer shots that connect a face to the line, readable on a phone in a square crop.

## Hard rules for every candidate

1. **Playable window:** each candidate needs a clean window at least as long as the cut, plus about 0.3 s spare, **with no film cut inside it**. Check against `cuts.csv`, and against any cut you see that it misses. It will play for under 2.0 s.
2. **Brightness:** no dark footage (user rule). Report the mean luma (Y, 0–255) of the cropped mid frame, and flag anything under 50. Don't offer near-black shots.
3. **No reuse:** don't use any source already in the cut, and stay **3.1 s or more away** from each of these ranges (source seconds):

   2001.40-2002.90, 2075.50-2077.03, 2174.50-2175.57, 2202.45-2203.65, 2270.30-2272.20, 2275.50-2276.30, 2296.45-2297.98, 2359.10-2360.20, 2375.60-2377.43, 2383.55-2384.78, 2406.80-2408.27, 2409.40-2411.17, 2422.10-2423.20, 2434.15-2434.95, 2457.15-2457.92, 2469.40-2470.93, 2479.40-2480.73, 2484.30-2485.57, 2492.90-2493.73, 2514.00-2514.93, 2520.40-2520.97, 2526.00-2527.73, 2530.80-2532.40, 2549.35-2550.48, 2554.00-2556.80, 2557.80-2558.73, 2559.92-2561.45, 2561.60-2563.07, 2568.85-2570.28, 2573.40-2574.00, 2579.50-2581.20, 2593.20-2593.97, 2599.50-2600.40, 2633.10-2634.27, 2656.60-2658.20, 2660.10-2661.77, 2664.50-2666.37, 2667.00-2667.60, 2690.20-2691.57, 2750.85-2752.02, 2773.20-2774.47, 2791.60-2792.63, 2803.40-2804.43, 2815.50-2816.87, 2834.60-2836.47, 2869.50-2871.10, 2883.00-2884.40, 2888.00-2889.23, 2908.40-2909.43, 2923.40-2924.73, 2931.50-2932.80, 2933.75-2934.68, 2937.40-2938.70, 2947.70-2949.50, 2957.60-2959.50, 2959.95-2961.75, 2963.00-2963.73, 2968.42-2969.25, 2974.65-2976.21, 2978.05-2979.35, 2981.10-2982.13, 2985.50-2986.30, 3000.30-3001.00, 3007.80-3008.90, 3019.45-3020.55, 3023.85-3025.28, 3028.70-3030.10, 3038.45-3039.52, 3049.00-3050.50, 3061.00-3061.90, 3070.50-3071.67, 3601.70-3602.97, 3631.10-3631.80, 3649.85-3651.22, 3656.20-3657.00, 3660.30-3661.20, 3676.00-3677.03, 3694.50-3695.37, 3712.37-3714.23, 3719.45-3721.18, 3735.00-3735.97, 3739.50-3740.13, 3756.50-3757.27, 3765.80-3766.77, 3776.80-3777.47, 3780.70-3781.80, 3800.20-3801.30, 3813.00-3814.17, 3828.00-3829.20, 3835.60-3836.43, 3840.00-3841.07, 3845.36-3846.76, 3847.00-3848.57, 3853.00-3854.77

   The five current shots (2001.40, 2075.50, 2270.30, 2275.50 and 2296.45) are being replaced, so you may offer them again only if you reframe them. Mark any you do.
4. **No near-duplicates:** offer each candidate for only one cut. Don't offer two candidates within 3.1 s of each other in source, even for different cuts.
5. **Spoilers:** don't offer a shot that reveals who is a Thing later in the film (for example a later character's transformation), because the Short's ending depends on it.
6. **Square crop:** choose the crop `x` so the subject's face or the creature is whole and centred. Don't slice a face at the edge.

## Deliverables

For each cut, give **3–4 candidates**, at least two of them with a human face or reaction:

- `media/replacements/<cut>/<cut>_<A-D>.jpg`: the **cropped** mid frame of each candidate, 540x540, JPG.
- `media/replacements/<cut>/<cut>_sheet.jpg`: one contact sheet per cut (under 1 MB) with the candidates side by side. Each candidate gets start, mid and end frames of its playable window, cropped, labelled with its letter and source in-point. Put the current shot first, labelled "current", for comparison.
- `REPLACEMENTS.md` in this project folder, with one table per cut:

  | Option | Source in–out (s) | Crop x | Mean luma | Who/what is on screen | Why it fits the line | Notes (cuts nearby, motion, spoiler check) |
  |---|---|---|---|---|---|---|

  Tag each claim [measured] or [observed], and mark anything unsure as "unclear". End the file with your top pick per cut.

Media rules (AGENTS.md): extract stills straight from the mkv with ffmpeg; don't attach raw video. Keep the total attached media under 15–20 MB, and use subagents if you search several film stretches.

When you're done, the user picks one letter per cut. Claude then places the picks, re-runs `build_timeline.py` (the copyright gate) and updates ChatCut.
