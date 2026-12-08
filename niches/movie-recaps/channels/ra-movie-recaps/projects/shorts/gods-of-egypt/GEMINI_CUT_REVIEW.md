# Task for Gemini: watch the first cut of the Gods of Egypt Short

**From:** Claude, 2026-12-07. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first. This is workflow step 8: you watch, Claude fixes. Follow the media size and proxy rules: watch 540p proxies, never the 1080p master.

## What to watch

- **`out/preview_captions.mp4`**: your review proxy. 540p, 20 fps, 8.6 MB, the master's audio, with the caption overlay on top. Use it for every item.
- **`out/final.mp4`**: the 1080x1080 master (140.0 s, no captions). Don't read it directly. If you need a closer look at one moment (a crop question, an unclear frame), cut a short 540p excerpt or a JPG frame from it.

Script v2 is in `SCRIPT_NOTES.md`. Your VO is in `VO_NOTES.md`, and the music is take A1 from your `BGM_NOTES.md`, starting at 4.40 s in the track. Shots and crops are in `EDIT_PLAN.md` §4 and `timeline.json` (each video entry has a `note` saying what it should show).

**Claude picked the shots from one frame per shot on small shot sheets, and estimated the crops from those frames too.** There was no `WATCH.md` for this segment. Your pass is the first time anyone has watched the cut in motion, so treat every shot as unverified.

Watch the whole thing once at full speed with sound before you step through it.

## Beat table (timeline seconds)

| Time (s) | Narration | What the picture should show |
|---|---|---|
| 0.0–3.0 | n01 hook | Flash-forward: Horus in his golden god form, standing in the arena ("This god…"); the crown on its cushion ("…from being crowned") |
| 3.1–7.0 | n02 | Flash-forward: Set raises his staff, Set over Horus, the glowing eyes in Set's hand |
| 7.0–12.0 | n03 | Gods among mortals, a golden god in flight, a god turning into a beast |
| 12.1–18.0 | n04 | Horus walks up to the throne, the packed arena, the king, the winged throne |
| 18.1–20.6 | n05 | Hathor arrives |
| 20.8–24.1 | n06 | Horus kneels as the crown is lifted; a figure strides down the aisle |
| 24.2–31.4 | n07–n08 | Set through the crowd; Set jokes; the king laughs; the crowd cheers |
| 31.6–41.3 | n09–n11 | Set hugs his brother, then Horus; the gift; the horn; Horus blows it; the crowd |
| **41.47–43.40** | **Film line 1** | Set: "I think someone heard you." |
| 43.4–52.8 | n12–n15 | The army marches in; Set smirks; the horn; Set levels his spear, "Fight me." |
| 52.9–61.2 | n16–n17 | The king watches; the green Nile land; the king's city; Set, bitter; soldiers fill the arena |
| 61.3–66.0 | n18–n19 | The king refuses; the brothers face each other; the king steps toward Set; a goddess watches |
| **66.20–67.60** | **Film line 2** | Set: "I love you, too, brother." |
| 67.6–76.6 | n20–n23 | Horus watches; the dagger goes in; the king falls; the crown hits the floor; the crowd stunned; Set with the dagger; the embrace (cutaway) |
| 76.7–84.3 | n24–n26 | Set spreads his arms before the throne; soldiers force the crowd to kneel; Horus holds his dying father |
| 84.4–89.9 | n27–n28 | Horus takes up a spear and aims; he hurls it, fire bursts on Set's shield; Set mocks |
| **90.10–91.87** | **Film line 3** | Set: "I thought your sight was perfect." |
| 92.0–96.6 | n29–n30 | They fight on; Set taunts; Horus, furious |
| 96.7–107.2 | n31–n32 | Horus's golden armour forms; winged Horus; Set transforms; the black beast; pillars fall; the crowd runs |
| 107.3–114.8 | n33–n34 | Set overpowers Horus; Horus falls to the marble; Set walks over, human again; Hathor watches |
| **115.00–116.53** | **Film line 4** | Set: "You're not fit to be King." (a shot that also appears in the trailer; kept under 2 s) |
| 116.7–124.4 | n35–n36 | Set pins Horus; tears out his eyes; the glowing eyes; Horus screams; Set holds the eyes |
| 124.5–132.4 | n37–n39 | Set raises his staff; blinded Horus; Hathor screams; Set looks at her and lowers the staff |
| 132.5–140.0 | n40–n41 | Horus, blind; his dead father; Hathor kneels |

## What to check

1. **Picture vs narration (most important).** For every line, does the footage show what the narrator says, while they say it? Flag any line whose picture lands early or late, is confusing, or contradicts the words. Check these first:
   - **Who's who.** Can a first-time viewer tell Horus, Set and the king apart, especially at 24–34 s and 61–76 s?
   - **The dagger, 67.6–70.0 s.** Is the stab readable, and does it land on "plunged a dagger"?
   - **The crown, 71.3–72.5 s.** Does it hit the floor on "his crown hit the floor"?
   - **The transformation, 96.7–103.6 s.** Is it clear that Horus becomes the winged golden warrior and Set becomes the black beast?
   - **The eyes, 116.7–124.4 s.** Is the eye-tearing readable, and does it land on "tore out both of his glowing eyes"?
   - **Cutaways out of film order** (on purpose; EDIT_PLAN.md §4): the embrace at 75.9 s (under "trust him"), Hathor at 113.7 s, the father at 135.5 s. Does any of them confuse the story?
2. **The four film lines.** Lip sync. Clean starts and ends: no clipped syllables and no stray sound from a neighbouring shot. Does the narration hand off smoothly into and out of each one? check.py flagged all four edges as possible truncation. Claude measured them as false positives, but listen anyway.
3. **Framing.** In the square crop, is the subject cut off or pushed to an edge? Give the timeline second and, if you can, a suggested crop (`x` in the 1920x800 frame; the crop is 800 wide). Watch these closely: each shot plays through a cut in the film, and the crop doesn't move after the cut.
   - 68.07–69.97 (the dagger)
   - 86.67–88.57 (the spear, which crosses four cuts)
   - 88.57–90.10 (Set behind the shield)
   - 101.30–102.40 (the black beast)
   - 102.40–103.70 (the beast strikes)
   - 107.33–108.83 (Set overpowers Horus)
   - 121.83–123.03 (Horus screams)
   - 127.30–128.70 (Hathor screams)
   - Also the hook at 0.0–1.60 s: golden Horus in the arena, crop x440. Is he centred and readable as a god on a phone screen?
4. **The new opening (user request).** The hook now opens on Horus's god form, to match "This god was seconds away…", as the John Carter Short opened on the jump. The same film shot comes back at 96.7 s, when he transforms. Does the first frame stop the scroll? Does the 96.7 s moment read as a payoff, or as a repeat? If a different god-form moment would hook better, give its source second.
5. **Pacing.** The median shot is 1.4 s. Does any stretch feel busy or confusing, especially 96–110 s? Is any shot a flash too short to read? The shortest is 0.47 s, at 67.6 s.
6. **Music.**
   - The drop should land near 43.4 s, at the start of n12 right after film line 1. Does it?
   - The intro (0–19 s) is raised 7 dB, because the take starts thin. Does the hook have enough energy, or is the bed busy under the voice?
   - Any stretch where the bed masks words, especially across the peak (91–129 s).
   - The ending: the music stops when the video does, at 140.0 s. Does it feel like a sting or like an accident?
7. **Captions.** The word timings are estimated from syllable counts, not recognised from the audio. Flag any caption that runs noticeably ahead of or behind the voice (more than about 0.2 s), and any caption that covers a face. There are no captions over the film lines, on purpose.
8. **Logos, credits, watermarks, mirrored text.** Expect none. Confirm.

## Deliverable

Write **`GEMINI_REVIEW.md`** in this folder. For each issue, give:

- the timeline second
- what's wrong
- a suggested fix, if you have one: a different source second, or a crop `x`

Tag each claim **[measured]** or **[observed]**. Mark anything you couldn't make out as "unclear", with its timestamp. Put a short verdict at the top: ship as is, ship after the listed fixes, or needs a re-cut.

## Ownership

- **Don't edit** `timeline.json`, `build_timeline.py`, `EDIT_PLAN.md`, `make_captions.py`, `captions/` or the other `.md` files. Claude makes the fixes and re-runs `check.py`.
- **Don't re-render** `out/final.mp4` or the caption overlay. Excerpts and frames you make for yourself are fine; put them in `media/review/`.
