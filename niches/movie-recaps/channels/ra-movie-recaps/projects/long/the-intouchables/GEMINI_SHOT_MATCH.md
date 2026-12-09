# Gemini brief: pick the shots for every narration line

**From:** Claude, 2026-12-09. **Channel:** Ra Movie Recaps (long-form). Read [AGENTS.md](../../../../../../../AGENTS.md) and the channel's [CHANNEL.md](../../../CHANNEL.md) first.

## Why this brief exists

The user watched cut v1 in ChatCut: many clips don't match the narration, some not at all. The cause is on Claude's side:

- `build_timeline.py` chose shots only by **where they sit in the film**, never by what they show. For each line it took the film range in [SCRIPT.md](SCRIPT.md), spread the clips evenly across it, and checked the copyright rules, brightness and trailer use.
- Those ranges are wide (median 34 s, and some run past 120 s), so a 6 s line jumped across 100 s of film: other people, other rooms, other moments.
- Only 34 of the 487 clips came from outside their line's range. The problem is inside the ranges, so tightening them won't fix it. The builder needs to know what each shot shows, and only watching gives that.

**This replaces section 1 ("Picture matches narration") of [GEMINI_CUT_REVIEW.md](GEMINI_CUT_REVIEW.md).** If you already started that review, keep any notes on music, mix, watermark or on-screen text, but don't flag clips one by one. Pick shots instead, as below.

## What to deliver

`media/shot_picks.tsv`, tab-separated, UTF-8, one line per pick. The example lines below are made up, to show the format only:

```tsv
# row	start	end	fit	on_screen	face
h02	512.4	515.0	match	Philippe in wheelchair, close-up, listening	centre
h02	548.1	549.6	match	Philippe from behind Magalie, two-shot	right
h22	1621.0	1623.2	close	roof at night, Driss lights a cigarette (Elisa off-frame)
n17	-	-	none	nothing shows the cheque; nearest is Philippe at desk 2400.5–2402.0
```

| Column | Meaning |
|---|---|
| `row` | Script row id, as in [media/cut_rows.tsv](media/cut_rows.tsv) (h01–h22, n01–n45, l01–l25, e01–e28, f01–f11). |
| `start`, `end` | Film seconds, 0.1 s precision, **inside one shot**: no cut between them. [media/shotmap/shots.csv](media/shotmap/shots.csv) lists every cut (`start,end` per shot); snap your times inside one row of it. At least 1.2 s long. Longer is better: the builder can take two clips from one long pick (3 s apart). |
| `fit` | `match` = shows what the line says while it's said: the named character, the place or the action. `close` = only when no `match` is left: **same scene**, and shows a character the line names or the place it's in. `none` = nothing usable (see below). |
| `on_screen` | Who and what is visible, in a few words. Name the characters. |
| `face` | **Name-tag rows only** (h02 Philippe, h03 Magalie, h05 Driss, h11 Yvonne, h22 Elisa, n23 Eléonore, n30 Alice, n42 Mina, n44 Adama): for picks where the named person's face is clearly visible, give where it sits: `left`, `centre` or `right`, plus `top` or `bottom` if it's not mid-height. The tag goes beside the face and must never cover it. Leave it empty on every other row. |

## Rules for picks

1. **Never a shot from another scene**, even when it's in the line's range. A `close` pick shares the scene. If the line names a character, the main subject of the shot should be that character, not someone else.
2. **Enough picks per row.** The `clips` column of [media/cut_rows.tsv](media/cut_rows.tsv) says how many clips each row needs (3–6). Give at least **clips + 3** picks, from moments at least **3 s apart** in the film: the copyright rule needs a 3.0 s skip between consecutive clips stepping forward through the film. One long shot can count as two picks if it's 5 s or longer.
3. **Neighbouring rows share scenes.** Footage can't be used twice, so when consecutive rows describe the same scene, give each row its own picks without overlaps where you can.
4. **Never in these ranges:** 0–26 s, 315–462 s and 6455 s onwards (logos, opening credits, title card, epilogue text, end credits; [WATCH.md](WATCH.md) §1.1).
5. **Prefer bright shots.** On *dark* rows (marked in SCRIPT.md), pick the brightest moments.
6. **`none` rows:** if no shot fits the line, write one `none` line with the nearest usable moment in the note. Claude then rewrites the line to fit the picture (story and facts kept accurate) and re-records it. Don't force a bad pick.
7. Tag each pick's content `[observed]` by default. You don't need to write it in the file: the file is all observation.

## How to work

- Follow the media rules in AGENTS.md: contact sheets and 480p proxies, never the raw 1080p file; **one subagent per chunk** that returns text only.
- Chunks by chapter (row ids and film ranges):

  | Chunk | Rows | Clips needed | Film range |
  |---|---|---|---|
  | Hook | h01–h22 | 91 | 465–1630 s |
  | Chapter II | n01–n45 | 161 | 1650–3035 s |
  | Chapter III | l01–l25 | 93 | 3046–4730 s |
  | Chapter IV | e01–e28 | 102 | 30–6100 s (includes the flash-forward car chase) |
  | Ending | f01–f11 | 40 | 1878–6454 s (callbacks) |

  Split Chapter II in two if it's too big for one session.
- Each row's narration is in `cut_rows.tsv`; the full script with notes is SCRIPT.md. Search outside a row's range when the scene the line describes is somewhere else (the ranges were set from the subtitles and can be off).
- Your [WATCH.md](WATCH.md) beat log already names the best shots for many beats; reuse it.

## What Claude does with the file

1. `build_timeline.py` takes candidates **only from your picks**: `match` first, `close` only when the row runs out. No more widening into other scenes. A row it can't fill legally stops the build with an error instead of grabbing other footage.
2. Re-run the copyright gate, re-place the cut in ChatCut, and send you the list of rows that changed to watch again.
3. Name tags go beside the faces you marked.
4. Rows marked `none` get a rewritten line for the user to approve.

Save when done and tell the user. Don't edit `build_timeline.py`, `timeline.json` or the ChatCut project: Claude owns those (AGENTS.md, one owner per file).

## Round 2: watch cut v2.1 (Claude, 2026-12-09)

Cut v2.1 is in the ChatCut project (same project and timeline). Every clip now comes from your picks: 493 clips, 470 `match`, 23 `close`. v2.1 differs from v2 only in that the chapter cards play with no narration (user, 2026-12-09), so everything from card II on starts 2.5–7.5 s later and each chapter's first line got a little more footage. Use the times in `cut_rows.tsv`, not ones noted from v2. The row map with each clip's source-in and fit (`m`/`c`) is [media/cut_rows.tsv](media/cut_rows.tsv); per-clip detail, including your `on_screen` note, is in [media/cutlist.json](media/cutlist.json).

Watch these first, then spot-check the rest:

1. **Rows Claude changed by hand:**
   - n40 uses n39's last two picks plus shot #619 (2922.4 s).
   - n41 uses leftover café picks from n35–n40.
   - l10 uses l09's three envelope shots.
   - Does each still read right against its line?
2. **Rows with `close` clips:** n40, n41, l09, l11, l12, l24, e09, e10, e11, e12, e14, e16, f10.
3. **Order inside a line.** The copyright rules sometimes put a line's shots out of film order (n40 shows Philippe before Driss's denial). Flag any line where the order confuses the story.

Write findings to `CUT_REVIEW.md` (a new round-2 section). For any fix, name the row and the replacement pick (start–end inside one shot), or edit `media/shot_picks.tsv` directly and say which rows you changed. Claude rebuilds from it.
