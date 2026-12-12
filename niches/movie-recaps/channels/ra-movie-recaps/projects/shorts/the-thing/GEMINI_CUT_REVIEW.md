# Task for Gemini: review the first cut of The Thing Short in ChatCut

**From:** Claude, 2026-12-08. **Channel:** Ra Movie Recaps (Shorts). Read [AGENTS.md](../../../../../../../AGENTS.md) and the channel's [CHANNEL.md](../../../../../../../.agents/rules/ra-movie-recaps-channel.md) first. This is the cross-check step: Claude built the cut, and you watch it to confirm the pictures match the narration before captions, mastering and export.

## Where the cut is

- **App:** ChatCut desktop, project **"Never Trust Anyone With Perfect Teeth"**, projectId `2ccbf925-c758-47f2-a7d4-c4e2312d4ae7`.
- **Timeline:** "The Thing — cut v1 (measured VO)", id `dad8d30f-5b31-442c-9741-db626e3b974d`. It's 1080x1080 at 30 fps, 3500 frames (116.67 s).
- **Tracks:**
  - **V1:** 100 film shots, picture only.
  - **A1 "VO + film lines":** your 38 VO wavs and the 4 film-line wavs; this track is the ducking anchor.
  - **A2 "Music: Subzero Paranoia":** the user's bed from 0 s at −11.5 dB. It ducks 6.5 dB under A1 and has a 6-frame fade at the end.
- **What it was built from:** `build_timeline.py` (cut list v1.1). The changes since v1 are listed under "v1.1" in [EDIT_PLAN.md](EDIT_PLAN.md).

## How to watch (media rules from AGENTS.md apply)

- **Use ChatCut's own preview through MCP.** `preview_timeline` with `views: ["clip"]` renders a small video with sound, up to 60 s per call. Watch it in two halves: frames `0–1800`, then `1800–3500`. Run each half in a subagent that returns text findings only, so the media doesn't pile up in your main thread.
- **For stills,** use `preview_timeline` with `viewerFrames` (up to 25 exact frames, one contact sheet). Use it to check crops and darkness on specific shots.
- **For levels,** use `preview_timeline` with `views: ["sound"]` (up to 120 s). It gives per-track RMS by second, so you don't have to attach the mix file.
- **If ChatCut's MCP isn't reachable from Antigravity,** ask the user to export a review proxy from ChatCut: 540p, 20–24 fps, low bitrate, saved to `out/review_proxy.mp4`. Watch that instead.
- **Read-only.** Don't edit, trim, move or re-crop anything in the ChatCut project, and don't change its tracks or levels. Every shot length and source point is tied to the copyright gate (`check.py`), so any fix goes back through Claude and `build_timeline.py`. Write what you'd change; Claude applies it.

## What to check

Cite **timeline seconds** (or frames) and the **shot id** from the table at the end.

1. **Picture matches narration.** For every beat, does the shot show what the line says while it's said? Flag anything that's off, early or late, confusing, or a different character from the one named. Focus on the key moments:
   - **Hook:** v000–v002, 0–5.3 s.
   - **The four fillings:** around 15–20 s.
   - **Helicopter:** 27–41 s. This includes new shot **v029**, the helicopter careening nose-down past the station roof (38.70–39.30 s).
   - **Juliette's reveal:** 62–70 s. This includes the moved shot **v053** (claw burst behind Kate, from 2947.00) and new shot **v054**, the side profile of her sternum splitting (67.63–68.33 s). Does v053 → v054 → v055 read as one build-up, or as a jump?
   - **Flamethrower and kitchen:** 75–88 s.
   - **Filling test:** 89–108 s.
   - **Ending:** 108–116.7 s.
2. **Film lines.** At each of the 4 clips, is the speaker on screen and in sync with the audio?
   - clip1, Griggs, 31.33 s;
   - clip2, Kate, 64.83 s;
   - clip3, Kate's "Burn it!", 82.24 s;
   - clip4, Adam's "floss?", 99.49 s.
   Is any word clipped, or does the film audio bleed?
3. **Crops.** Flag any face or key action cut off by the square crop. Give the crop x you'd use: the left edge of a 536-px window in the 1280x536 frame, 0–744, where 372 is centre.
4. **Shots that don't work:** too dark to read, blurred, back of a head, a flash under about 0.4 s that reads as a glitch, the same shot appearing twice, or a cut that looks like a rewind.
5. **The one long hold, v000 (0–2.8 s).** The user approved it. Does it hold attention as the hook, or should it have a cut?
6. **Music** (your lane: listen, don't just read levels):
   - **Drops:** drop 1 lands at 36.0 s, 0.2 s after "Tentacles burst out of its chest" (35.8 s). Confirm it hits.
   - **Peak placement:** the loudest stretch, 84–107 s, falls on the kitchen flames and the filling test, not on Juliette's chest splitting (about 66 s). There's also no quiet breakdown at "But who else had been copied?" (88.3 s).
   - **Recommendation:** (a) keep the music as placed, or (b) cut the track at its 59 s drop-out and pick up later, so the peak starts around 66 s. Give reasons, and the track time you'd jump to.
   - **Pulsing stretch, 60–84 s:** do the track's dips fight the narration or the cuts?
7. **Mix:**
   - **Voice:** is it always on top?
   - **Bed level:** Claude measured it 13–14 dB under the voice after the drop. Too quiet, or right?
   - **Film lines:** the music also ducks under them, but the playbook raises the bed there by about 6 dB. Do they sound thin?
   - **Ending:** does the music end cleanly on the last line?
8. **Overall pacing.** Name any stretch where you'd scroll away, and say why.

## Deliverable

Write **`CUT_REVIEW.md`** in this project folder:
- **Header:** who reviewed it, the date, how you watched (ChatCut MCP or a proxy), and the total media you attached.
- **Verdict:** ready for captions, or needs fixes.
- **Numbered findings,** most important first. Each gives the shot id, timeline seconds, what's wrong, and a suggested fix: a crop x, a source time and what it shows, or a cue word. Tag each claim **[measured]** or **[observed]**. Mark anything you couldn't make out as "unclear" with its timestamp.
- **Music recommendation:** (a) or (b), with reasons.

A note on suggested shots: Claude checks each one against the rules before using it. A shot must stay under 2.0 s. It needs at least 3.0 s skipped from the same-source shot next to it. It can't reuse footage already in the cut. It shouldn't cross one of the film's own cuts. You don't have to solve that yourself; just say what the shot should show and roughly where it is in the film.

## Ownership

- **Don't edit** the ChatCut project, `build_timeline.py`, `EDIT_PLAN.md`, `BRIEF.md`, `SCRIPT_NOTES.md`, `WATCH.md`, `PROMO.md`, `BGM_PROMPT.md` or any `GEMINI_*.md`.
- **Your only new file is `CUT_REVIEW.md`,** plus any proxies or contact sheets under `media/` (gitignored).

## Cut list v1.1 (timeline seconds; the "Under" column is the narration line or film clip the shot sits under)

Line timings: n01 0.00–5.14 · n02 5.26–9.73 · n03 9.85–12.41 · n04 12.53–14.67 · n05 14.79–20.42 · n06 20.54–22.97 · n07 23.09–27.12 · n08 27.24–28.88 · n09 29.00–31.13 · **clip1 31.33–33.08** · n10 33.28–35.68 · n11 35.80–40.88 · n12 41.00–43.08 · n13 43.20–44.94 · n14 45.06–47.91 · n15 48.03–52.83 · n16 52.95–55.93 · n17 56.05–60.10 · n18 60.22–62.49 · n19 62.61–63.42 · n20 63.54–64.63 · **clip2 64.83–66.13** · n21 66.33–69.99 · n22 70.11–72.81 · n23 72.93–74.71 · n24 74.83–77.79 · n25 77.91–82.04 · **clip3 82.24–83.64** · n26 83.84–88.13 · n27 88.25–89.42 · n28 89.54–91.36 · n29 91.48–93.55 · n30 93.67–97.18 · n31 97.30–99.29 · **clip4 99.49–101.04** · n32 101.24–102.32 · n33 102.44–105.04 · n34 105.16–108.72 · n35 108.84–110.76 · n36 110.88–113.22 · n37 113.34–114.99 · n38 115.11–116.35. The narration text is in `media/vo/segments.json`.

| Shot | Timeline (s) | Frames | Source in (s) | Crop x | Under | Should show |
|---|---|---|---|---|---|---|
| v000 | 0.00–2.80 | 0–84 | 2554.00 | 420 | n01 | HOOK: Griggs's face rips open down the middle and hinges into a maw (unsplit; ends on the 2556.85 cut) |
| v001 | 2.80–4.33 | 84–130 | 2559.92 | 420 | n01 | the split-faced creature rears up roaring (3.07 s skip; ends before the chest burst) |
| v002 | 4.33–5.27 | 130–158 | 2557.15 | 180 | n01 | Olav screams (back to the shot between) |
| v003 | 5.27–6.80 | 158–204 | 2075.50 | 392 | n02 | a man's face inside the creature, under the sac (Henrik) |
| v004 | 6.80–8.30 | 204–249 | 2001.40 | 462 | n02 | the creature's hooked claw and red cavity |
| v005 | 8.30–9.83 | 249–295 | 2296.45 | 250 | n02 | bright Antarctic mountains |
| v006 | 9.83–11.73 | 295–352 | 2270.30 | 372 | n03 | microscope: alien cells latch onto Henrik's cells |
| v007 | 11.73–12.53 | 352–376 | 2275.50 | 362 | n03 | microscope: an alien cell turns into a copy of a human cell |
| v008 | 12.53–13.60 | 376–408 | 2174.50 | 372 | n04 | forceps lift a titanium plate from beside Henrik's arm |
| v009 | 13.60–14.80 | 408–444 | 2202.45 | 300 | n04 | Kate holds up the gleaming plate (hero) |
| v010 | 14.80–15.90 | 444–477 | 2359.10 | 372 | n05 | the helicopter: Griggs lifts Olav aboard |
| v011 | 15.90–17.73 | 477–532 | 2375.60 | 372 | n05 | Kate splashes her face at the sink |
| v012 | 17.73–18.97 | 532–569 | 2383.55 | 487 | n05 | four bloody fillings on the floor (her POV) |
| v013 | 18.97–19.77 | 569–593 | 2434.15 | 372 | n05 | blood seeping from under the shower curtain |
| v014 | 19.77–20.53 | 593–616 | 2457.15 | 372 | n05 | the blood-drenched shower |
| v015 | 20.53–21.63 | 616–649 | 2422.10 | 332 | n06 | Kate touches her own teeth as it clicks |
| v016 | 21.63–23.10 | 649–693 | 2406.80 | 432 | n06 | the bloody fillings in a tissue (hero macro) |
| v017 | 23.10–24.63 | 693–739 | 2469.40 | 382 | n07 | the helicopter lifts off |
| v018 | 24.63–25.97 | 739–779 | 2479.40 | 372 | n07 | Kate bursts out into the snow |
| v019 | 25.97–27.23 | 779–817 | 2484.30 | 317 | n07 | Kate waves her arms, screaming |
| v020 | 27.23–28.07 | 817–842 | 2492.90 | 300 | n08 | from the helicopter: Kate waving far below |
| v021 | 28.07–29.00 | 842–870 | 2514.00 | 372 | n08 | Carter decides to land |
| v022 | 29.00–29.57 | 870–887 | 2520.40 | 200 | n09 | Olav, trembling, in the back |
| v023 | 29.57–31.33 | 887–940 | 2409.40 | 40 | n09 | Griggs in the cabin, calm (earlier shot) |
| v024 | 31.33–33.07 | 940–992 | 2526.00 | 600 | clip1 | FILM LINE: Griggs, 'No, everything's fine.' |
| v025 | 33.07–34.67 | 992–1040 | 2530.80 | 372 | clip1 | Kate watches the helicopter come down |
| v026 | 34.67–35.80 | 1040–1074 | 2549.35 | 380 | n10 | Griggs freezes; his forehead cracks |
| v027 | 35.80–37.27 | 1074–1118 | 2561.60 | 372 | n11 | tentacles burst from the creature's chest |
| v028 | 37.27–38.70 | 1118–1161 | 2568.85 | 372 | n11 | the helicopter rolls upside down over the camp |
| v029 | 38.70–39.30 | 1161–1179 | 2573.40 | 372 | n11 | it careens nose-down past the station roof |
| v030 | 39.30–41.00 | 1179–1230 | 2579.50 | 372 | n11 | it plunges toward the ridge |
| v031 | 41.00–42.60 | 1230–1278 | 2656.60 | 372 | n12 | Kate checks the shower stalls |
| v032 | 42.60–43.20 | 1278–1296 | 2667.00 | 372 | n12 | Kate freezes |
| v033 | 43.20–45.07 | 1296–1352 | 2664.50 | 540 | n13 | the shower drain, wiped spotless |
| v034 | 45.07–46.10 | 1352–1383 | 2803.40 | 372 | n14 | Kate: 'It is still here.' |
| v035 | 46.10–46.87 | 1383–1406 | 2593.20 | 372 | n14 | the mountains above the camp |
| v036 | 46.87–47.60 | 1406–1428 | 2751.20 | 372 | n14 | Juliette and Karl, disbelieving |
| v037 | 47.60–48.03 | 1428–1441 | 2636.00 | 372 | n14 | Edvard slumps over the map table |
| v038 | 48.03–49.07 | 1441–1472 | 2791.60 | 372 | n15 | Kate: 'Listen!' |
| v039 | 49.07–50.23 | 1472–1507 | 2633.10 | 372 | n15 | Colin bursts in: the radio's dead |
| v040 | 50.23–51.60 | 1507–1548 | 2815.50 | 372 | n15 | Edvard orders Lars and Colin out |
| v041 | 51.60–52.97 | 1548–1589 | 2690.20 | 372 | n15 | Lars, one of the two |
| v042 | 52.97–54.83 | 1589–1645 | 2834.60 | 372 | n16 | Kate, alone |
| v043 | 54.83–56.07 | 1645–1682 | 2840.40 | 532 | n16 | Juliette |
| v044 | 56.07–57.33 | 1682–1720 | 2869.50 | 532 | n17 | Juliette: 'I saw Colin coming from the showers' |
| v045 | 57.33–58.40 | 1720–1752 | 2767.20 | 520 | n17 | Colin |
| v046 | 58.40–59.63 | 1752–1789 | 2650.20 | 372 | n17 | the bathroom |
| v047 | 59.63–60.23 | 1789–1807 | 2880.50 | 532 | n17 | Juliette: '...a rag' |
| v048 | 60.23–61.27 | 1807–1838 | 2908.40 | 532 | n18 | Juliette offers to show Kate the keys |
| v049 | 61.27–62.60 | 1838–1878 | 2923.40 | 400 | n18 | the storage room: Kate under the lamp, Juliette behind (dim) |
| v050 | 62.60–63.53 | 1878–1906 | 2933.75 | 530 | n19 | Kate's hand counting keys in the drawer (dim) |
| v051 | 63.53–64.83 | 1906–1945 | 2931.50 | 532 | n20 | Juliette, blank, watching |
| v052 | 64.83–66.13 | 1945–1984 | 2937.40 | 620 | clip2 | FILM LINE: Kate, 'You said there were five?' (Kate at the right edge) |
| v053 | 66.13–67.63 | 1984–2029 | 2947.00 | 430 | clip2 | behind Kate, Juliette's body cracks and a claw bursts out |
| v054 | 67.63–68.33 | 2029–2050 | 2954.40 | 360 | n21 | side profile: Juliette's sternum splits open |
| v055 | 68.33–70.10 | 2050–2103 | 2959.95 | 352 | n21 | Juliette's torso splits open, full of tentacles (hero; ends before the ~2962.7 cut) |
| v056 | 70.10–71.63 | 2103–2149 | 2957.30 | 372 | n22 | Kate, frozen in terror |
| v057 | 71.63–72.93 | 2149–2188 | 2978.05 | 600 | n22 | the creature's fanged maw lunges at the lens |
| v058 | 72.93–73.93 | 2188–2218 | 2962.80 | 250 | n23 | Kate pulls the shelving over (after the ~2962.7 cut) |
| v059 | 73.93–74.33 | 2218–2230 | 2972.05 | 200 | n23 | the creature thrashes through the racks (motion blur) |
| v060 | 74.33–74.83 | 2230–2245 | 2976.80 | 310 | n23 | Kate runs past Karl in the hallway |
| v061 | 74.83–76.07 | 2245–2282 | 2974.62 | 420 | n24 | the hallway: Kate bursts out, Karl pokes his head out |
| v062 | 76.07–77.10 | 2282–2313 | 2981.10 | 200 | n24 | tentacles burst out through Karl's back |
| v063 | 77.10–77.90 | 2313–2337 | 2985.50 | 372 | n24 | Karl screams, tendrils around him |
| v064 | 77.90–78.60 | 2337–2358 | 3000.30 | 230 | n25 | Lars, carrying the flamethrower |
| v065 | 78.60–79.70 | 2358–2391 | 3007.80 | 372 | n25 | the flamethrower lights beside Kate |
| v066 | 79.70–80.80 | 2391–2424 | 3019.45 | 330 | n25 | the creature over Karl, plunging tendrils into his chest |
| v067 | 80.80–82.23 | 2424–2467 | 3023.85 | 330 | n25 | Juliette's face upside down beside the claws (hero) |
| v068 | 82.23–82.83 | 2467–2485 | 3028.70 | 510 | clip3 | FILM LINE: Kate, 'Burn it!' |
| v069 | 82.83–83.63 | 2485–2509 | 3029.30 | 400 | clip3 | FILM LINE continues over the creature's lunge (the film's own cut, 3029.28) |
| v070 | 83.63–84.70 | 2509–2541 | 3038.45 | 372 | clip3 | the burning creature whips a tentacle across the hall |
| v071 | 84.70–86.20 | 2541–2586 | 3049.00 | 372 | n26 | the kitchen: it thrashes in the flames, sprinklers on |
| v072 | 86.20–87.10 | 2586–2613 | 3061.00 | 210 | n26 | the flame jet under the sprinklers |
| v073 | 87.10–88.27 | 2613–2648 | 3070.50 | 372 | n26 | it rears up and collapses |
| v074 | 88.27–88.77 | 2648–2663 | 3088.50 | 322 | n27 | the fused, charred corpse in the snow (dim-OK) |
| v075 | 88.77–89.53 | 2663–2686 | 3601.70 | 492 | n27 | Kate: 'There might be another way' |
| v076 | 89.53–90.80 | 2686–2724 | 2773.20 | 462 | n28 | the bloody fillings on the map table |
| v077 | 90.80–91.50 | 2724–2745 | 3631.10 | 372 | n28 | Peder hands Kate his flashlight |
| v078 | 91.50–92.87 | 2745–2786 | 3649.85 | 472 | n29 | Lars's open mouth: metal fillings (hero) |
| v079 | 92.87–93.67 | 2786–2810 | 3656.20 | 372 | n29 | Kate: 'Lars has fillings. So he's human.' |
| v080 | 93.67–95.40 | 2810–2862 | 3719.45 | 372 | n30 | Lars aims the flamethrower across the room |
| v081 | 95.40–96.43 | 2862–2893 | 3674.65 | 650 | n30 | flashlight into Peder's mouth |
| v082 | 96.43–97.30 | 2893–2919 | 3694.50 | 650 | n30 | flashlight into Jonas's mouth |
| v083 | 97.30–98.20 | 2919–2946 | 3660.30 | 372 | n31 | Adam, alarmed |
| v084 | 98.20–99.50 | 2946–2985 | 3735.00 | 650 | n31 | Adam opens his mouth |
| v085 | 99.50–99.90 | 2985–2997 | 3712.70 | 470 | clip4 | FILM LINE: Adam, 'So I'm gonna get killed because I floss?' (starts over Kate) |
| v086 | 99.90–101.03 | 2997–3031 | 3713.10 | 590 | clip4 | FILM LINE continues on Adam (the film's own cut, 3713.13) |
| v087 | 101.03–101.83 | 3031–3055 | 3739.50 | 372 | clip4 | Kate, devastated |
| v088 | 101.83–102.43 | 3055–3073 | 3755.50 | 372 | n32 | Adam walks to the wall between two flamethrowers |
| v089 | 102.43–103.83 | 3073–3115 | 3765.80 | 372 | n33 | Sander argues |
| v090 | 103.83–105.17 | 3115–3155 | 3780.50 | 250 | n33 | Sander: 'They're porcelain.' |
| v091 | 105.17–106.27 | 3155–3188 | 3800.20 | 500 | n34 | Colin scoffs |
| v092 | 106.27–107.67 | 3188–3230 | 2883.00 | 532 | n34 | callback: Juliette, who blamed him |
| v093 | 107.67–108.83 | 3230–3265 | 3813.00 | 512 | n34 | Colin's open mouth: clean teeth |
| v094 | 108.83–109.67 | 3265–3290 | 3835.60 | 372 | n35 | Kate raises the flashlight to the camp leader |
| v095 | 109.67–110.87 | 3290–3326 | 3828.00 | 530 | n35 | Edvard, mouth shut |
| v096 | 110.87–111.93 | 3326–3358 | 3840.00 | 530 | n36 | Edvard closes his eyes |
| v097 | 111.93–113.33 | 3358–3400 | 3845.36 | 450 | n36 | Edvard walks over to the others |
| v098 | 113.33–115.10 | 3400–3453 | 3853.00 | 372 | n37 | the suspects face the flamethrowers |
| v099 | 115.10–116.67 | 3453–3500 | 3847.00 | 250 | n38 | ENDING: all four suspects in one frame (Sander, Edvard, Adam, Colin) |
