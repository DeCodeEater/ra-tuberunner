# Task for Gemini: watch the full v4 cut of the John Carter Short

**From:** Claude, 2026-12-03. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first.

## What changed

Script v4 (`SCRIPT_NOTES.md`) is now cut, using your VO (`VO_NOTES.md`):

- **New Woola section** from 122.8 s to the end: the drink foreshadow, the beast's arrival, the escapes, the beating, and the one punch. Most shots come from your `WOOLA_WATCH.md` picks.
- **A third film line**, "How the hell did you...", at 145.53 s.
- **Two earlier trims:** v3.1's "Yet the most chilling moment…" is cut, and the two city lines are merged into n29.
- **Every shot is now pinned to its narration line**, so the whole second half has moved. Check 88–123 s too, not only the new part.
- **The music bed is spliced.** The track fades out before the video ends, so its 7-bar "return" phrase restarts at **153.5 s**, on a bar line. Its natural fade now falls under the closing line.
- **Captions are off** (user decision). Don't flag that they're missing.

**Watch:** `out/final_v4.mp4` (1080x1080, 30 fps, ~176.4 s). Watch the whole thing with sound, at full speed at least once, before you step through it.

## Beat table (timeline seconds)

| Time (s) | Narration | What the picture should show |
|---|---|---|
| 0–6.2 | n01 hook | John's first step launches him; face-first landing |
| 6.2–17.7 | n02–n04 | Waking, the alien landscape, tumbling |
| 17.7–23.5 | n05–n06 | Determined face, long leaps |
| 23.5–31.6 | n07–n08 | White shell, eggs, an egg cracks, hatchling |
| 31.6–42.2 | n09–n11 | Riders charge, John leaps into the rocks, shots |
| 42.2–52.4 | n12–n14 | Tars stops them; introductions |
| **52.44–54.38** | **Film line 1** | John: "I'm from Virginia." |
| 54.6–62.2 | n15–n16 | Tars answers; wide desert |
| 62.2–77.2 | n17–n20 | Arizona cave, medallion, blue tunnel, a green hand picks up the medallion |
| 77.2–88.4 | n21–n23 | Second jump, rifles, Tars snatches him, sack of hatchlings |
| 88.6–103.4 | n24–n28 | Unhatched eggs, Tars, riders leave, John the trophy |
| 103.5–109.0 | n29 (re-voiced) | City crowd → Tal Hajus grabs John, the blade → Tars steps in, spreads four arms, the tribe watches |
| 109.1–122.7 | n30–n32 | "Baby white ape", John refuses to jump, slammed into the dirt |
| 122.8–128.0 | n33–n34 | Chained at night, Sola, the drink → warped POV, Sola leans close |
| 128.1–132.3 | n35 | John wakes, hatchlings on him, hears the growl, the beast in the dark archway, then in the doorway light |
| 132.4–137.9 | n36–n38 | John presses back, the beast flops across the doorway, the toothy yawn (under "eat him"), the beast lying across the exit ("guard him") |
| 138.0–145.5 | n39–n40 | The beast dozes, John snaps a chain, the torchlit rampart, the chasm leap, the landing with the beast already there, deadpan beast |
| **145.53–147.53** | **Film line 2** | John: "How the hell did you..." |
| 147.5–153.1 | n41 | John runs into the beast, vaults a wall, launches into the sky, the beast streaks across the sand, the beast already on the rock |
| 153.2–159.6 | n42–n43 | John looks up, leaps to the temple, perched in the window → the beast up the ramp, into the crowd, barking up at him, John reacts |
| 159.6–164.0 | n44–n45 | Warriors strike the beast, high-angle beating, sticks swinging → John horrified, "Stop it!" (muted) |
| 164.1–170.3 | n46–n47 | John leaps off the ledge, one punch (impact ~166.3), the warrior thrown back, pan up to Tars rising, Tars stares, John looks at Tars |
| **170.45–172.35** | **Film line 3** | Tars: "You killed him with one blow." |
| 172.5–176.4 | n48 sting | The Tharks close in; John realizes he understood |

## What to check

1. **Picture vs narration (most important).** For every line, does the footage show what the narrator says, while they say it? Be most thorough on 103–176 s. Flag any line whose picture lands early or late, is confusing, or contradicts the words.
2. **The three film lines.** Lip sync. Clean starts and ends: no clipped syllables, no stray sound from a neighbouring shot. Does the narration hand off smoothly into and out of each one? Is film line 2 funny, the way the script means it?
3. **Music.**
   - **The splice at 153.4–153.5 s:** is there an audible jump, a doubled beat, a click, or an obvious "restart"? Or does it sound like the phrase simply repeats?
   - **The ending:** the bed fades under the closing line (from about 173 s). Does that feel like a natural ending, or an awkward dip?
   - **Level:** is the bed level against the voice consistent with the first half?
4. **Darkness.** A gamma lift runs from 128.1 s on. List every shot you can't read on a phone screen.
5. **Framing.** In the square crop, is the subject cut off or pushed to an edge? Give the timeline second, plus a suggested crop if you can (`x` in the 1920x800 frame).
6. **Pacing.** The new section cuts about once a second. Does it feel busy or confusing, especially 138–165 s? Is any shot a flash too short to read? (The 0.20 s at 170.45 is invisible, because John's face runs straight into the film line in one continuous shot.)
7. **Repeats.** The flop (133.6 s) and "lying across the exit" (136.8 s) come from the same source shot, with the yawn cut in between. Does the second one read as a repeat?
8. **Voice.** In context, do the re-voiced lines (n29, n34–n47) match the older lines in tone, level and pace?

## Claude's own QC flags (please confirm or dismiss)

From a contact sheet of every shot after 103 s, plus a level check of the mix:

- **Too many similar shots of the beast lying down:** 134.3 (the flop), 137.4 ("guard him") and 138.7 (dozing) all show it lying in the doorway. Does that stretch feel static?
- **Dark shots:** 151.5 (the beast's speed-blur across the sand), 153.6 (John looking up at the temple, face half in shadow) and 154.6 (the leap up to the temple). Are they readable?
- **Bed splice:** the first render had no music at all after 153.4 s, because of a render bug, since fixed (`render.py` + `tests/test_render_bgm_delay.py`). The current `out/final_v4.mp4` is the fixed render. Listen to the whole 153–176 s stretch for the bed.

## Rules

- **Tag every claim [measured] or [observed].** Cite timeline seconds (and the source second, where it helps).
- **Mark each issue must-fix or nice-to-have,** and suggest the fix in words. A replacement source time and crop is the most useful form.
- **Don't edit** `build_timeline.py`, `timeline.json`, `SCRIPT_NOTES.md`, `EDIT_PLAN.md` or the WAVs. Claude makes the fixes and re-runs `check.py`. Your review doesn't replace the copyright gate.

## Deliverable

Save **`REVIEW_V4.md`** in this project folder, with one section per check above and, at the top, a list of must-fix items ranked by severity.
