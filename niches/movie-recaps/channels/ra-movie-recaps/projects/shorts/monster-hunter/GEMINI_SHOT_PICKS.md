# Task for Gemini: shot picks, Monster Hunter Short (script A)

**From:** Claude, 2026-12-13. **Stage:** "New Short" step 6 in CHANNEL.md (`.agents/rules/ra-movie-recaps-channel.md`). Use the `shorts-editor` agent's shot-pick stage, or do it in the main chat with a Gemini model.

**Output:** `media/shot_picks.tsv`, with the columns in CHANNEL.md, "How we edit", 2 (`row`, `start`, `end`, `fit`, `on_screen`, `face`, `note`). Then a short `SHOT_PICKS_NOTES.md` with the lines that need the user (see "Hand back"). Don't touch `SCRIPT.md`, `BRIEF.md`, `PROMO.md` or `VO_NOTES.md`.

## Read first

1. `BRIEF.md` (scope, source file, the test this Short runs).
2. `SCRIPT.md`, section A, and its "For the shot picks and the edit" notes. **Where those notes differ from `WATCH.md`, the notes win.** They were checked on frames.
3. `WATCH.md` and `cuts.csv` for the segment, 1321–1975 s. There is no `media/film_log.tsv` for this film; search `WATCH.md` and look at the proxies in `media/watch/` (the yellow seconds counter on the black bar is film time).
4. `brand/short-form.md` and the `movie-recaps-shorts` visual-editing reference.

## Rules for this Short

- **Every clip shows what its line says while it's said** (CHANNEL.md "How we edit" 2). Never pick by film position alone. If no shot shows the line, use the closest shot **from the same scene**. If there is none, list the line for a rewrite.
- **Stay inside 1321–1975 s.** One continuous stretch, with no exceptions agreed. Ask before using anything outside it.
- **No footage used twice.** Ranges for different lines must not overlap.
- **Square crop.** The source is 1920x808; the 1080x1080 square keeps an 808-px-wide window, about 42% of the width. In `note`, give where the subject sits across the frame (left / centre / right, or an x in pixels), and flag any shot where the action won't fit the square.
- **The 2.0 s ceiling** is the builder's job: give ranges as long as the shot is usable, and the builder cuts them into clips under 2.0 s. Clips less than 1.0 s apart in the film count as one clip, so for a long line, pick 2–3 separate shots rather than one long run.
- **Darkness.** 1321–1560 s and 1707–1740 s are very dark. Prefer the brightest usable shot for each line there, and say in `note` when a pick is too dark to read even after a brightness lift (about gamma 1.5–1.9).
- **Enough footage per line:** total picked length at least the line's length plus 50%, so the builder has room.

## The lines

Times are from the measured voiceover (`media/vo/vo_preview_with_clips.mp3`). Picture must cover each line for its whole length.

**Priority: the hook, n01–n05 (the first 15 s).** The user approves it shot by shot before anything else is placed. Give 3 ranked picks per hook line, the strongest and brightest first. n01's first picture is the first frame of the Short: the grab itself, not a lead-up.

| row | starts at (s) | length (s) | line |
|---|---|---|---|
| n01 | 0.0 | 4.9 | This soldier had just promised her squad they would survive, when a giant spider snatched her off her feet. |
| n02 | 5.0 | 3.4 | Her sniper shot the monster off her, but she hit the floor and didn't move. |
| n03 | 8.5 | 2.9 | They pumped her chest again and again, and couldn't find a pulse. |
| n04 | 11.5 | 2.3 | Just then, the cave mouth filled with legs. |
| clip1 | 14.0 | 0.8 | Film line "There's more of them!", source audio 1359.66–1360.45. Picture: the speaker or the legs, at or near that time. |
| n05 | 15.0 | 3.1 | With no choice, her squad left the body where it lay and ran. |
| n06 | 18.3 | 2.0 | Behind them, the spiders closed in on her. |
| n07 | 20.4 | 3.4 | Out in the canyon, monsters came pouring over the walls from every side. |
| n08 | 23.9 | 2.8 | They fired at everything that moved, but there were simply too many. |
| n09 | 26.9 | 3.5 | The only other woman in the squad tripped, and the sniper had to drag her back up. |
| n10 | 30.5 | 4.9 | Suddenly, the other man was snatched into the air, still firing his pistol as the spider carried him away. |
| n11 | 35.5 | 2.6 | But back in the cave, something unbelievable happened. |
| n12 | 38.3 | 2.1 | The woman they had left for dead moved her fingers. |
| n13 | 40.5 | 4.6 | She crawled through the dark, calling for her squad, and the only answer was a spider standing over her. |
| n14 | 45.2 | 2.9 | When she opened her eyes again, she was sealed inside a cocoon. |
| n15 | 48.3 | 3.3 | She cut her way out with a knife and crashed onto a floor covered in bones. |
| n16 | 51.7 | 2.3 | Clearly, this was where the monsters kept their food. |
| n17 | 54.2 | 1.8 | It turned out the others had been caught too. |
| n18 | 56.1 | 2.4 | The woman who had tripped hung dead in the next cocoon. |
| n19 | 58.6 | 2.7 | Beside it were the dog tags of the man who had been carried off. |
| n20 | 61.5 | 4.1 | Without warning, something huge raced past in the dark, and she hid until it was gone. |
| n21 | 65.7 | 6.1 | Alone now, she scooped up flares, a spray can and some ammo, and pushed into tunnels packed with dripping egg sacs. |
| n22 | 72.0 | 1.6 | Then a hand grabbed her from behind. |
| clip2 | 73.8 | 1.3 | Film line "You're alive.", source audio 1691.30–1692.60. |
| n23 | 75.3 | 3.3 | It was her sniper, but he couldn't feel his arm, and his chest was burning. |
| n24 | 78.8 | 1.3 | She thought it was only poison. |
| n25 | 80.1 | 1.3 | It was something far worse. |
| n26 | 81.6 | 1.8 | Halfway to the light, he collapsed. |
| n27 | 83.4 | 3.0 | She struck a fresh flare and saw something moving under his skin. |
| n28 | 86.6 | 3.5 | He tore open his shirt, and dozens of baby spiders burst out of his chest. |
| clip3 | 90.3 | 1.2 | Film line "You gotta go!", source audio 1760.30–1761.45. |
| n29 | 91.7 | 3.1 | Before she could help, a full-grown spider dragged him into the dark. |
| n30 | 94.9 | 1.2 | Then the rest turned on her. |
| n31 | 96.2 | 3.3 | She sprayed the can straight into her flare and turned it into a flamethrower. |
| n32 | 99.7 | 3.0 | The fire ripped through the webs and every monster standing in its way. |
| n33 | 102.8 | 3.9 | With the nest burning behind her, she climbed until her hand finally touched daylight. |
| n34 | 106.8 | 3.0 | But right then, a spider caught her leg and yanked her back down. |
| n35 | 109.9 | 3.2 | Without hesitation, she threw a whole belt of bullets into the flames. |
| n36 | 113.2 | 2.2 | The tunnel exploded, and she crawled out alive. |
| n37 | 115.6 | 4.0 | At that moment, another spider lunged from the shadows, then instantly pulled back. |
| n38 | 119.7 | 1.5 | These things couldn't stand the sun. |
| n39 | 121.4 | 1.3 | But then came the worst part. |
| n40 | 122.8 | 2.6 | Smoke was pouring out of dozens of towers all around her. |
| n41 | 125.5 | 2.1 | This entire valley was one giant nest. |
| n42 | 127.7 | 3.1 | Sitting in the ash, she found her wedding ring and made a promise. |
| clip4 | 131.1 | 0.9 | Film line "I'm coming home.", source audio 1970.08–1970.95. |
| n43 | 132.1 | 3.3 | But in the shade, they were still watching, waiting for the sun to go down. |

For the film lines (clip1–4), the picture should be the speaker saying it, from the same source time as the audio. If that shot is too dark or doesn't fit the square, pick the closest one and say so.

Lines that need care:

- **n02:** the sniper shooting the spider off her wasn't confirmed on frames. If no shot shows a shot fired at the spider, say so.
- **n13:** "a spider standing over her" wasn't confirmed either. Say what the frames actually show.
- **n17:** a link line with no single picture. Use cocoons hanging in the nest.
- **n43:** the spider eyes watching from the shade, near the end of the segment.

## Holds for the action beats

The voiceover runs **136.5 s**, and the test needs 140–180 s. The edit will add picture-only holds on the big beats (no narration, film sound under music). For each of these, add rows with `row` = `hold_<beat>` and 2–5 s of the strongest footage, not overlapping the line picks:

- `hold_grab`: straight after n01, the spider lifting her.
- `hold_burst`: after n28 / clip3, the chest burst.
- `hold_blast`: after n36, the explosion.
- `hold_sun`: after n38, the spider recoiling from the sunlight (WATCH.md's strongest moment, 1856.8 s).

## Hand back

In `SHOT_PICKS_NOTES.md`, one list for the user (CHANNEL.md, "How we edit", 2): every line with `fit` = `close` that could change what the line means, every `none`, and every pick too dark to read. For each, give the line, what you found with film times, and the options, rewriting the line included. Put the hook lines (n01–n05) first, since they're approved first. Keep it to that list; don't write a summary of the whole pick.
