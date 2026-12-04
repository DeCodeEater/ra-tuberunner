# Task for Gemini: watch the Woola stretch of John Carter (after the drink → the one-blow kill)

**From:** Claude, 2026-12-03. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first.

## Why

The user's notes on the current cut (`out/final_nocaps.mp4`, script v3.1):

1. "That night, a young Thark woman made him swallow a strange drink. **Later that night**, the warriors started beating…" Two "that night"s in a row sound clumsy.
2. The script skips the story of how John **met Woola** and how he **tried to escape, only for Woola to keep turning up in front of him**. Viewers then meet "the strange creature that had been following him everywhere" with no setup.

The fix is to rewrite the narration **from just after the drink up to the one-blow kill**. Claude writes the new script, so it needs your watch-through first, because this stretch is mostly visual (little dialogue) and the fight is very dark.

**Not changing:** everything up to and including the drink line, the film line "You killed him with one blow.", and the closing line "Only then did John realize he had understood every single word." The user likes that ending.

## What to watch

- **Source:** `C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv` (23.976 fps, 1920x800).
- **Range:** **2280 s → 2436 s** (00:38:00 → 00:40:36). Start a little before the drink ends so the handoff is clear. Stop just after Tars says "You killed him with one blow." (2433.70–2435.60).
- **Use the .mkv's own timestamps.** The `.srt` in this folder drifts about 5–7 s late against this file (its "You killed him with one blow." is at 2438.9, but in the .mkv the line starts at 2433.70), so use it only as a guide to what's said.
- Existing contact sheets you can start from: `media/frames/after_drink_2280_2472.jpg`, `media/frames/blow_2400_2448.jpg`.

Subtitle cues in the range, for orientation only (`.srt` times, so expect them 5–7 s late): "The voice of Barsoom." / "You can hear it if you choose." (~2295–2304), "Easy." / "Nice monster dog." (~2340–2345), "How the hell did you..." (~2376), "Quit it!" (~2399), drumming and laughter (~2405–2418), barking/whimpers (~2420–2428), "Stop it!" (~2428).

## What to log

### 1. Beat log (the main deliverable)

One row per story beat, in order. A beat is one thing that happens (for example: Woola first appears; John tries to back away; John leaps away; Woola is already there when he lands).

| Column | What goes in it |
|---|---|
| Start–end (s) | .mkv seconds, to 0.1 s |
| What happens | Plain description of the action |
| Who's on screen | John, Woola, Sola, Tars, warriors, hatchlings… |
| Dialogue / sound | Exact words if spoken (quote them), or the key sound (growl, bark, laughter) |
| Story meaning | What the moment tells the viewer (for example: "Woola is assigned to guard him", "John realises he can't outrun it") |
| Best shot(s) | 1–3 timestamps that show the beat most clearly, each 1–3 s long, with the subject's horizontal position in the frame (left / centre / right, or an x pixel value), because we crop 800x800 squares out of the 1920x800 frame |

Make sure the log answers these, because the new script hangs on them:

- **The meeting:** Where is John when Woola first appears, and what does Woola do (growl, sniff, lick)? How does John react ("Easy. Nice monster dog.")? Is it shown or said that Woola is a guard dog, Sola's pet, or assigned to watch him?
- **The escape attempts:** How many times does John try to get away? For each one: how does he try (walk, run, leap, over a wall)? Where does he land? Where and how does Woola reappear (already waiting, catching up impossibly fast)? How does John react? Is there a joke beat (the yawn, "How the hell did you...", "Quit it!")?
- **How it ends:** Does John give up, fall asleep, get brought back? How do we get from the escapes to the night celebration?
- **The beating:** Why do the warriors turn on Woola (bored, drunk, punishment for losing John)? Where is John when he sees it (on a ledge above)?
- **The kill:** Confirm or correct the existing timings: "Stop it!" ~2420.7, leap down ~2423.8, single punch ~2426.2, the warrior thrown back and not getting up 2426.3–2427.4, Tars's reaction before 2433.70. Does John hesitate, or check the warrior afterwards?

### 2. Shot-cut list

The times of every hard cut in 2290–2433 (you can measure these). Claude uses it to keep every clip under the 5.0 s copyright ceiling and to avoid cutting mid-shot.

### 3. Darkness and usability notes

Which shots are too dark, blurry or cluttered to read once cropped to a square, even with a gamma lift. Suggest a usable alternative within the same beat wherever you can.

### 4. Anything that contradicts the current script

The current lines n36–n38 say: the warriors "started beating the strange creature that had been following him everywhere", John "leapt down to stop them", "hit one of the giant warriors just once", and "the warrior dropped and never got up." Flag any part the footage doesn't support.

## Rules

- **Tag every claim [measured] or [observed].** Timestamps, cut times and durations are [measured]. Descriptions of what happens and what it means are [observed].
- **Don't guess unclear moments.** If you can't tell what's happening (dark shots, fast motion), write "unclear" and give the timestamp, so Claude can check the frames.
- **Don't write narration.** Claude writes the script from your log (Claude's lane). If a line of the film is perfect to keep as a second or third film clip, flag it with its exact .mkv in/out times. Keep in mind that Shorts film clips are short (1–3 s) and must be English.

## Deliverable

Save **`WOOLA_WATCH.md`** in this project folder (`projects/shorts/john-carter/`), with sections 1–4 above. At the top, add who ran it, the date, and the tools or method you used.

## Ownership

- **Don't edit** `SCRIPT_NOTES.md`, `EDIT_PLAN.md`, `build_timeline.py`, `timeline.json`, `BRIEF.md`, `PROMO.md` or any other `GEMINI_*.md`.
- After this, Claude writes script v4 (new lines from the drink to the kill, with the ending unchanged). Then you synthesize the new segments with the same Fish voice and settings as in `VO_NOTES.md`, and Claude rebuilds the edit.
