# Edit plan: The Thing (2011), Short

**Status: cut list v1.3 (2026-12-08): placed in ChatCut, exported by the user from CapCut and finished in After Effects.** `timeline.json` isn't written. Gates 2 and 3 are logged here at step 6 of CHANNEL.md "New Short".

## v1.3: new shots for the opening, and the grade (Claude, 2026-12-08)

- **Replacements for 0:05:08–0:11:23:**
  - The user disliked v003–v007 and asked for shots viewers can connect with.
  - Gemini offered 3–4 candidates per cut ([REPLACEMENTS.md](REPLACEMENTS.md), sheets in `media/replacements/`).
  - Placed, after `build_timeline.py` gave 0 fails:
    - v003 A, 2132.48 (x 310): Henrik's copied face in the sac;
    - v004 A, 1163.68 (x 372): the creature in the ice block;
    - v005 B, 1151.58 (x 372): a crewman and Kate peer into the ice;
    - v006 A, 2237.92 (x 470): Kate at the microscope;
    - v007 A, 2259.95 (x 372): microscope POV of the cells.
  - v004 A reads murky on a phone. v004 D (1079.34, x 372, bright ice block with the crew) is the swap if it's redone.
- **Grade (After Effects, user-applied):** three adjustment layers over the CapCut export.
  - **Grade:** Apply Color LUT `media/grade/RA_TheThing_EditGrade_v2.cube`. Measured on 33 frames: mean luma 57 → 90, p5 18 → 31, saturation 0.15 → 0.22, no clipping. v2 adds deeper darks for hair.
  - **Detail:** Sapphire S_Sharpen.
    - Quality Best, Sharpen Amp 1.2, Edge Threshold 0.15.
    - Scale Tiny Details 3.5, Small 2, Medium 1.2, Large 2.
    - Sharpen Chroma 0.
  - **Grain:** Sapphire S_Grain.
    - Color Amplitude 0, Bw Amplitude 0.04, Bw Frequency 100, Bw Octaves 2.
  - The playbook's competitors use no grain, so the grain is the user's choice.
  - Before/after frames are in `media/grade/`.
- **Export:** 2K (1440x1440), 40 Mbps. Upscaling with Topaz was dropped: no suitable machine, and the source is only a 536 px crop.
- **Not covered by the gate:** `build_timeline.py` checked the ChatCut cut. Any cut moved in CapCut afterwards isn't covered, so YouTube Checks on the Private upload is the final gate.

## v1.2: Gemini's cut-review fixes (Claude, 2026-12-08)

- **Scope:** findings #2–#9 of [CUT_REVIEW.md](CUT_REVIEW.md), split across four parallel agents by stretch of the film.
  - Each agent spot-checked source frames for its stretch only.
  - Finding #1 was the music. The user chose Desert Signal Loop over Gemini's Subzero splice (see below).
- **Result:**
  - `build_timeline.py` gives 99 shots (was 100), 0 fails, and the 1 approved hold (v000).
  - Runtime is still 116.65 s and the median shot 1.13 s.
  - The new V1 replaced the old one in ChatCut in one edit, and the timeline is still 3500 frames.
  - Claude spot-checked 10 viewer frames on changed shots, and each showed the planned subject.

| Finding | What changed |
|---|---|
| #2 clip1: sky flash, Griggs cut off | Crop 400 centres Griggs. The film's own cut at 2527.316 now gets its own crop (x 200), so the 0.40 s tail shows the helicopter coming down, not empty sky. This was Gemini's second option; the first was cutting early to Kate. |
| #3 v081: wrong shot | n30 "she" now starts at 3676.00, past the 3675.922 cut: Peder's lit open mouth (x 650). |
| #4 shelf run: rewind, black shot, glitch | n23 re-sourced in story order: 2963.00 (x 250), "shelf" 2968.42 (x 700), "ran" 2974.647 (x 480). n24 "his" is 2975.48 (x 660), Karl in the doorway. The rewind and the 0.40 s blur are gone. |
| #5 v099: Colin cut in half | Crop 295. All four suspects are in frame; the back of Sander's head touches the left edge. |
| #6 Juliette reveal: black clip2, backwards build | clip2 crop 680 (Kate's lit profile), then 2947.70 (x 480). The creature hero shot sits 1.60 s into n21 (2959.95, x 352), and "open" cuts to Kate frozen (2957.60, x 220). The old "cracking" side profile is dropped (Gemini's option 2). |
| #7 crops | v010 x 440, Kate waving x 100, Carter in the cockpit x 200. Juliette and Karl are now one shot at 2750.85 (x 160). |
| #8 clip4 flash, short Adam walk | Kate now starts 10 frames before the film line (3712.367, x 300) and holds to 0.45 s into it. Adam starts at 3713.133, after the 3713.126 cut. n32 "him" now starts at 3756.50 (x 280), as Adam crosses the room. |
| #9 flashes and weak shots | The 0.43 s Edvard flash is dropped. The Juliette jump cut is merged into one shot (n16 "a", 2869.50, x 532). The empty sinks are gone: n17 now runs Colin at the radio (2599.50), Colin packing (2888.00, x 60), then the shower room (2660.10, x 450). The dark corpse flash is dropped, so n27 opens on Kate (3601.70, x 492). Kate (n33 "fillings", 3776.80, x 550) now splits the two Sander close-ups before "porcelain" (3780.70, x 250). "tore" now plays the screaming shot (2557.80) instead of the stare. |

- **Builder changes:**
  - `EXTRA_CUTS` corrected from 2962.7 to 2962.96, where the film actually cuts.
  - The dark window 2964.0–2970.6 is split into 2964.0–2968.4 and 2969.3–2970.6, which frees the usable shelf frames.
  - Don't add 2975.472 to `EXTRA_CUTS`: the contiguous hallway split (v058–v059) would then fail.
- **Not taken:**
  - lengthening v001 (#9);
  - cutting clip1 early to Kate (#2);
  - giving the Adam walk a full 1.0 s by trimming the shot before it (#8). It runs 0.77 s.
- **Still open for the polish pass:**
  - clip2 is still dim, so lift its shadows (Gemini's #6 note).
  - Colin packing (2888.00) sits inside 2885–2896, which the frame checks called too dark. Gemini rated 2889.4–2891.0 usable, so have Gemini confirm on the re-check.
  - Gemini should confirm that the shower-room shot reads under "come out of the showers with a rag".
- **Thin slack:**
  - Nine shots have 0.12 s of slack or less; v025 (the clip1 helicopter tail) has 0.02 s and v000 has 0.03 s.
  - If the CapCut polish moves any cut, re-run the builder.

## v1.1 on the measured VO (Claude, 2026-12-08)

- **VO:** 242.76 wpm, runtime 116.65 s. `build_timeline.py` now gives 100 shots, 0 fails, and 1 approved hold (v000).
- **Clip 1:** now 2526.00–2527.75 (Gemini, VO_NOTES.md), so "No, no, everything's fine." is whole. The next shot moved to 2530.80 to keep the 3.0 s skip.
- **n11:** the roll shot ran 2.03 s, so it was split. "over" now gets the helicopter careening nose-down past the station roof (2573.40, x 372).
- **n21:** the background claw shot starts at 2947.00, so the claw burst at 2947.4 stays in. "cracking" now gets the side profile of Juliette's sternum splitting (2954.40, x 360). The frontal hero shot starts on "Juliette's".
- **ChatCut** project "Never Trust Anyone With Perfect Teeth", timeline at 1080x1080 and 30 fps:
  - **V1:** picture only.
  - **A1:** the VO and the 4 film-line wavs; this track is the ducking anchor.
  - **A2:** music (see below). It ducks 6.5 dB under A1.
- **Film audio:** the film lines on A1 also duck the music. Gemini advises keeping it that way for clip1 and clip4 (CUT_REVIEW.md).

### Music: Desert Signal Loop (user decision, 2026-12-08)

- **The track:** the user picked "Desert Signal Loop" (`media/bgm/Desert Signal Loop.mp3`, 167.5 s). Gemini had recommended a spliced Subzero Paranoia. Subzero was removed from the ChatCut project; the original file is still in `Music\ra`.
- **Placement:** it starts at the user's chosen in-point, source 10.7 s at timeline 0. It's trimmed to end with the video (frame 3500, source 127.37 s) with a 3-frame anti-click fade, at 0 dB with 6.5 dB ducking. The user's own +9.8 dB on every A1 clip is kept.
- **Track structure (measured RMS envelope, source seconds → timeline):**
  - drop 1 at 22.0 → 11.3 s (n03);
  - driving section with short dips;
  - full section from 67 → 56.3 s, which runs through Juliette (66 s) and the kitchen;
  - breakdown from 112.0 → 101.3 s, on "Kate sent him to the wall." (101.24 s);
  - the video ends at 116.67 s inside the breakdown, so the music cuts quietly on the last line (playbook: no outro, no fade).
- **Measured mix (ChatCut export engine):**
  - −8.1 LUFS, inside the brand's −8 to −9;
  - voice −10.5 dBFS RMS;
  - music −23 to −25 dBFS under narration (12.5–15 dB under) and −33.5 in the breakdown;
  - **peak 0.0 dBFS:** the +9.8 dB VO gain pushes peaks to the ceiling. It needs a −1 dBTP limiter before export (brand rule).

## How the cut list works

- **The edit is the `SHOTS` table in [build_timeline.py](build_timeline.py).** Each shot is pinned to a word of its narration line, or to an offset into a film line, and runs until the next shot.
- **Estimated timing:** until the voiceover exists, each line's length is estimated at 246.25 wpm, the Fish pace measured on Gods of Egypt. A cue word sits at its share of the line's characters.
- **Measured timing:** once Gemini's `media/vo/nXX.wav` files land, the builder uses their measured lengths instead, so the cuts move with the voice. At step 6 the cue points get checked against the real audio.
- **Run it** from the repo root: `uv run python niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/the-thing/build_timeline.py` (`--wpm N` to test another pace, `--md` for the table below).

## Rule check

The builder runs check.py's own copyright functions, so these are the same checks Gate 4 runs:

- every clip under 2.0 s, except the one approved hold below;
- forward skips of at least 3.0 s in source (planned at 3.05);
- no reused footage and no rewinds into the same shot.

It also checks each shot's slack before it would break a rule, crops off the frame, dark windows, and shots that cross a film cut (only the film lines do).

| Voice pace | Runtime | Shots | Median shot | Result |
|---|---|---|---|---|
| 256 wpm | 111.5 s | 98 | 1.10 s | 0 fails |
| **246.25 wpm (measured, Gods of Egypt)** | **115.4 s** | **98** | **1.13 s** | **0 fails** |
| 236 wpm (measured, John Carter) | 119.9 s | 98 | 1.20 s | 0 fails |
| 226 wpm (slower than either) | 124.7 s | 98 | 1.27 s | 4 shots over by 0.08 s or less |

The 226 wpm overruns get fixed when the real voice lengths go in. At 246 wpm, four shots have only 0.12–0.14 s of slack, so check them again first at step 6:

- v023, Griggs in the cabin;
- v028, the helicopter roll;
- v058, Kate running past Karl;
- v097, the ending.

## The one long hold (user decision, 2026-12-08)

The user softened the 2.0 s ceiling for this Short: an unsplit shot may run up to ~4 s where it plays better than a cut (BRIEF.md §3). The cut list uses it once.

- **v000, the hook:** Griggs's face splitting, source 2554.00–2556.67 (2.67 s at 246 wpm; 2.57–2.77 s from 256 to 236 wpm).
  - It's one motion: the skin rips, the teeth show, and the maw hinges open on "middle".
  - Cut under 2.0 s, it loses either the rip or the open maw.
- **Everywhere else stays under 2.0 s.** Juliette's split torso (2.5 s), the doorway assimilation (3.4 s) and her upside-down face (3.3 s) were the other candidates. They sit back to back in the climax, where the 3.0 s skips and the next beat need the time, and a faster-cut climax suits the retention targets better.
- **Gate 4:** check.py will FAIL `copyright_cut_safety` on v000. That FAIL is accepted in advance for this shot only, and the gate log records it.
- **Readout:** if Checks flags source 2554–2557, the hold is the likely cause.

## Film lines

| Clip | Source | Length | Crop x | Note |
|---|---|---|---|---|
| clip1 | 2526.00–2527.73 | 1.73 s | 400, then 200 | v1.2: crop 400 centres Griggs. It runs across the film's own cut at 2527.316, and the tail gets x 200 so the helicopter is in frame |
| clip2 | 2937.40–2938.70 | 1.30 s | 680 | v1.2: centred on Kate's lit profile. Still dim, so lift the shadows in polish |
| clip3 | 3028.70–3030.10 | 1.40 s | 510, then 400 | Runs across the film's own cut at 3029.28: Kate yells, then the creature lunges at the lens |
| clip4 | 3712.70–3714.23 | 1.53 s | 300, then 590 | The audio envelope shows speech 3712.78–3714.1, then room tone; it ends before the film's 3714.59 cut. v1.2: picture starts on Kate 10 frames early (3712.367), then cuts to Adam at 3713.133 |

Gains get set at step 6 (speech at about −21 dBFS, as on Gods of Egypt). All four are English, and the Norwegian lines stay out.

## Frame checks (Claude, 2026-12-08)

Claude checked 88 frames on three small sheets in the scratchpad (not kept), each with the planned crop drawn in. The frames covered the shots WATCH.md didn't place, the crops Claude had inferred, and the film lines.

- **Crops moved off centre:**
  - Griggs in clip 1 (600) and in the cabin (40);
  - Kate's "Burn it!" (510), the aerial shot of Kate (300) and the shower drain (540);
  - Colin (520) and Karl in the hallway (420).
- **Too dark or blurred, so not used:**
  - the shelf-crash shots, 2964–2970.6;
  - Kate vaulting the bench, 2970.7–2974.6, apart from the creature at 2972.0–2972.9;
  - Kate in her parka in the snow, 3090.7–3095.9;
  - Colin with his bag in the hallway, 2885–2896.
- **A missed cut:** `cuts.csv` missed one at about 2962.7, where the creature gives way to Kate at the shelves. The builder adds it.
- **Found on the sheets:** Kate watching the helicopter come down (2530.6–2533.4), which now carries "as they came down to land". Also Kate's terrified face (2957.2–2959.9), under "The only person on Kate's side".

## Notes for the copyright gates

- **Likely trailer shots (G1.7, G2.6, not checkable):** all run under 2.0 s.
  - Two runs are back to back: the attack and crash (v027–v029) and the flamethrower kill (v068–v071).
  - Juliette's transformation (v052–v053) is followed by Kate's face (v054), and then the maw (v055).
  - The rulebook's fallback says to avoid back-to-back trailer shots where the edit allows. The story leaves no room in those two runs, and the user has accepted the trailer risk (BRIEF §3).
- **Muted film speech under narration** is b-roll with its audio off: Kate's "Listen!" and "It is still here", Colin's "Radio's dead", Sander's "They're porcelain" and others. Only the four film lines play film audio.

## Open items for step 6 (the edit)

1. Fit the cues to the measured voice, then re-check the four thin-slack shots and the hook.
2. Optional: a shot of the creature in the ice for "frozen in the ice for 100,000 years" (n02). The watched range has none, so the line plays over mountains. If wanted, Gemini can look for one in act 1, about 10–25 min in.
3. Film-line gains, music placement and ducking, `captions/captions.json`, `timeline.json`, render, check.py (Gate 4) and Gemini's review of the cut.

## Cut list v1 (estimated at 246.25 wpm)

"At" and "Len" are timeline seconds. "Slack" is how much longer the shot could run before it breaks a rule.

| # | At | Len | Line, cue | Source in-out | Crop x | Slack | Shot |
|---|---|---|---|---|---|---|---|
| 000 | 0.00 | 2.67 | n01, start | 2554.00-2556.67 | 420 | 0.16 | HOOK: Griggs's face rips open down the middle and hinges into a maw (unsplit; ends on the 2556.85 cut) **(hold)** |
| 001 | 2.67 | 1.47 | n01, and | 2559.92-2561.39 | 420 | 0.48 | the split-faced creature rears up roaring (3.07 s skip; ends before the chest burst) |
| 002 | 4.13 | 0.87 | n01, tore | 2557.15-2558.02 | 180 | 1.06 | Olav screams (back to the shot between) |
| 003 | 5.00 | 1.70 | n02, start | 2075.50-2077.20 | 392 | 0.25 | a man's face inside the creature, under the sac (Henrik) |
| 004 | 6.70 | 1.63 | n02, but | 2001.40-2003.03 | 462 | 0.32 | the creature's hooked claw and red cavity |
| 005 | 8.33 | 1.67 | n02, for | 2296.45-2298.12 | 250 | 0.28 | bright Antarctic mountains |
| 006 | 10.00 | 1.77 | n03, start | 2270.30-2272.07 | 372 | 0.18 | microscope: alien cells latch onto Henrik's cells |
| 007 | 11.77 | 0.77 | n03, cell | 2275.50-2276.27 | 362 | 1.18 | microscope: an alien cell turns into a copy of a human cell |
| 008 | 12.53 | 1.10 | n04, start | 2174.50-2175.60 | 372 | 0.85 | forceps lift a titanium plate from beside Henrik's arm |
| 009 | 13.63 | 1.23 | n04, it | 2202.45-2203.68 | 300 | 0.72 | Kate holds up the gleaming plate (hero) |
| 010 | 14.87 | 1.00 | n05, start | 2359.10-2360.10 | 372 | 0.95 | the helicopter: Griggs lifts Olav aboard |
| 011 | 15.87 | 1.67 | n05, a | 2375.60-2377.27 | 372 | 0.28 | Kate splashes her face at the sink |
| 012 | 17.53 | 1.13 | n05, four | 2383.55-2384.68 | 487 | 0.39 | four bloody fillings on the floor (her POV) |
| 013 | 18.67 | 0.70 | n05, next | 2434.15-2434.85 | 372 | 1.23 | blood seeping from under the shower curtain |
| 014 | 19.37 | 0.73 | n05, full | 2457.15-2457.88 | 372 | 0.43 | the blood-drenched shower |
| 015 | 20.10 | 1.20 | n06, start | 2422.10-2423.30 | 332 | 0.75 | Kate touches her own teeth as it clicks |
| 016 | 21.30 | 1.60 | n06, and | 2406.80-2408.40 | 432 | 0.35 | the bloody fillings in a tissue (hero macro) |
| 017 | 22.90 | 1.50 | n07, start | 2469.40-2470.90 | 382 | 0.45 | the helicopter lifts off |
| 018 | 24.40 | 1.27 | n07, she | 2479.40-2480.67 | 372 | 0.58 | Kate bursts out into the snow |
| 019 | 25.67 | 1.23 | n07, screaming | 2484.30-2485.53 | 317 | 0.72 | Kate waves her arms, screaming |
| 020 | 26.90 | 0.87 | n08, start | 2492.90-2493.77 | 300 | 1.08 | from the helicopter: Kate waving far below |
| 021 | 27.77 | 0.97 | n08, and | 2514.00-2514.97 | 372 | 0.94 | Carter decides to land |
| 022 | 28.73 | 0.57 | n09, start | 2520.40-2520.97 | 200 | 1.38 | Olav, trembling, in the back |
| 023 | 29.30 | 1.83 | n09, the#2 | 2409.40-2411.23 | 40 | 0.12 | Griggs in the cabin, calm (earlier shot) |
| 024 | 31.13 | 1.50 | clip1, start | 2525.60-2527.10 | 600 | 0.45 | FILM LINE: Griggs, 'No, everything's fine.' (film line) |
| 025 | 32.63 | 1.63 | clip1, end | 2530.70-2532.33 | 372 | 0.32 | Kate watches the helicopter come down |
| 026 | 34.27 | 1.13 | n10, it | 2549.35-2550.48 | 380 | 0.80 | Griggs freezes; his forehead cracks |
| 027 | 35.40 | 1.33 | n11, start | 2561.60-2562.93 | 372 | 0.44 | tentacles burst from the creature's chest |
| 028 | 36.73 | 1.83 | n11, and | 2568.85-2570.68 | 372 | 0.12 | the helicopter rolls upside down over the camp |
| 029 | 38.57 | 1.57 | n11, before | 2579.50-2581.07 | 372 | 0.38 | it plunges toward the ridge |
| 030 | 40.13 | 1.53 | n12, start | 2656.60-2658.13 | 372 | 0.42 | Kate checks the shower stalls |
| 031 | 41.67 | 0.53 | n12, and | 2667.00-2667.53 | 372 | 1.42 | Kate freezes |
| 032 | 42.20 | 1.60 | n13, start | 2664.50-2666.10 | 540 | 0.35 | the shower drain, wiped spotless |
| 033 | 43.80 | 1.07 | n14, start | 2803.40-2804.47 | 372 | 0.88 | Kate: 'It is still here.' |
| 034 | 44.87 | 0.77 | n14, inside | 2593.20-2593.97 | 372 | 1.18 | the mountains above the camp |
| 035 | 45.63 | 0.77 | n14, and | 2751.20-2751.97 | 372 | 1.18 | Juliette and Karl, disbelieving |
| 036 | 46.40 | 0.43 | n14, anyone | 2636.00-2636.43 | 372 | 1.52 | Edvard slumps over the map table |
| 037 | 46.83 | 1.03 | n15, start | 2791.60-2792.63 | 372 | 0.43 | Kate: 'Listen!' |
| 038 | 47.87 | 1.20 | n15, but | 2633.10-2634.30 | 372 | 0.75 | Colin bursts in: the radio's dead |
| 039 | 49.07 | 1.40 | n15, the#2 | 2815.50-2816.90 | 372 | 0.31 | Edvard orders Lars and Colin out |
| 040 | 50.47 | 1.37 | n15, to | 2690.20-2691.57 | 372 | 0.35 | Lars, one of the two |
| 041 | 51.83 | 1.67 | n16, start | 2834.60-2836.27 | 372 | 0.28 | Kate, alone |
| 042 | 53.50 | 1.13 | n16, a | 2840.40-2841.53 | 532 | 0.82 | Juliette |
| 043 | 54.63 | 1.43 | n17, start | 2869.50-2870.93 | 532 | 0.52 | Juliette: 'I saw Colin coming from the showers' |
| 044 | 56.07 | 1.23 | n17, one | 2767.20-2768.43 | 520 | 0.72 | Colin |
| 045 | 57.30 | 1.40 | n17, had | 2650.20-2651.60 | 372 | 0.55 | the bathroom |
| 046 | 58.70 | 0.67 | n17, with | 2880.50-2881.17 | 532 | 1.28 | Juliette: '...a rag' |
| 047 | 59.37 | 1.03 | n18, start | 2908.40-2909.43 | 532 | 0.33 | Juliette offers to show Kate the keys |
| 048 | 60.40 | 1.30 | n18, to | 2923.40-2924.70 | 400 | 0.65 | the storage room: Kate under the lamp, Juliette behind (dim) |
| 049 | 61.70 | 0.83 | n19, start | 2933.75-2934.58 | 530 | 0.62 | Kate's hand counting keys in the drawer (dim) |
| 050 | 62.53 | 1.43 | n20, start | 2931.50-2932.93 | 532 | 0.52 | Juliette, blank, watching |
| 051 | 63.97 | 1.30 | clip2, start | 2937.40-2938.70 | 620 | 0.65 | FILM LINE: Kate, 'You said there were five?' (Kate at the right edge) (film line) |
| 052 | 65.27 | 1.50 | clip2, end | 2946.40-2947.90 | 430 | 0.45 | behind Kate, Juliette's body cracks and a claw bursts out |
| 053 | 66.77 | 1.50 | n21, and | 2959.95-2961.45 | 352 | 0.45 | Juliette's torso splits open, full of tentacles (hero; ends before the ~2962.7 cut) |
| 054 | 68.27 | 1.37 | n22, start | 2957.30-2958.67 | 372 | 0.58 | Kate, frozen in terror |
| 055 | 69.63 | 1.17 | n22, was | 2978.05-2979.22 | 600 | 0.78 | the creature's fanged maw lunges at the lens |
| 056 | 70.80 | 1.13 | n23, start | 2962.80-2963.93 | 250 | 0.55 | Kate pulls the shelving over (after the ~2962.7 cut) |
| 057 | 71.93 | 0.40 | n23, onto | 2972.05-2972.45 | 200 | 1.30 | the creature thrashes through the racks (motion blur) |
| 058 | 72.33 | 0.53 | n23, and | 2976.80-2977.33 | 310 | 0.12 | Kate runs past Karl in the hallway |
| 059 | 72.87 | 1.47 | n24, start | 2974.62-2976.09 | 420 | 0.20 | the hallway: Kate bursts out, Karl pokes his head out |
| 060 | 74.33 | 1.13 | n24, hallway | 2981.10-2982.23 | 200 | 0.22 | tentacles burst out through Karl's back |
| 061 | 75.47 | 0.93 | n24, straight | 2985.50-2986.43 | 372 | 1.02 | Karl screams, tendrils around him |
| 062 | 76.40 | 0.70 | n25, start | 3000.30-3001.00 | 230 | 0.52 | Lars, carrying the flamethrower |
| 063 | 77.10 | 1.10 | n25, flamethrower | 3007.80-3008.90 | 372 | 0.46 | the flamethrower lights beside Kate |
| 064 | 78.20 | 1.10 | n25, it | 3019.45-3020.55 | 330 | 0.25 | the creature over Karl, plunging tendrils into his chest |
| 065 | 79.30 | 1.47 | n25, fusing | 3023.85-3025.32 | 330 | 0.33 | Juliette's face upside down beside the claws (hero) |
| 066 | 80.77 | 0.57 | clip3, start | 3028.70-3029.27 | 510 | 1.38 | FILM LINE: Kate, 'Burn it!' (film line) |
| 067 | 81.33 | 0.83 | clip3, +0.58s | 3029.27-3030.10 | 400 | 1.12 | FILM LINE continues over the creature's lunge (the film's own cut, 3029.28) (film line) |
| 068 | 82.17 | 1.03 | clip3, end | 3038.45-3039.48 | 372 | 0.92 | the burning creature whips a tentacle across the hall |
| 069 | 83.20 | 1.43 | n26, into | 3049.00-3050.43 | 372 | 0.52 | the kitchen: it thrashes in the flames, sprinklers on |
| 070 | 84.63 | 0.87 | n26, under | 3061.00-3061.87 | 210 | 1.08 | the flame jet under the sprinklers |
| 071 | 85.50 | 1.13 | n26, until | 3070.50-3071.63 | 372 | 0.82 | it rears up and collapses |
| 072 | 86.63 | 0.63 | n27, start | 3088.50-3089.13 | 322 | 1.32 | the fused, charred corpse in the snow (dim-OK) |
| 073 | 87.27 | 0.93 | n27, had | 3601.70-3602.63 | 492 | 1.02 | Kate: 'There might be another way' |
| 074 | 88.20 | 1.37 | n28, start | 2773.20-2774.57 | 462 | 0.58 | the bloody fillings on the map table |
| 075 | 89.57 | 0.70 | n28, into | 3631.10-3631.80 | 372 | 0.98 | Peder hands Kate his flashlight |
| 076 | 90.27 | 1.63 | n29, start | 3649.85-3651.48 | 472 | 0.32 | Lars's open mouth: metal fillings (hero) |
| 077 | 91.90 | 0.93 | n29, had | 3656.20-3657.13 | 372 | 1.02 | Kate: 'Lars has fillings. So he's human.' |
| 078 | 92.83 | 1.67 | n30, start | 3719.45-3721.12 | 372 | 0.28 | Lars aims the flamethrower across the room |
| 079 | 94.50 | 1.00 | n30, she | 3674.65-3675.65 | 650 | 0.25 | flashlight into Peder's mouth |
| 080 | 95.50 | 0.87 | n30, into | 3694.50-3695.37 | 650 | 1.08 | flashlight into Jonas's mouth |
| 081 | 96.37 | 0.97 | n31, start | 3660.30-3661.27 | 372 | 0.96 | Adam, alarmed |
| 082 | 97.33 | 1.40 | n31, didn't | 3735.00-3736.40 | 650 | 0.44 | Adam opens his mouth |
| 083 | 98.73 | 0.43 | clip4, start | 3712.70-3713.13 | 470 | 1.52 | FILM LINE: Adam, 'So I'm gonna get killed because I floss?' (starts over Kate) (film line) |
| 084 | 99.17 | 1.13 | clip4, +0.43s | 3713.13-3714.27 | 590 | 0.82 | FILM LINE continues on Adam (the film's own cut, 3713.13) (film line) |
| 085 | 100.30 | 1.00 | clip4, end | 3739.50-3740.50 | 372 | 0.95 | Kate, devastated |
| 086 | 101.30 | 0.77 | n32, to | 3755.50-3756.27 | 372 | 1.18 | Adam walks to the wall between two flamethrowers |
| 087 | 102.07 | 1.07 | n33, start | 3765.80-3766.87 | 372 | 0.42 | Sander argues |
| 088 | 103.13 | 1.00 | n33, were | 3780.50-3781.50 | 250 | 0.55 | Sander: 'They're porcelain.' |
| 089 | 104.13 | 0.77 | n34, start | 3800.20-3800.97 | 500 | 0.89 | Colin scoffs |
| 090 | 104.90 | 0.97 | n34, the#2 | 2883.00-2883.97 | 532 | 0.90 | callback: Juliette, who blamed him |
| 091 | 105.87 | 0.83 | n34, had | 3813.00-3813.83 | 512 | 1.12 | Colin's open mouth: clean teeth |
| 092 | 106.70 | 0.93 | n35, start | 3835.60-3836.53 | 372 | 1.02 | Kate raises the flashlight to the camp leader |
| 093 | 107.63 | 1.40 | n35, didn't | 3828.00-3829.40 | 530 | 0.55 | Edvard, mouth shut |
| 094 | 109.03 | 1.20 | n36, start | 3840.00-3841.20 | 530 | 0.75 | Edvard closes his eyes |
| 095 | 110.23 | 1.60 | n36, and | 3845.36-3846.96 | 450 | 0.35 | Edvard walks over to the others |
| 096 | 111.83 | 1.80 | n37, start | 3853.00-3854.80 | 372 | 0.15 | the suspects face the flamethrowers |
| 097 | 113.63 | 1.77 | n38, start | 3847.00-3848.77 | 250 | 0.14 | ENDING: all four suspects in one frame (Sander, Edvard, Adam, Colin) |
