# Task for Gemini: two A/B thumbnail frames for the John Carter Short

**From:** Claude, 2026-12-03. **Channel:** Ra Movie Recaps (Shorts). Read `AGENTS.md` and `niches/movie-recaps/channels/ra-movie-recaps/CHANNEL.md` first.

## What we need

Two thumbnails for A/B testing, one for each title:

| Slot | Title it pairs with | Thumbnail type |
|---|---|---|
| **A** | *Earth Made Him Normal. Mars Made Him a God.* | **Glowing spectacle:** John mid-leap, high in the air over the Martian desert, warm light |
| **B** | *He Woke Up on the Wrong Planet* | **Shocked close-up:** John's face, wide eyes, open mouth, eye-line off-camera toward an unseen threat |

The thumbnail must not repeat its title. It shows the emotion or the spectacle, and the title supplies the reason.

## Hard rules (Yandou thumbnail spec, `.agents/skills/movie-recaps-shorts/references/thumbnails.md`)

1. **Raw frames from the film only.** Don't generate, paint, upscale-with-AI, retouch, cut out, or composite anything. Add no text, arrows, borders, glows or logos. Yandou's thumbnails are single untouched in-video frames (10/10).
2. **The frame must appear in the final Short.** A Shorts thumbnail is picked from the video itself, so report exact source timestamps and Claude will put that shot in the edit.
3. **1:1 square, 1080x1080.** The source is 1920x800, so take an 800x800 crop centred on the subject and scale it to 1080. Report the crop's x offset.
4. **Placement:** Yandou's thumbnail frames sit at a median 35% into the video. Our cut is ~153 s, so aim for the part of the story at roughly 40–60 s: the riders charging, John's leaps, and Tars stopping the attack (source ~1415–1600 s). Frames outside that range are fine if they're clearly stronger.
5. **Look:** warm palette (ambers, browns, skin tones; Yandou's median R−B is about +51), one dominant subject, sharp focus on the face or body, natural film depth of field. No motion-blurred frames.
6. **No studio logos, title cards or credits** in the frame.

## Source and where to look

- **Video:** `C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv` (23.976 fps, 1920x800)
- **Script and verified timestamps:** `niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/john-carter/SCRIPT_NOTES.md` (beat map and fact-check tables)

Claude's starting candidates from contact sheets. Check these, then look around them frame by frame for the sharpest, most expressive frame:

| Slot | Source time (s) | What's there |
|---|---|---|
| A | ~1432 | John leaping up into the rocks, arms raised, as a rider charges |
| A | ~1577–1579 | John high in the sky on Tars's "Jump!" (possibly a trailer shot; that's OK for a thumbnail) |
| A | ~1265–1310 | Early long leaps across the salt flat (subject is small; may not read at thumbnail size) |
| B | ~1417–1418 | John's shocked face right after the egg hatches |
| B | ~1428 | John's face as the riders appear |
| B | ~1438–1441 | John in the rocks just before Tars confronts him |

Example extraction (adjust `T` and `X`):

```bash
ffmpeg -ss T -i "C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv" -frames:v 1 -vf "crop=800:800:X:0,scale=1080:1080:flags=lanczos" A_T.png
```

## Deliverables

Save to `niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/john-carter/media/thumbnails/` (gitignored):

- `A.png` and `B.png`: your picks, 1080x1080.
- 2–3 runner-ups per slot: `A_alt1.png`, `B_alt1.png`, and so on.

Then write `THUMBNAIL_NOTES.md` in the project folder (`projects/shorts/john-carter/`) with, for each pick and runner-up:

- Exact source timestamp (to the frame) and crop x offset
- What's in the frame, the expression, and where the eye-line goes
- Warm/cool check (measured R−B if you can, otherwise observed)
- Which title it pairs with, and one sentence on why it beats the alternatives
- Whether you think it's a trailer shot

Tag claims **[measured]** or **[observed]**, as the study README rule asks.

**Don't edit** `SCRIPT_NOTES.md`, `PROMO.md` or `BRIEF.md`. Claude owns those (one owner per file). Claude will copy your picks into `PROMO.md` after checking them.

## Optional, if you have time

The fight at **2400–2445 s** is too dark for Claude to read on contact sheets. Watch it and note in `THUMBNAIL_NOTES.md`, under a separate heading, who attacks whom and what John hits. The script currently says only "a fight broke out, and John hit one of the giant warriors just once."
