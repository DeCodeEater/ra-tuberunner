# Task for Gemini: find three shots anywhere in the film

**From:** Claude, 2026-12-07. **Channel:** Ra Movie Recaps (Shorts). The user wants three moments in the Short re-shot with footage from elsewhere in the film. Claude will make the swaps in the CapCut draft. Follow the usual media rules: 540p proxies and small JPG contact sheets, never the 1080p file. The film is `D:\Movies\Movies\Gods.of.Egypt.2016.1080p.10bit.BluRay.8CH.x265.HEVC-PSA.mkv` (`s1`). Give times in **film seconds**.

**Already checked (don't use):** the opening prologue (75–112 s) is dark shadow puppetry and statues, with no real gold blood or transformations.

## What to find

| # | Timeline (s) | Narration | User's request | Clips needed |
|---|---|---|---|---|
| 1 | 9.34–10.44 | "bled liquid gold," | **A god actually bleeding gold.** Any god **except Horus, Osiris (the king) or Set.** | 1 shot, ≥ 1.1 s clean |
| 2 | 10.44–12.08 | "and could turn into monsters at will." | **A transformation into a beast by a god other than Horus, Osiris or Set.** If no other god transforms on screen, say so, and give the best alternative: another god in beast form, or a creature. | 1–2 shots, 1.6 s in all |
| 3 | 52.87–58.80 | "The truth was, for a thousand years, the king had ruled the green lands of the Nile, while Set got nothing but burning sand." | Scenes that fit: the green, fertile Nile land (the king's kingdom), and the barren burning desert (Set's lot). Set alone in the desert would be ideal. | 3–4 shots, 5.9 s in all: for example the Nile 2 × ~1.5 s, then the desert 2 × ~1.5 s |

Leads from the subtitles (unverified): 00:20:39 "Set's pyramid of sand"; 00:39:20–00:39:26 "kill the desert"; 01:30:35–01:30:37 "Set, receive the golden wings of Nephthys"; 01:33:02–01:33:05 Set: "to walk on burning sand, while my brother played barefoot by the shores of the Nile" (check what's on screen there); the desert crossing in the middle of the film; and any fight in which a god is wounded.

## Rules for each shot

- **One film shot, with no cut inside the range you give.** Give the cut times either side.
- **Not a trailer shot.** Check against [GEMINI_TRAILER_INVENTORY.md](GEMINI_TRAILER_INVENTORY.md).
- **Not already in the Short:** the Short uses 429–1078 s (see `timeline.json`); avoid anything within 3 s of a clip already there.
- **Two picks from the same film scene, used back to back, need ≥ 3.0 s of film skipped between them.**
- **Square crop:** the Short is a 1:1 crop of the 1920×800 frame. Give `x` (left edge of an 800-wide window) that keeps the subject in frame.

## Deliverable

Write `FIND_SHOTS.md` in this folder. For each of #1–#3, give 1–3 options, best first:

- film in–out seconds, and the cut times either side
- crop `x`
- what's on screen, and who
- tagged [measured] or [observed]

Mark anything unclear. Don't edit `build_timeline.py`, `timeline.json` or the CapCut draft. Claude makes the swaps and runs `capcut_check.py`.
