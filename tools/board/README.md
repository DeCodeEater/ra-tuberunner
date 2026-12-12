# Shot board

Watch a cut in time with its voice and swap shots by clicking. It runs on this computer only, plays the film from its 540p proxy, and uses no AI quota. It isn't part of any channel's order of work yet.

**Open it:** double-click `Shot Board.cmd`, or run `uv run python tools/board/board.py [project folder]`. Without a folder it opens the project whose `cut.json` changed last. A new film takes about two minutes the first time, to make thumbnails.

## Using it

- **Space** plays and pauses. The arrow keys step from shot to shot. Each shot in the storyboard sits above the words it covers.
- Click a shot, then pick another below: **Backups**, **Browse the film**, or **Search** (shot descriptions, scene notes, dialogue). Hover to preview. Keys **1–9** take a choice.
- **Earlier / Later moment** stays in the same film shot. **Cut a word sooner / later** moves the cut. **Split** and **Remove** work inside the line.
- **Nothing fits** (F) marks a spot for one agent pass at the end. **Ctrl+Z** undoes. Every change saves at once.

A line's shots always fill that line's slot exactly, so no edit can move the picture anywhere else.

## Checks

```
uv run python tools/board/checks.py [project folder]                        # the cut sheet
uv run python tools/board/checks.py [project folder] --chatcut <projectId>  # what is really in ChatCut
```

They cover sync, black gaps, the cutting numbers ([.agents/rules/core-copyright.md](../../.agents/rules/core-copyright.md), through `check.py`), reused, dark or flashing footage (clips in the project's `approved_clips.json` may run long), a named person who isn't shown, and in ChatCut also a slid picture, film sound, and missing or muted voice.

## To ChatCut and back

```
uv run python tools/board/chatcut.py export [project folder] --chatcut <projectId>   # cut sheet -> a ChatCut project to import
uv run python tools/board/chatcut.py pull   [project folder] --chatcut <projectId>   # shots changed in ChatCut -> cut sheet
uv run python tools/board/chatcut.py proxy  --chatcut <projectId> --to <new projectId>
```

`--chatcut` names the project that already holds the media; add `--timeline <id>` if it has several. No command changes that project.

- **Export** puts every shot, card and voice line where the cut sheet has it, and keeps the rest: dissolves between shots that still touch, zooms, color, music, watermark. It leaves out the film's own sound and film clips on other tracks, and lists them. Everything but the picture is locked. Flagged shots become red markers.
- **Import:** with the ChatCut app open, make an empty project and import `media/board/to_chatcut.chatcutproject` into it, once (a second import duplicates the media). Then run `proxy`, before opening it, so ChatCut doesn't encode the film again.
- **New film:** first add the film, voice files (named by line id) and cards to a ChatCut project with `skipTranscription: true`, and name each card's video in `cards[].file`. Export builds the timeline from that.
- **Pull** keeps hand swaps and puts each shot back on its own line. A line it can't fill stays as it was, and is listed. The old cut sheet is saved as `media/board/cut-before-pull.json`.
- **The picture slid in ChatCut?** Pull, then export. To prevent it, turn off the magnetic main track in ChatCut.

## For agents

`cut.json` in the project folder is the source of truth. Change it through `cutsheet.py` (`Store(root).do("swap", {...})`), not by hand: it refuses anything that breaks sync. An open board notices the change when it next loads or edits, so ask the user to reload the page.

| In `cut.json` | Meaning |
|---|---|
| `lines[]` | `f`–`to` is the line's slot in frames; `voice`, `words` (`[word, start s, end s]`), `backups` (`src`, `end`, `what`, `fit`) |
| `clips[]` | `line`, `f` start frame, `n` frames, `src` film second, `what`; `by` is `agent` or `you`; `was` is the first pick; `flag` means nothing fits, with the user's note |
| `cards[]`, `end`, `approved` | Chapter cards (`f`, `n`, `title`, `file`), last frame, chapters the user has signed off |

It also reads `media/shotmap/shots.csv`, `media/film_log.tsv`, `media/transcript.srt` and `media/board/narration.m4a`.
